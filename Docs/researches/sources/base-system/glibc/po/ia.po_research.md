# Research: sources/base-system/glibc/po/ia.po

Source group: `group-002525-068f1ca9aa1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/po/hu.po`

### Purpose
- Hungarian (`hu`) gettext catalog for glibc user-facing diagnostics/help text.
- Localizes messages from many glibc components (`argp`, `catgets`, `elf`, `iconv`, `locale`, `nscd`, `posix`, `sysdeps`, etc.).

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: libc 2.10.1`
  - `POT-Creation-Date: 2026-01-19`
  - `PO-Revision-Date: 2009-08-04`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses `#, c-format` / `#, sh-format` entries, so placeholder fidelity (`%s`, `%d`, `%.*s`, escapes) is critical.
- Source references (`#: file:line`) map each `msgid` to originating code paths.

### Dependencies
- Depends on gettext toolchain behavior (`msgfmt`, runtime `gettext` lookup).
- Coupled to exact upstream English `msgid` strings and format signatures in glibc sources.
- Depends on locale settings selecting Hungarian catalog at runtime.

### Integration role
- Provides localized CLI help/errors and runtime diagnostics for glibc utilities and library error paths.
- Acts as translation layer only; does not alter control flow, but affects operability/debuggability for Hungarian users.

### Risks
- Staleness risk: very old `PO-Revision-Date` (2009) versus 2026 POT date.
- Potential translation defects visible in snippet:
  - Typo in Hungarian text (“alapértlemezés”).
  - Suspicious format corruption in one string: `("... \"%s2) ...")` for `unknown directive` (likely `%s` mismatch/typo).
- Format-string mismatch risk in general (`c-format` entries can break output or fail checks if placeholders diverge).

### Study notes
- Prioritize automated validation: `msgfmt --check-format` and consistency checks against current POT.
- Review entries with escaped quotes/backslashes and shell-format messages first.
- Compare coverage against newer catalogs to identify missing or obsolete translations.


## FILE: `sources/base-system/glibc/po/ia.po`

### Purpose
- Interlingua (`ia`) gettext catalog for glibc diagnostics/help text.
- Covers broad glibc surface: dynamic linker (`elf/*`), locale tooling, iconv, networking helpers, profiling tools, etc.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: libc 2.17-pre1`
  - `POT-Creation-Date: 2026-01-19`
  - `PO-Revision-Date: 2013-04-26`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Includes newer msgids not seen in the Hungarian excerpt (e.g., `elf/dl-hwcaps.c`, newer `dl-open`/TLS diagnostics), suggesting broader sync with newer source epochs.
- Heavy use of `c-format`/`sh-format` entries; exact placeholder/escape preservation is mandatory.

### Dependencies
- Same gettext dependency chain (`msgfmt` validation + runtime lookup).
- Tight coupling to exact `msgid` text and source message evolution.
- Runtime selection depends on locale environment choosing `ia`.

### Integration role
- Supplies Interlingua output for glibc command help, linker/loader errors, locale compiler diagnostics, and related utilities.
- Improves accessibility for Interlingua-speaking users without changing program semantics.

### Risks
- Also stale relative to 2026 POT (`PO-Revision-Date` 2013).
- Linguistic/quality drift risk as upstream diagnostics evolve.
- Format safety risk across many `c-format` strings, especially in complex locale/parser error messages.

### Study notes
- Run strict format checks and diff against current POT to quantify untranslated/obsolete/fuzzy entries.
- Audit dynamic-linker and locale-tool messages first; they are dense and failure-prone if placeholders diverge.
- Use cross-file comparison (`hu.po` vs `ia.po`) to spot missing modern message domains and synchronization gaps.

