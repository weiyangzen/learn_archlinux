# Research: sources/base-system/bash/po/zh_CN.po

## Purpose
This file is the Simplified Chinese (`zh_CN`) GNU gettext PO catalog for Bash user-facing text (errors, diagnostics, version banners, and builtin help text). It localizes strings extracted from Bash source modules and builtin definitions into Chinese for runtime locale display.

## File Metadata
- Path: `sources/base-system/bash/po/zh_CN.po`
- Type: UTF-8 text (GNU gettext PO format)
- Size: 210,234 bytes
- Total lines: 5,712
- Catalog header highlights:
  - `Project-Id-Version: bash 5.3-rc2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2025-06-03 21:24+0800`
  - `Language: zh_CN`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `X-Generator: Poedit 3.6`

## Important Symbols / Config
- Standard PO entry structure:
  - `#:` source references (e.g., `builtins.c`, `subst.c`, `shell.c`, `parse.y`)
  - `#, c-format` format-string sensitivity markers
  - `msgid` original English
  - `msgstr` Chinese translation
  - legacy/retired entries under `#~`
- Coverage and shape (from full-file parsing):
  - Active translation blocks: 613 (including header block)
  - Active translatable entries: 612
  - Obsolete blocks: 19
  - `c-format` flagged blocks: 246
  - `msgid_plural` entries: 1 (`builtins/help.def:133`)
  - `msgctxt` usage: none
  - Fuzzy flags: none detected
  - Active untranslated entries: none detected (non-header)
- Notable content domains:
  - Error and parser diagnostics (`parse.y`, `subst.c`, `test.c`, `trap.c`, `execute_cmd.c`)
  - Job control/signals (`jobs.c`, `siglist.c`)
  - Variable/array semantics (`variables.c`, `arrayfunc.c`)
  - Builtin UX and long help manuals (`builtins.c`, many `builtins/*.def`)

## Dependencies
- Build/runtime i18n stack:
  - GNU gettext PO->MO compilation flow (`msgfmt`/packaging pipeline)
  - Bash NLS support loading localized catalogs by locale (`zh_CN`)
- Source coupling:
  - Entry keys depend on exact upstream `msgid` text; upstream wording drift invalidates matches until PO is refreshed.
  - Format entries depend on placeholder parity and ordering (`%s`, `%d`, positional forms like `%2$s`).

## Integration Role
- Acts as the Chinese localization layer for Bash in this repository’s base-system source tree.
- Provides translated output for:
  - interactive help (`help`, builtin descriptions)
  - runtime failures and warnings
  - shell diagnostics and syntax errors
- Source reference distribution shows strongest integration with:
  - `builtins.c` (largest share)
  - `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`.

## Risks
- Format-string correctness risk:
  - 246 `c-format` entries require strict placeholder compatibility with `msgid`.
  - Some translations intentionally reorder placeholders using positional specifiers; regressions can occur if upstream format signatures change.
- Terminology consistency risk:
  - Large long-form help sections increase chance of terminology drift and punctuation/style inconsistencies over time.
- Upstream drift risk:
  - Bash updates can introduce/retire strings; stale `#~` entries and new `msgid`s require periodic reconciliation.
- Plural behavior edge risk:
  - Chinese plural rule is configured as single form (`nplurals=1`); tooling and translators must preserve this to avoid indexing mismatches.

## Study Notes
- The file includes translator guidance comments (Chinese) defining punctuation/quote conventions and consistency rules.
- This is not just terse UI strings: it includes extensive multi-line builtin manuals (longest blocks are large help texts), so review should include readability and technical fidelity, not only literal correctness.
- Obsolete entries are preserved for history/context and should not be treated as active runtime output.
- Practical QA focus points:
  - run `msgfmt --check` on updates,
  - verify `c-format` placeholder parity,
  - spot-check critical diagnostics (`parse.y`, `subst.c`, `jobs.c`) and high-visibility builtin help paths.
