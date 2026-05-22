# Research: `sources/base-system/bash/po/pt.po`

## Purpose
Portuguese (Portugal) GNU gettext catalog for Bash UI/runtime strings. It localizes diagnostics, builtin help text, parser/runtime errors, job-control messages, and shell builtin usage text from the Bash source tree.

## File Identity
- Path: `sources/base-system/bash/po/pt.po`
- Type: GNU gettext message catalogue (UTF-8 text)
- Size: 218,027 bytes
- Lines: 5,831
- Catalog header:
  - `Project-Id-Version: bash 5.3-rc2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2025-06-03 10:20+0100`
  - `Language: pt`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `X-Generator: Poedit 3.6`

## Important Symbols / Config
- PO primitives used:
  - `msgid` / `msgstr` translation pairs.
  - One pluralized entry (`msgid_plural` + `msgstr[0..1]`) for completion/help text.
  - `#, c-format` markers on format-sensitive strings.
  - `#:` source references back to C files / `.def` builtin definitions.
  - `#~` obsolete entries retained for translation history.
- Coverage metrics (parsed from file):
  - 613 active messages, 612 translated, 0 active untranslated.
  - 13 obsolete entries.
  - 246 `c-format` entries.

## Dependencies
- Upstream extractor/build toolchain: GNU gettext (`msgfmt`, `msgattrib`) and Bash i18n build flow.
- Depends on stable placeholder/escape semantics of C format strings (`%s`, `%d`, `%c`, etc.) and shell-visible control sequences.
- Bound to Bash source message keys; any upstream msgid churn requires catalog refresh/merge.

## Integration Role
- Consumed during Bash localization build to produce machine object catalogs (`.mo`) and provide Portuguese runtime text.
- Cross-cuts many subsystems via references: `builtins.c`, `jobs.c`, `variables.c`, `subst.c`, `parse.y`, `shell.c`, `lib/malloc/malloc.c`, and multiple `builtins/*.def` files.
- Provides both end-user output (errors/help) and developer-facing diagnostics translated for locale users.

## Risks / Quality Notes
- `msgfmt --check --statistics` succeeds for translation completeness but emits warnings about control escapes in localized strings:
  - bell `\a` near line 1037,
  - carriage-return `\r` sequence near line 1380,
  - backspace `\b` sequence near line 3883.
  These may be intentional (terminal behavior parity) but should be reviewed for translator intent vs. accidental escape drift.
- High `c-format` density increases regression risk if placeholder order/types diverge from source updates.
- Obsolete segment at file tail indicates prior msgids retained; harmless for runtime but can hide stale terminology if not pruned periodically.

## Study Notes
- Translation style is pt-PT specific and consistent with shell terminology (`consola`, `descritor`, `subscrito`, etc.).
- Catalog is effectively near-complete for active strings at this revision.
- For future maintenance, prioritize checks on:
  1. format placeholder fidelity on `#, c-format` entries,
  2. escape-sequence intent in long builtin help blocks,
  3. msgmerge churn from Bash version bumps.
