# Changelog

## 1.0.4 — 2026-12-01

- Add Rank and Skill Rank camera entities that serve the current Vuis badge through Home Assistant, with URL validation and a short image cache.
- Keep the profile image and rank cameras enabled during integration reload; camera entities follow their corresponding sensor selection.

## 1.0.3 — 2026-12-01

- Add a 128 px MC-Heads player avatar as a Home Assistant image entity.
- Attach the matching Vuis rank and skill-rank badges to their sensors as entity pictures and expose badge URLs as attributes.

## 1.0.2 — 2026-12-01

- Fix the escaped Vuis profile-heading expression that prevented valid player profiles from being recognized.
- Reconcile enabled entities from successful Vuis parser results on every integration setup or reload; keep the prior selection when an endpoint fails.
- Remove manual metric selection from Configure; the integration now owns parser-based availability.

## 1.0.1 — 2026-12-01

- Parse the current lowercase Vuis profile heading and nested rank/skill-rank markup.
- Send browser-style navigation headers when fetching Vuis pages so profile and match tables are returned consistently.

## 1.0.0 — 2026-11-17

- Restore Vuis public player, match, brigade, and brigade-scoreboard pages as the primary data source.
- Make UUID optional at setup; resolve it from the configured public player profile and keep UUID-based entity identities.
- Retain the official API as an optional exact-field fallback; never send its key to Vuis.
- Add selected career, rank-progress, class XP, latest-match, and brigade entities; remove excluded captures, K/HS, map, roster, duration, casualty, and global datasets.
- Convert Vuis play time from rounded hours to seconds, expose rank progress and calculated career win rate, and parse the latest match's UTC time and team scores.
- Migrate v0.9.0 keys safely and retain recorder data while integration-disabling unsupported entities.

## 0.9.0 — 2026-10-30

- Reconstruct data access around official API v2 only; remove previous provider clients and credentials during migration.
- Add public-only and optional authorized modes with per-metric entity and endpoint control.
- Preserve equivalent UUID-based entity identities, units and recorder history; disable unsupported legacy metrics without deleting them.
- Add monthly standing/reset and selected map/team statistics and ratings, with optional authorized brigade/latest-match details.
- Validate documented payloads, isolate key headers, handle ETag/304, shared throttling and 429/503 backoff.
- Private profile fields not enumerated in official docs still require verification with an authorized key.


## 0.8.2 — 2026-10-23

- Restore the approved compact, light three-column dashboard design.
- Align the example's latest-match and freshness details with the scraped page fields.
- Correct the frontend card dependency list and remove stale dashboard variants.

## 0.8.1 — 2026-10-23

- Update the dashboard example to use scraped rank progression and the current match fields.
- Remove unavailable per-mode online sensors and hide optional statistic cards when their entities are absent.
- Drop clan details from the personal dashboard and clarify that scraped match times are relative.

## 0.8.0 — 2026-10-23

- Replace the retired player JSON endpoint with scraping of the current public Vuis player and recent-match pages.
- Parse personal rank, skill rank, XP, match karma, play time, combat and objective statistics, and recent match rows.
- Stop querying the retired Community JSON endpoint for profile, match and online data; keep online counts on the configured and official fallbacks.
- Keep class XP and inventory on the configured Statistics API because the current player pages do not publish them.
- Keep exact match-end timestamps unknown because recent-match rows contain only relative times.
- Keep saved source settings compatible while showing the Vuis HTML source as the default in new configuration options.

## 0.7.0 — 2026-10-23

- Make Community API the default source for profile and match data and migrate existing entries to that default.
- Run initial coordinator refreshes in the background so slow optional datasets do not delay integration setup.
- Normalize class XP, inventory, clan details and global cloud counts where available, while retaining existing entity IDs.
- Keep API credentials isolated to the configured Statistics API and describe source coverage without host or route identifiers.
- Validate missing/invalid profile, inventory, clan, cloud and match payloads.

## 0.6.0 — 2026-10-23

- Add optional Community API for player profiles and recent match history, with an independently configurable base URL.
- Allow selecting the profile and matches data source separately while retaining the existing statistics provider as the default.
- Preserve existing sensor entity IDs, polling controls, and provider credential isolation.
- Add localized options and integration tests for the Community API adapter.

## 0.5.1 — 2026-10-22

- Render the optional activity entity as a native Home Assistant entity selector so it can be selected or changed in integration settings.
- Clarify configuration fields with help text in English and Slovak, including window matching, cooldown, idle checks and manual activity modes.
- Prefix player-specific entity names with the configured username and clarify the Statistics API request status sensor; leave global entities and entity IDs unchanged.

## 0.5.0 — 2026-10-22

- Coordinate and coalesce API requests by origin and credential scope; prioritize profile and match freshness, share quota cooldowns and back off transient failures.
- Learn conservative polling intervals from distinct source timestamps and retain each successful sibling dataset when another endpoint fails.
- Add configurable activity-aware personal polling with binary/text sensors, a 30-minute cooldown, idle heartbeat, manual override and a staged refresh button.
- Preserve distinct-source progression deltas, publish restart-safe `blockfront_new_match` events and expose full datasets through a response-only service.
- Bound recorded list attributes, suppress unchanged snapshot writes and make the example dashboard activity/freshness-aware and theme-safe.
- Parse archive response envelopes correctly and skip unused online fallback requests; stale primary counts now yield to fresher sources.

## 0.4.0 — 2026-10-22

- Configure the statistics API base URL locally instead of identifying its host in the repository.
- Rename the saved API credential to a generic field and migrate existing credentials automatically.
- Remove per-game-mode online sensors because no usable data source is currently available.
- Remove the private provider profile URL from the dashboard example.
- Keep aggregate online-player count fallback sources and report their source generically.
- Clarify API URL and key setup, authorization, and polling behavior in the documentation.

## 0.3.1 — 2026-10-21

- Add optional API key configuration during setup and in integration options.
- Send the key only to the external statistics service.
- Document that provider authorization is required and explain behavior when no key is configured.

## 0.3.0 — 2026-10-20

- Cover personal profiles, recent matches, analytics, history, rank progression, season scores, clans, maps, trends, online history, leaderboards and service status.
- Add archived class XP and saved inventory sensors, including their original capture timestamps.
- Fetch up to 100 recent matches and expose pagination metadata.
- Add independently configurable refresh intervals for personal history, archived data and game-wide statistics.
- Revalidate unchanged service responses to reduce repeated data transfer and preserve source capture times.
- Preserve entity IDs, local rank badges, duration units and last good values on failures.
- Add recorded-match analytics, map/mode performance tables and latest-match duration/end entities.
- Expose source freshness, service health, request-limit diagnostics and backoff after rate limits.
- Retain per-mode counts from a separate cloud source and optional legacy karma/bootcamp fields.
- Keep unsupported trophies and missing values unknown instead of reporting zero.
- Document data coverage, freshness, optional archived data and request budgets.
