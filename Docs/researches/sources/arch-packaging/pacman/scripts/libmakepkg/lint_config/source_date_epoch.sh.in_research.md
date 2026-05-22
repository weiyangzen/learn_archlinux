# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/source_date_epoch.sh.in

## Purpose
Validates reproducible-build timestamp setting `SOURCE_DATE_EPOCH` by allowing digits only.

## Important Symbols / Config
- Include guard: `LIBMAKEPKG_LINT_CONFIG_SOURCE_DATE_EPOCH_SH`
- Registry hook: `lint_config_functions+=('lint_source_date_epoch')`
- Validator: `lint_source_date_epoch()`
- Check: `[[ $SOURCE_DATE_EPOCH = *[^[:digit:]]* ]]`

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/util/message.sh"` for `error` and `gettext`.
- Consumes global scalar `SOURCE_DATE_EPOCH`.

## Integration Role
Ensures deterministic timestamp input has numeric representation before reproducibility logic consumes it.

## Risks
- Empty value passes this check (no non-digit chars), so mandatory-presence rules must be enforced elsewhere if required.
- No range/epoch sanity validation (negative/overflow/improbable future values are not addressed here).

## Study Notes
- Diagnostic reports only invalid characters by stripping digits from the value.
