# Research: sources/base-system/glibc/po/eo.po

Source group: `group-002519-efc6a17d7e36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/po/eo.po`

**Purpose**
- Esperanto (`eo`) gettext catalog for glibc user-facing diagnostics/help text.
- Translates messages emitted by many glibc components (argp, dynamic linker tools, iconv, locale tools, NSS/NSCD, RPC, timezone, errno/signal strings).

**Important Symbols / Configuration**
- Standard PO structure: `msgid` (source English) → `msgstr` (Esperanto translation).
- Header metadata includes:
  - `Project-Id-Version: libc 2.31.9000`
  - `POT-Creation-Date: 2026-01-19`
  - `PO-Revision-Date: 2020-12-30`
  - `Language: eo`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Source references (`#:`) map each entry to originating code paths and lines.
- Format-sensitive flags appear (e.g., `#, c-format`, `#, sh-format`), requiring placeholder compatibility.

**Dependencies**
- GNU gettext PO toolchain for extraction/merge/compile.
- glibc source message templates (`POT`) and runtime lookup via locale infrastructure.
- Tight coupling to message format contracts (`%s`, `%d`, escaped newlines, shell-escaped text).

**Integration Role**
- Provides localized CLI/runtime output across core system utilities and library error reporting when Esperanto locale is active.
- Acts as a cross-module i18n layer: one catalog serves messages from many subprojects inside glibc.

**Risks**
- Header date mismatch suggests staleness risk: POT (2026) is newer than PO revision (2020), so untranslated/obsolete strings are likely.
- Placeholder/escape drift risk (`printf`/shell format strings) can cause malformed output or runtime formatting issues.
- Terminology consistency risk across domains (linker, networking, locale, signals, RPC) due to very broad surface area.
- Some entries appear typo-prone (example patterns in translated option/help text), indicating need for QA pass.

**Study Notes**
- Prioritize checks for:
  - format-string parity (`msgid` vs `msgstr`)
  - untranslated/fuzzy/obsolete entries after POT sync
  - consistency of technical terms (ELF, cache, namespace, signal, RPC, timezone).
- Validate plural handling against Esperanto rule already declared.
- For maintenance, run `msgmerge` against current POT and review only changed/added entries first to reduce review scope.

