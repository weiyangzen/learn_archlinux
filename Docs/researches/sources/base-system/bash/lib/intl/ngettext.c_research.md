# Research: sources/base-system/bash/lib/intl/ngettext.c

## Purpose
Implements plural-aware `ngettext` entry point as a thin wrapper over `dcngettext` with `LC_MESSAGES` category.

## Important Symbols / Config
- Macros select symbol names by build context:
  - `_LIBC`: `__ngettext` / `__dcngettext`
  - otherwise: `libintl_ngettext` / `libintl_dcngettext`
- `NGETTEXT(msgid1, msgid2, n)` delegates directly to `DCNGETTEXT(NULL, ..., LC_MESSAGES)`.

## Dependencies
- `gettextP.h` and public intl header (`libintl.h` or `libgnuintl.h`).
- `<locale.h>` for `LC_MESSAGES`.

## Integration Role
Provides standard plural gettext API surface used by applications and libc wrappers.

## Risks
- Essentially none locally; behavior and complexity live in downstream `dcngettext` implementation.

## Study Notes
- `_LIBC` build exports weak alias to plain `ngettext` symbol.
