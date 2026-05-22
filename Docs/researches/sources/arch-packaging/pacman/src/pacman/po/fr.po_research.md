# Research: `sources/arch-packaging/pacman/src/pacman/po/fr.po`

## Purpose
French GNU gettext catalog for `pacman`. It translates almost all command-line messages, including transaction logging, sync/package operations, and configuration/parser diagnostics.

## Important symbols/config
- Core gettext grammar: `msgid`/`msgstr`, plural blocks (`msgid_plural`, `msgstr[0..]`), and `#:` source mappings.
- `#, c-format` appears on 359 entries (high placeholder sensitivity).
- Header metadata:
  - `Language: fr`
  - `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Structural counts: 360 entries, 8 plural entries, 364 source-ref lines, 14 unique source files.

## Dependencies
- Built with gettext tooling into compiled locale data.
- Tracks upstream strings from pacman front-end source files (`pacman.c`, `util.c`, `callback.c`, `sync.c`, `package.c`, etc.).

## Integration role
Primary French localization resource for pacman runtime interaction. Near-complete coverage makes it a high-quality UX baseline among provided locale files.

## Risks
- Remaining gap is small but non-zero: **351 translated, 8 untranslated**.
- Untranslated residuals include some config-file parsing and sandbox-user failure messages, which are high-value diagnostics.
- `PO-Revision-Date` remains historical (`2010-11-29`) and should not be used as freshness signal.

## Study notes
- File type: UTF-8 text; size 57,764 bytes.
- Integrity snapshot: SHA-256 `77f9a79d772353982ced7b23a98551d4a28895d1882a06a1f4c109aae0630e46`.
- Validation: `msgfmt -c` passes.
