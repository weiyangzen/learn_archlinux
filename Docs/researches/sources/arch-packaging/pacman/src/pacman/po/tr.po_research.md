# Research: `sources/arch-packaging/pacman/src/pacman/po/tr.po`

## Purpose
Turkish (`Language: tr`) gettext catalog for pacman and related tooling. Localizes transaction prompts, package operations, CLI help, and error reporting across core command paths.

## Important symbols/config
- File type: UTF-8 `.po`, size `53734` bytes.
- Header highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Language: tr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Coverage metrics: `349 translated`, `10 untranslated` messages.
- Structural metrics: `360 msgid`, `364 source-reference lines`, `8 plural entries`, `359 c-format entries`.
- Provenance checksum: `sha256 06bba61a347079fe6b217bef1582a75449e05773e342b5b5ee50148c1691b473`.

## Dependencies
- gettext plural/format semantics and `%` placeholder ordering.
- Source coupling across `pacman.c`, `callback.c`, `conf.c`, `sync.c`, `remove.c`, `util.c`, `pacman-conf.c`, and others.

## Integration role
Main Turkish UX layer for pacman operations. Coverage is high enough for day-to-day use, with a small untranslated set concentrated in newer sandbox/sysroot/config strings and some conflict prompts.

## Risks
- Untranslated entries include high-impact confirmation/error paths:
  - conflict and ignore prompts in `callback.c`.
  - sandbox/download-user path and sysroot help/errors in `conf.c` and `pacman-conf.c`.
  - dependency-break messages in `remove.c`/`sync.c` and path-length errors.
- Mixed-language output may appear during failures, which is most harmful during incident response.
- As with other catalogs, stale `PO-Revision-Date` metadata suggests headers are not maintained as lifecycle indicators.

## Study notes
- No fuzzy/obsolete markers present.
- Priority should be completing the 10 untranslated messages, especially safety prompts and config/sandbox errors to avoid English fallback in critical workflows.
