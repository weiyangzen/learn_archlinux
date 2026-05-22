# Research: sources/base-system/bash/po/Rules-builtins

## Purpose
Adds special make rules for extracting translatable strings from generated builtins documentation source (`builtins.c`) during POT updates.

## Important Symbols / Config
- Target `builtins.pot-update` runs `xgettext` in `$(top_builddir)/builtins` with `--join-existing` and `--omit-header`.
- Hook target `$(srcdir)/builtins.pot` lazily creates/update catalog only when missing or explicitly invoked.
- `xdist` delegates to `update-po`.

## Dependencies
- Requires generated file `$(top_builddir)/builtins/builtins.c`.
- Depends on `XGETTEXT_OPTIONS`, `COPYRIGHT_HOLDER`, `DOMAIN` from Makevars/template context.

## Integration Role
Ensures user-facing builtins help and usage strings are included in localization even though some are generated outside normal source paths.

## Risks
- If `builtins.c` generation path changes, this rule can quietly stop feeding those strings into POT.
- Join-existing behavior assumes correct POT state/order in the overall update recipe.

## Study Notes
- Explicitly documented as intended for invocation mid-`bash.pot-update` pipeline.
