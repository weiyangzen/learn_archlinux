# Research: `sources/arch-packaging/pacman/src/pacman/po/sr.po`

## Purpose
Serbian (Cyrillic, `Language: sr`) GNU gettext catalog for pacman CLI/user-facing text. It localizes output from transaction callbacks, config parsing, sync/query/remove flows, and `pacman-conf`/`testpkg` helper tools.

## Important symbols/config
- File type: UTF-8 `.po`, size `58693` bytes.
- Header highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Language: sr`
  - `Plural-Forms: nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);`
- Coverage metrics (from `msgfmt --statistics`): `302 translated`, `57 untranslated` messages.
- Structural metrics: `360 msgid`, `364 source-reference lines`, `8 plural entries`, `359 c-format entries`.
- Provenance checksum: `sha256 ffceef794ea67d8c8c93074727ffa1fa5c3a833df6a603b1c3846ec45812d6ad`.

## Dependencies
- GNU gettext toolchain semantics (`msgid`, `msgstr`, plural indexes, `c-format` placeholders).
- Pacman source references embedded in `#:` comments, mainly:
  - `src/pacman/pacman.c` (option/help text)
  - `src/pacman/util.c` (UI/status text)
  - `src/pacman/callback.c`, `sync.c`, `package.c`, `conf.c`, `check.c`
  - `src/pacman/pacman-conf.c`, `src/util/testpkg.c`

## Integration role
Compiled into pacman localization artifacts (e.g., `.mo`) and loaded at runtime when Serbian locale resolves to `sr`. Impacts both safety/confirmation prompts and operational diagnostics (dependency failures, signatures, filesystem checks, CLI usage output).

## Risks
- Significant untranslated surface in critical paths (not only help text): examples include conflict prompts (`callback.c:468/479`), PGP import prompts, checksum diagnostics, sandbox/download-user errors, and many `pacman-conf`/`testpkg` strings.
- Translator metadata appears stale (`PO-Revision-Date` and `Last-Translator` legacy values) versus recent POT date; indicates maintenance lag risk.
- Mix of untranslated CLI options can degrade usability and operator trust during recovery/error workflows.

## Study notes
- No fuzzy or obsolete entries detected.
- Untranslated set is concentrated in newer/extended option text and administrative tooling; prioritize:
  1. Transaction decision prompts (`callback.c`).
  2. Config/security diagnostics (`conf.c`, checksum/sandbox lines).
  3. `pacman-conf` and `testpkg` usage/help blocks.
