# Research: `sources/arch-packaging/archinstall/archinstall/lib/general/general_menu.py`

## Purpose
Implements interactive TUI selection flows for general installer configuration and post-installation action selection. All functions are async and return typed values derived from user input.

## Important Symbols / Config
- `PostInstallationAction(Enum)`:
  - `EXIT`, `REBOOT`, `CHROOT` with translated display labels.
- `select_ntp(preset: bool=True) -> bool`:
  - Confirmation prompt for NTP usage.
  - `Skip` returns preset; explicit selection maps to yes/no item.
- `select_hostname(preset: str|None=None) -> str|None`:
  - Free-text input prompt.
  - Empty string is normalized to `None`.
- `select_timezone(preset: str|None=None) -> str|None`:
  - Uses `list_timezones()` to build sortable/filterable selection.
  - Default timezone fallback is hardcoded as `UTC`.
  - `Reset` returns `UTC`.
- `select_language(...)`:
  - Deprecated wrapper redirecting to keyboard layout selector (`select_kb_layout`) with warning log.
- `select_archinstall_language(languages, preset) -> Language`:
  - Chooses UI language from provided `Language` objects.
  - Includes non-translated console-font setup note in header.
- `select_post_installation(elapsed_time: float|None=None) -> PostInstallationAction`:
  - Constructs completion header with elapsed time (`XmYs`) when available.

## Dependencies
- Locale/translation:
  - `list_timezones`
  - `Language`, `tr`
- Logging:
  - `warn` for deprecation message
- TUI primitives:
  - `Confirmation`, `Input`, `Selection`
  - `MenuItem`, `MenuItemGroup`
  - `ResultType`
- Lazy import in deprecated path:
  - `archinstall.lib.locale.locale_menu.select_kb_layout`

## Integration Role
Provides core user-decision capture for host identity, time behavior, installer language, and final action after installation. It is a bridge between domain defaults/presets and generic TUI result handling.

## Risks
- Match exhaustiveness is inconsistent:
  - Some handlers raise on unhandled states, but several `match` blocks omit explicit `_` fallbacks.
- Mutable default semantics are mostly safe here (primitives/None), but design pattern consistency is mixed across project.
- Deprecated `select_language` persists and may create delayed cleanup burden or accidental usage.
- `select_hostname` treats empty input as `None` but does not validate hostname format at this layer.

## Study Notes
- Strong pattern: `Skip => preset`, `Reset => canonical fallback`, `Selection => typed value`.
- Good exemplar for async TUI orchestration and translation-aware prompt composition in archinstall.
