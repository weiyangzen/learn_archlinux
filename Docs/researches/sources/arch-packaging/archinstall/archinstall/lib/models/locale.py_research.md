# Research: `models/locale.py`

## Purpose
Encapsulates keyboard and locale settings with defaults, argument parsing, serialization, and preview output.

## Important symbols/config
- `LocaleConfiguration(SubConfig)` fields: `kb_layout`, `sys_lang`, `sys_enc`, `console_font` (default `default8x16`).
- `default()` pulls keyboard layout via `get_kb_layout()`, falling back to `us`.
- `parse_arg(...)` supports both nested `locale_config` and flat argument structures.
- `_load_config(...)` mutates only provided keys.

## Dependencies
- `archinstall.lib.locale.utils.get_kb_layout`.
- `SubConfig` and translation helper `tr(...)`.

## Integration role
- Provides localized installation configuration and human-readable review text.
- Backward-friendly parser supports multiple config shapes.

## Risks
- Mutative `_load_config` on default instance can hide missing/invalid values unless validated elsewhere.
- Language/encoding values are accepted as-is without local validation here.

## Study notes
- Simple but representative config parser pattern with compatibility fallback.
