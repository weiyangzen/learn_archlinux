# Research: sources/arch-packaging/pacman/src/pacman/po/az_AZ.po

## Purpose
Azerbaijani (Azerbaijan) gettext catalog for pacman messages.

## Important Symbols / Config
- File type/encoding: GNU gettext catalog, UTF-8 text.
- Size/shape: 55,045 bytes, 2,016 lines.
- Integrity snapshot: SHA-256 `a08879768d365e89c7db7f1eb5b027b2d159080fa30b160f43ce138ea0c1253a`.
- Header fields:
- `Language: az_AZ`
- `Plural-Forms: nplurals=2; plural=(n != 1);`
- `POT-Creation-Date: 2025-11-01 17:34+1000`
- `PO-Revision-Date: 2010-11-29 23:17+0000`
- Coverage stats from `msgfmt --statistics`:
- `354 translated`, `5 untranslated`, `0 fuzzy`.
- No obsolete (`#~`) entries detected.

## Dependencies
- Built/checked by gettext tools with extraction rules from `Makevars`.
- Msgid references align with `POTFILES.in`, primarily `pacman.c`, `util.c`, `callback.c`, `sync.c`.

## Integration Role
- Near-complete Azerbaijani localization for pacman runtime output and errors.

## Risks
- Very low untranslated count, but remaining gaps still produce mixed-language UX.
- Header `PO-Revision-Date` is old versus current POT creation date, indicating metadata maintenance lag.
- Some translated strings in tail area show phrasing/orthography inconsistency risk that may benefit from native-speaker QA.

## Study Notes
- Among the four analyzed catalogs, this one is the most complete by message-count metrics.
