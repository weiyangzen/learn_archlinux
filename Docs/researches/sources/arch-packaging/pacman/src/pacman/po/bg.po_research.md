# Research: sources/arch-packaging/pacman/src/pacman/po/bg.po

## Purpose
Bulgarian gettext catalog for pacman and related utility messages.

## Important Symbols / Config
- File type/encoding: GNU gettext catalog, UTF-8 text.
- Size/shape: 60,014 bytes, 1,981 lines.
- Integrity snapshot: SHA-256 `d1ed29dad5c0a9fae33765089182b2dd46b99b4d1163800508149ba86a9f7b80`.
- Header fields:
- `Language: bg`
- `Plural-Forms: nplurals=2; plural=(n != 1);`
- `POT-Creation-Date: 2025-11-01 17:34+1000`
- `PO-Revision-Date: 2010-11-29 23:17+0000`
- Coverage stats from `msgfmt --statistics`:
- `349 translated`, `10 untranslated`, `0 fuzzy`.
- No obsolete (`#~`) entries detected.

## Dependencies
- Uses msgids extracted from source files in `POTFILES.in` under gettext controls in `Makevars`.
- Most frequent source refs are `src/pacman/pacman.c`, `util.c`, `callback.c`, `sync.c`, `package.c`.

## Integration Role
- Provides Bulgarian localization for pacman operational output, warnings, and errors.

## Risks
- Small untranslated set remains; users may see English for specific paths.
- Header revision metadata appears stale compared to POT generation date.
- Tail section includes an untranslated `sysroot` out-of-memory message, highlighting specific remaining gap.

## Study Notes
- Translation completeness is high and structurally clean (no fuzzy/obsolete entries).
