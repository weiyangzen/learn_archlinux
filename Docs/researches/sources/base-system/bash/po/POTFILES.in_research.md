# Research: sources/base-system/bash/po/POTFILES.in

## Purpose
Authoritative manifest of source files scanned by `xgettext` to generate Bash translation template messages.

## Important Symbols / Config
- Covers core shell modules and many builtins (`builtins/*.def`, `parse.y`, `subst.c`, `variables.c`, etc.).
- Includes library sources (`lib/malloc/*`, `lib/sh/*`) and gettext plural engine reference (`lib/intl/plural.c`).
- Includes commented exclusions for build-dir artifacts (`../builtins/builtins.c`) with rationale about gettext path handling.

## Dependencies
- Used directly by `$(DOMAIN).pot-update` in `Makefile.in.in` via `--files-from=$(srcdir)/POTFILES.in`.
- Must stay aligned with actual source tree layout.

## Integration Role
Defines translation surface area; missing entries mean untranslated runtime strings, extra stale entries can break extraction.

## Risks
- File drift when sources move/rename causes extraction failures.
- Omitting new message-producing files creates localization regressions that are hard to detect functionally.

## Study Notes
- List reflects broad parser/runtime/error-path coverage, not just user help text.
