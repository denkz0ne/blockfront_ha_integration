"""Expose the configured player's Minecraft profile avatar as an image entity."""

from datetime import UTC, datetime
from urllib.parse import quote

from homeassistant.components.image import ImageEntity
from homeassistant.helpers.device_registry import DeviceInfo


async def async_setup_entry(hass, entry, async_add_entities):
    """Set up the profile image entity."""
    async_add_entities([BlockFrontProfileImage(hass, entry)])


class BlockFrontProfileImage(ImageEntity):
    """Serve the player's 128 px MC-Heads avatar through Home Assistant."""

    _attr_has_entity_name = True
    _attr_name = "Profile image"

    def __init__(self, hass, entry):
        """Initialize the image entity."""
        super().__init__(hass)
        player_uuid = entry.data["player_uuid"]
        self._attr_unique_id = f"{player_uuid}_profile_image"
        self._attr_image_url = f"https://mc-heads.net/avatar/{quote(player_uuid, safe='')}/128"
        self._attr_image_last_updated = datetime.now(UTC)
        self._attr_device_info = DeviceInfo(
            identifiers={("blockfront", player_uuid)},
            name=entry.data["username"],
            manufacturer="BlockFront",
            model="Vuis public stats with optional official API fallback",
        )
