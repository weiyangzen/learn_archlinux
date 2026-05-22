# Research: sources/arch-packaging/pacman/src/pacman/po/ar.po

## Purpose
Arabic gettext catalog for pacman CLI/user-facing messages.

## Important Symbols / Config
- File type/encoding: GNU gettext catalog, UTF-8 text.
- Size/shape: 54,230 bytes, 2,006 lines.
- Integrity snapshot: SHA-256 `d0f01f70b01c01cdb18e00a149de0b9e71fd0cd230d84fc0132deddccec23232`.
- Header fields:
- `Language: ar`
- `Plural-Forms: nplurals=6; ...` (Arabic plural complexity)
- `POT-Creation-Date: 2025-11-01 17:34+1000`
- `PO-Revision-Date: 2019-10-13 23:47+0000`
- `Report-Msgid-Bugs-To` points to pacman GitLab issues.
- Coverage stats from `msgfmt --statistics`:
- `248 translated`, `13 fuzzy`, `98 untranslated`.
- Contains 2 obsolete (`#~`) entries near EOF.

## Dependencies
- Generated/validated by gettext tooling (`msgfmt`, `xgettext`) with rules from `Makevars`.
- Msgids originate from files listed in `POTFILES.in`; dominant references are `src/pacman/pacman.c`, `util.c`, `callback.c`, `sync.c`, `package.c`.

## Integration Role
- Runtime localization source for Arabic UI strings in pacman and helper utilities (`pacman-conf`, `testpkg`, etc.).
- Plural form definition is critical for correct numeric message rendering.

## Risks
- Significant untranslated backlog plus fuzzy entries indicates incomplete localization quality.
- `PO-Revision-Date` is notably older than `POT-Creation-Date`, suggesting stale maintenance metadata.
- Obsolete entries imply historical drift and potential translator confusion if not periodically cleaned.

## Study Notes
- Tail inspection shows multiple untranslated diagnostics in `pacman-conf.c` and `testpkg.c`, indicating where Arabic gaps are concentrated.
