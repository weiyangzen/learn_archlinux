# Research: `sources/arch-packaging/pacman/src/pacman/po/fi.po`

## Purpose
Finnish GNU gettext catalog for the `pacman` CLI. It localizes user-facing runtime messages (transactions, dependency/conflict checks, config errors, prompts, and help text).

## Important symbols/config
- Gettext entry primitives: `msgid`, `msgstr`, `msgid_plural`, `msgstr[n]`, source refs `#:`.
- Format-safety marker: extensive `#, c-format` usage (359 entries flagged).
- Header metadata:
  - `Language: fi`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Report-Msgid-Bugs-To: pacman GitLab issues`
- Structural counts (full-file parse): 360 entries, 8 plural entries, 364 source-reference lines across 14 source files.

## Dependencies
- Consumed by gettext tooling (`msgfmt`) during packaging/build to produce binary translation artifacts.
- Bound to upstream strings extracted from `src/pacman/*.c` and `src/util/testpkg.c` (largest coverage in `pacman.c`, `util.c`, `callback.c`, `sync.c`, `package.c`).

## Integration role
Provides Finnish localization for pacman front-end behavior and diagnostics. It directly affects operator UX for confirmations, error handling, and status progress output.

## Risks
- Coverage gap: `msgfmt --statistics` reports **286 translated, 73 untranslated**.
- Multiple operational prompts remain untranslated (e.g., conflict/remove prompts, key import prompts), which can cause mixed-language UX in critical flows.
- Header `PO-Revision-Date` is legacy/stale (`2010-11-29`) and not representative of current update recency.

## Study notes
- File type: UTF-8 gettext catalog; size 50,662 bytes.
- Integrity snapshot: SHA-256 `43a2492559bc0b80b4b92aa655aa282b7d889aa77f9237c8ea5cb37b5f208887`.
- Validation: `msgfmt -c` passes (no syntax/format consistency errors).
