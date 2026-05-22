# Research: `sources/arch-packaging/pacman/src/pacman/po/zh_TW.po`

## Purpose
Traditional Chinese gettext catalog for pacman-related CLIs (`pacman`, `pacman-conf`, `testpkg`). Localizes command help, runtime operation logs, prompts, and failure diagnostics.

## Important Symbols / Config
- File metadata: UTF-8 gettext text, 1961 lines, 52206 bytes.
- Header keys:
  - `Language: zh_TW`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Plural-Forms: nplurals=1; plural=0;`
  - Transifex `Language-Team` URL for zh_TW.
- Coverage status (`msgfmt --statistics`): `359 translated`, `0 untranslated`.
- Contains translated entries for recent sandbox controls (`--disable-sandbox*`) and `pacman-conf --sysroot` options.

## Dependencies
- GNU gettext PO grammar with plural/singular handling.
- Runtime binding to pacman message IDs emitted from core modules (`conf.c`, `pacman.c`, `sync.c`, `util.c`, etc.) and helper tools (`pacman-conf.c`, `testpkg.c`).

## Integration Role
- Delivers complete `zh_TW` terminal UX for package lifecycle operations and system-maintenance flows.
- Supports user decisions by translating high-sensitivity prompts (conflict resolution, cache cleanup, transaction confirmation).
- Ensures parity with current POT for CLI option surface.

## Risks
- No untranslated entries; functional completeness is strong.
- Style/terminology consistency risk remains (mixed wording variants for similar concepts across historical entries).
- Header recency mismatch (`PO-Revision-Date` old vs. recent POT date) may reduce metadata trust for maintenance audits.

## Study Notes
- Keep regression checks with `msgfmt --check --statistics`.
- Perform targeted glossary review for repeated terms (`repository`, `dependency`, `hook`, `sandbox`) to reduce long-term drift.
- Validate placeholder integrity (`%s`, `%d`, `%zu`, `%jd`) during any future edits.
