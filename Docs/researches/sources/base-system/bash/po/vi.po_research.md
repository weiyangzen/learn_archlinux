# Research: sources/base-system/bash/po/vi.po

## Purpose
Vietnamese GNU gettext translation catalog for Bash user-facing strings (errors, diagnostics, builtin help text, and runtime messages). It localizes CLI output without changing Bash runtime logic.

## Important Symbols / Config
- File format: `.po` (UTF-8 gettext message catalog).
- Header metadata:
  - `Project-Id-Version: bash 4.4-beta1`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2015-10-18 07:47+0700`
  - `Language: vi`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation quality markers:
  - `#, fuzzy` indicates entries needing human review.
  - `#, c-format` marks format-string-sensitive messages.
- Contains active entries plus obsolete `#~` history entries for older upstream strings.

## Dependencies
- Consumed by GNU gettext toolchain during Bash i18n build/install (`msgfmt`-compiled `.mo` usage).
- String keys are tied to upstream Bash source references (`#:` lines), heavily from `builtins.c`, `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `expr.c`, and `shell.c`.

## Integration Role
- Acts as locale data for `vi` when Bash runs under Vietnamese locale settings.
- Covers both concise diagnostics and long-form builtin documentation blocks, so it impacts interactive UX, help discoverability, and script-debug readability for Vietnamese users.

## Risks
- Freshness mismatch: header shows new template extraction date (2025) but old PO revision date (2015), indicating translation lag risk.
- Completeness gaps: `msgfmt --statistics` reports `479 translated`, `113 fuzzy`, `20 untranslated`.
- Format safety risk: many `c-format` entries require strict placeholder parity; fuzzy/untranslated states can hide subtle placeholder drift.
- Catalog bloat/maintenance overhead from obsolete `#~` entries (present near file tail).

## Study Notes
- File size/shape: 226,521 bytes, 6,082 lines, UTF-8 text.
- Structural profile from full-file scan:
  - Active `msgid`: 613
  - Obsolete `#~ msgid`: 23
  - `c-format` flags: 247
  - `fuzzy` flags: 115
- Untranslated hotspots include newer internal/debug and edge-case messages (e.g., nameref, regex validation, coproc/debugger paths), suggesting most user-common strings are translated while newer/rarer flows need updates.
- One explicit translator guidance comment appears: informational prefix for `INFORM:` string.
