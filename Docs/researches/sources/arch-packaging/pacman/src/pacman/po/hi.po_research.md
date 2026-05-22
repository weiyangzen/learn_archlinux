# Research: `sources/arch-packaging/pacman/src/pacman/po/hi.po`

## Purpose
Hindi GNU gettext catalog for `pacman`, localizing CLI status lines, prompts, and failure/reporting messages.

## Important symbols/config
- Gettext structures: `msgid`/`msgstr`, plural sections (`msgid_plural` + indexed `msgstr`), source refs (`#:`).
- `#, c-format` is present for 359 entries, so substitution-token accuracy is critical.
- Header metadata:
  - `Language: hi`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Structural totals: 360 entries, 8 plural entries, 364 source-ref lines, 14 unique referenced source files.

## Dependencies
- Built/validated via gettext toolchain and packaged as locale data.
- Driven by upstream msgids from pacman C front-end and utility code (`src/pacman/*`, `src/util/testpkg.c`).

## Integration role
Provides Hindi-facing user interaction for package operations and error handling; comparatively high coverage among these manifests.

## Risks
- Non-trivial untranslated remainder: **344 translated, 15 untranslated**.
- Untranslated content still includes high-severity operational text (package conflict prompts, cache/database initialization issues, sandbox user errors).
- Header `PO-Revision-Date` is legacy (`2010-11-29`) despite newer translator activity.

## Study notes
- File type: UTF-8 gettext catalog; size 65,695 bytes.
- Integrity snapshot: SHA-256 `d158e9ca45cfe64bc3a38ac2974c4ae4aa3951f31539dd0f33e5c9d673e9d70f`.
- Validation: `msgfmt -c` passes.
