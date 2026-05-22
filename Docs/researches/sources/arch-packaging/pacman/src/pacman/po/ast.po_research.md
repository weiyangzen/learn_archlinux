# Research: sources/arch-packaging/pacman/src/pacman/po/ast.po

## Purpose
Asturian gettext catalog for pacman command-line messages.

## Important Symbols / Config
- File type/encoding: GNU gettext catalog, UTF-8 text.
- Size/shape: 51,882 bytes, 2,003 lines.
- Integrity snapshot: SHA-256 `864228fa4d20fb290a3049aa48b3415d5ae92fd5cde9d6be089e79ee6f10b718`.
- Header fields:
- `Language: ast`
- `Plural-Forms: nplurals=2; plural=(n != 1);`
- `POT-Creation-Date: 2025-11-01 17:34+1000`
- `PO-Revision-Date: 2010-11-29 23:17+0000`
- Coverage stats from `msgfmt --statistics`:
- `324 translated`, `35 untranslated`, `0 fuzzy`.
- No obsolete (`#~`) entries detected.

## Dependencies
- Consumes msgids from pacman sources in `POTFILES.in`; highest reference density from `src/pacman/pacman.c` and `src/pacman/util.c`.
- Validation/build coupled to gettext pipeline defined by `Makevars`.

## Integration Role
- Supplies Asturian localized output for operational pacman workflows and diagnostics.

## Risks
- No fuzzy strings is positive, but nontrivial untranslated count leaves user-visible English fallbacks.
- `PO-Revision-Date` appears stale relative to current POT timestamp, lowering trust in header recency.
- Tail review shows at least one semantic issue risk: translation for `"Package is invalid."` appears to map to a “valid” wording.

## Study Notes
- Catalog appears actively translated in many sections, with gaps concentrated in newer/less-common diagnostics.
