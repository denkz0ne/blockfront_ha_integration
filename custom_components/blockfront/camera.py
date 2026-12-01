"""Expose BlockFront rank badges through Home Assistant camera entities."""

from __future__ import annotations

import asyncio
import re
import time
from urllib.parse import urlsplit

import aiohttp
from homeassistant.components.camera import Camera, CameraEntityDescription
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.device_registry import DeviceInfo

from .official_runtime import selected

IMAGE_PATHS = {
    "rank": re.compile(r"/assets/bf_ranks/\d+\.png"),
    "skill_rank": re.compile(r"/assets/bf_skill_ranks/\d+\.png"),
}
IMAGE_URL_ATTRIBUTES = {
    "rank": "rank_image_url",
    "skill_rank": "skill_rank_image_url",
}
CACHE_SECONDS = 300
MAX_IMAGE_BYTES = 2 * 1024 * 1024


async def async_setup_entry(hass, entry, async_add_entities):
    """Set up rank cameras when their corresponding sensors are enabled."""
    runtime = entry.runtime_data
    rows = {row["key"]: row for row in runtime["catalog"]}
    entities = []
    for key in ("rank", "skill_rank"):
        row = rows.get(key)
        coordinator = (
            runtime["coordinators"].get(row["endpoint"]) if row is not None else None
        )
        if row is not None and coordinator is not None and selected(entry, row):
            entities.append(BlockFrontRankCamera(entry, coordinator, key))
    async_add_entities(entities)


class BlockFrontRankCamera(Camera):
    """Proxy one Vuis badge URL as a still camera image in Home Assistant."""

    _attr_has_entity_name = True
    _attr_should_poll = False
    _attr_content_type = "image/png"

    def __init__(self, entry, coordinator, image_key):
        """Initialize a camera for one rank sensor."""
        super().__init__()
        self.content_type = "image/png"
        self.coordinator = coordinator
        self.image_key = image_key
        self.url_attribute = IMAGE_URL_ATTRIBUTES[image_key]
        self.entity_description = CameraEntityDescription(
            key=f"{image_key}_image",
            translation_key=f"{image_key}_image",
        )
        self._attr_unique_id = f"{entry.data['player_uuid']}_{image_key}_camera"
        self._attr_device_info = DeviceInfo(
            identifiers={("blockfront", entry.data["player_uuid"])},
            name=entry.data["username"],
            manufacturer="BlockFront",
            model="Vuis public stats with optional official API fallback",
        )
        self._cached_url = None
        self._cached_image = None
        self._cached_at = 0.0

    @property
    def _image_url(self):
        """Return the matching validated Vuis badge URL."""
        attributes = (self.coordinator.data or {}).get("attributes") or {}
        url = attributes.get(self.url_attribute)
        if not isinstance(url, str):
            return None
        try:
            parsed = urlsplit(url)
        except ValueError:
            return None
        path_pattern = IMAGE_PATHS[self.image_key]
        if (
            parsed.scheme != "https"
            or parsed.netloc != "vuis.dev"
            or parsed.username is not None
            or parsed.password is not None
            or parsed.query
            or parsed.fragment
            or not path_pattern.fullmatch(parsed.path)
        ):
            return None
        return url

    @property
    def extra_state_attributes(self):
        """Expose the current source URL so changes update the camera entity."""
        return {"image_source": self._image_url}

    @property
    def available(self):
        """Only report an image camera as available when the parser supplied its badge."""
        return self.coordinator.last_update_success and self._image_url is not None

    async def async_added_to_hass(self):
        """Write camera state when the source profile is refreshed."""
        await super().async_added_to_hass()
        self.async_on_remove(
            self.coordinator.async_add_listener(self._handle_coordinator_update)
        )

    @callback
    def _handle_coordinator_update(self):
        """Invalidate a cached image when its source URL changes."""
        if self._image_url != self._cached_url:
            self._cached_image = None
        self.async_write_ha_state()

    async def async_camera_image(self, width=None, height=None):
        """Fetch and briefly cache the current rank badge image."""
        url = self._image_url
        if url is None:
            return None
        now = time.monotonic()
        if (
            url == self._cached_url
            and self._cached_image is not None
            and now - self._cached_at < CACHE_SECONDS
        ):
            return self._cached_image

        session = async_get_clientsession(self.hass)
        try:
            async with session.get(
                url,
                timeout=aiohttp.ClientTimeout(total=10),
                allow_redirects=False,
            ) as response:
                if response.status != 200 or response.content_type != "image/png":
                    return None
                if (
                    response.content_length is not None
                    and response.content_length > MAX_IMAGE_BYTES
                ):
                    return None
                chunks = []
                size = 0
                async for chunk in response.content.iter_chunked(64 * 1024):
                    size += len(chunk)
                    if size > MAX_IMAGE_BYTES:
                        return None
                    chunks.append(chunk)
                image = b"".join(chunks)
        except (aiohttp.ClientError, asyncio.TimeoutError):
            return None
        if (
            not image
            or len(image) > MAX_IMAGE_BYTES
            or not image.startswith(b"\x89PNG\r\n\x1a\n")
        ):
            return None

        self._cached_url = url
        self._cached_image = image
        self._cached_at = now
        return image
