# Research: sources/arch-packaging/pacman/lib/libalpm/po/pl.po

## Purpose
Polish (`pl`) gettext catalog for libalpm emitted logs and diagnostics.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 1255 lines, 34598 bytes.
- Header highlights:
  - `Language: pl`
  - `Plural-Forms: nplurals=4; plural=...`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Full-file metrics:
  - `entries=235`
  - `c-format flags=234`
  - `fuzzy=0`
  - `empty msgstr entries=49` (highest gap in this group)
- References span the standard libalpm module set, especially `error.c` and `util.c`.

## Dependencies
- Depends on gettext extraction and msgid continuity from libalpm C code.
- Runtime lookup through locale system using compiled catalogs.

## Integration Role
- Polish-facing text layer for backend package operations and failure handling.
- Shared integration path with all catalogs in `lib/libalpm/po/`.

## Risks
- 49 untranslated entries create significant fallback-English surface.
- Missing strings include sandbox/user switch and download payload setup failures; this can reduce usability during troubleshooting.
- Heavy `c-format` usage means strict placeholder checks are important.

## Study Notes
- No fuzzy entries, indicating unresolved items are mostly outright empty rather than tentative.
- Prioritize completion of infrastructural/sandbox-related untranslated msgids first.
