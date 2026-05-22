# Research: `models/mirrors.py`

## Purpose
Models Arch mirror status data and installer mirror/repository configuration, including custom servers/repos and mirror-region config generation.

## Important symbols/config
- Pydantic status models: `MirrorStatusEntryV3`, `MirrorStatusListV3` (strictly version 3).
- `MirrorStatusEntryV3` computes lazy `latency` (ICMP ping) and `speed` (download test against `core.db`) with retry logic.
- Repo signing enums: `SignCheck`, `SignOption`.
- Config dataclasses: `MirrorRegion`, `CustomRepository`, `CustomServer`, `MirrorConfiguration(SubConfig)`.
- `MirrorConfiguration` output helpers:
  - `custom_servers_config()`
  - `regions_config(mirror_list_handler, speed_sort=True)`
  - `repositories_config()`
- `parse_args(...)` supports backward compatibility keys: `custom_mirrors` and additive `backwards_compatible_repo`.

## Dependencies
- `urllib`, `http.client`, `DownloadTimer`, and `ping` for mirror measurement.
- `Repository` enum from packages model.
- `SubConfig`, logging (`debug`), translation helper.

## Integration role
- Connects mirror selection UI/config with concrete pacman mirrorlist/repository fragments.
- Validates and enriches live mirror status metadata for ranking/sorting.

## Risks
- Runtime network checks in property access can be slow or flaky; behavior depends on connectivity and host ICMP policy.
- Uses mutable caching fields (`_speed`, `_latency`) inside model instances; concurrent use assumptions should be checked.
- Serialization type hints for `custom_servers` list include object types rather than explicit dicts, relying on downstream serializer behavior.

## Study notes
- Core place where mirror-performance heuristics intersect with static configuration.
- Version-guarded status model helps prevent schema drift from upstream JSON endpoint.
