# Research: `sources/arch-packaging/pacman/src/pacman/po/sl.po`

## Purpose
Slovenian (`sl`) gettext catalog for pacman localization, covering transaction lifecycle text, query/sync diagnostics, dependency/conflict prompts, and `pacman-conf` user help.

## Important symbols/config
- Uses standard gettext catalog constructs (`msgid`, `msgstr`, `msgid_plural`, `msgstr[n]`, `#:` references).
- Header metadata:
  - `Language: sl`
  - `Plural-Forms: nplurals=4; plural=(n%100==1 ? 0 : n%100==2 ? 1 : n%100==3 || n%100==4 ? 2 : 3);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `PO-Revision-Date: 2010-11-29 23:17+0000`
  - `Last-Translator: 35e31c1f7beb9a73365b56f93b1457f5_fbd83d3, 2014`
- Entry/format profile:
  - 360 `msgid` entries, 8 plural entries.
  - 359 entries marked `#, c-format`.
  - 0 fuzzy flags, 0 obsolete sections.

## Dependencies
- GNU gettext toolchain for parsing and format checks.
- Binds to messages extracted from 13 pacman C modules, with heavy references to `callback.c`, `sync.c`, `pacman.c`, and `pacman-conf.c`.

## Integration role
Supplies Slovenian runtime strings shown by pacman/pacman-conf in normal operations and failure paths. When entries are missing, gettext fallback behavior surfaces non-localized (English) text.

## Risks
- Noticeable coverage deficit: `300 translated messages, 59 untranslated messages`.
- Untranslated concentration is high in `pacman-conf.c` (21 messages) and `sync.c`/`pacman.c`, leading to mixed-language CLI help and repository/sync diagnostics.
- Core visible strings such as pre/post transaction hook messages and several dependency/conflict paths are still untranslated, affecting first-line UX.

## Study notes
- File type/size: UTF-8 gettext catalog, 51,364 bytes, 2,029 lines.
- Integrity fingerprint: `sha256 6f6df12214f676a1907165cfff3a0717095b0670e97eef44d794f13fec52153f`.
- Format checks pass; primary maintenance priority is translation completion rather than syntax repair.
