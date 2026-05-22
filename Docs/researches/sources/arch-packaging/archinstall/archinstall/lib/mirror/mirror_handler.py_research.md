# Research: `sources/arch-packaging/archinstall/archinstall/lib/mirror/mirror_handler.py`

## Purpose
Implements mirror discovery and normalization for Arch mirror selection. It fetches live mirror status from Arch web API when online, falls back to local mirrorlist parsing when needed, and returns region-grouped mirror entries for downstream UI/configuration flows.

## Important Symbols / Config
- `MirrorListHandler`
- `load_mirrors()`: orchestrates remote-vs-local loading using `offline` flag and remote fetch result.
- `load_remote_mirrors()`: retries up to 3 times against `https://archlinux.org/mirrors/status/json/`.
- `load_local_mirrors()`: reads `MIRRORLIST` file path.
- `get_status_by_region(region, speed_sort)`: optionally speed-sorts only when remote metadata exists.
- `_parse_remote_mirror_list()`: validates JSON via `MirrorStatusListV3`, filters inactive/unsynced/high-score mirrors.
- `_parse_local_mirrors()`: parses `## region` and `Server = ...` lines into synthetic `MirrorStatusEntryV3` entries.
- Key state:
  - `_status_mappings: dict[str, list[MirrorStatusEntryV3]] | None`
  - `_fetched_remote: bool`
  - `offline`, `verbose`, `_local_mirrorlist`

## Dependencies
- Internal models: `MirrorRegion`, `MirrorStatusEntryV3`, `MirrorStatusListV3`.
- Internal infra: `fetch_data_from_url`, logging (`debug`, `info`), path constant `MIRRORLIST`.
- Stdlib: `time`, `urllib.parse`, `pathlib.Path`.

## Integration Role
- Data-provider layer for mirror UI/menu logic (`MirrorMenu` uses this handler).
- Converts heterogeneous sources (remote JSON vs local text mirrorlist) into one normalized mapping by country/region.
- Supplies optional speed-aware ordering used for mirror optimization decisions.

## Risks
- Region lookup (`mappings[region]`) raises `KeyError` for unknown region input.
- Speed sort assumes numeric `mirror.speed`; malformed model data could break ordering.
- Remote fallback depends on local mirrorlist readability; missing/corrupt local file propagates exception.
- Remote filter hard-cuts `score >= 100`; policy changes upstream may require adjustment.
- Local parser trusts `Server =` formatting and strips `$repo/os/$arch` by suffix only.

## Study Notes
- Behavior is intentionally resilient: retries + fallback path.
- `_parse_remote_mirror_list()` normalizes missing country to `Worldwide`, with TODO indicating temporary compatibility workaround.
- Local entries synthesize default metadata (`country_code='WW'`, IPv4/IPv6/isos true, details marker) to satisfy model shape.
