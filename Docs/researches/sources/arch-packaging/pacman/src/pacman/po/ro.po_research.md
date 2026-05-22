# Research: `sources/arch-packaging/pacman/src/pacman/po/ro.po`

## Purpose
Romanian (`ro`) GNU gettext catalog for pacman CLI output. It localizes operational status text, prompts, conflict/dependency diagnostics, and `pacman-conf` helper messages.

## Important symbols/config
- PO primitives used throughout: `msgid`, `msgstr`, `msgid_plural`, `msgstr[n]`, and source markers `#:`.
- Header metadata:
  - `Language: ro`
  - `Plural-Forms: nplurals=3; plural=(n==1?0:(((n%100>19)||((n%100==0)&&(n!=0)))?2:1));`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `PO-Revision-Date: 2010-11-29 23:17+0000`
  - `Last-Translator: Arthur Țițeică <arthur.titeica@gmail.com>, 2013,2015`
- Entry/format profile:
  - 360 `msgid` entries, 8 plural entries.
  - 359 `#, c-format` entries.
  - 0 fuzzy flags, 0 obsolete (`#~`) blocks.

## Dependencies
- GNU gettext toolchain (`msgfmt`, `msgattrib`) for validation/compile.
- References strings extracted from 13 pacman source files (`src/pacman/*.c`), including `callback.c`, `conf.c`, `sync.c`, `util.c`, and `pacman-conf.c`.

## Integration role
Consumed at runtime by gettext when locale is Romanian, affecting interactive and non-interactive pacman UX text (progress phases, conflict questions, errors, and CLI help snippets).

## Risks
- `msgfmt --statistics` reports `344 translated messages, 15 untranslated messages`.
- Untranslated cluster is concentrated in newer sandbox/downloader and path-limit related text (`conf.c`, `pacman.c`, `sync.c`), so newer safety-feature messaging can fall back to English.
- Stale metadata (`PO-Revision-Date` from 2010) weakens maintainability signals for localization currency.

## Study notes
- File type/size: UTF-8 gettext catalog, 55,278 bytes, 2,049 lines.
- Integrity fingerprint: `sha256 28f411f94306b195b0a051966ed238fec49d406a402dc23c057cf7fb5efff7cd`.
- Untranslated items are mostly operational edge-case prompts/options (`--disable-sandbox*`, `sysroot`, path overflow, conflict prompts), suggesting baseline day-to-day flows are better covered than new/edge flows.
