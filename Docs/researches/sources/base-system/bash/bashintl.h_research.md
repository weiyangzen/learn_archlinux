# Research: `sources/base-system/bash/bashintl.h`

## Purpose
Defines i18n convenience macros and locale capability fallbacks used across Bash.

## Important symbols/config
- Message macros: `_`, `N_`, `D_`, `P_` wrapping gettext-family calls.
- Build-tool mode disables NLS via `BUILDTOOL` override.
- Fallbacks when locale APIs are unavailable (`setlocale` no-op macro, `locale_decpoint()` default `'.'`).

## Dependencies
- `gettext.h`, optional `<locale.h>`, and `config.h` feature macros.

## Integration role
Central translation macro layer used for user-facing diagnostics and pluralization.

## Risks
- Macro-based no-op fallbacks can silently suppress localization on constrained platforms.

## Study notes
- Ensure include ordering (`config.h` first) remains intact to avoid incorrect feature gating.
