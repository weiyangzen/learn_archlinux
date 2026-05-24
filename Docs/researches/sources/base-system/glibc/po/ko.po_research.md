# Research: sources/base-system/glibc/po/ko.po

Source group: `group-002530-a875437f3257`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/po/ko.po`

### Purpose
Korean localization catalog for glibc/userland messages, mapping English `msgid` strings to Korean `msgstr` translations. It covers diagnostics/help text across many glibc components (dynamic linker, `ldconfig`, `iconv`, `localedef`, `nscd`, `getopt`, `zic`, `rpc`, etc.).

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: GNU libc 2.42.9000`
  - `POT-Creation-Date: 2026-01-19`
  - `PO-Revision-Date: 2026-01-20`
  - `Language: ko`, UTF-8 text encoding
  - `Last-Translator` and team contact fields are present.
- Standard gettext structure:
  - Source references (`#:`) tie each message to exact C/shell source paths.
  - Flags like `#, c-format` and `#, sh-format` indicate format-string constraints.
- Content scope is very broad: command help/usage text, runtime loader errors, locale compiler/parser diagnostics, network/NIS/RPC errors, signal/error name tables.

### Dependencies
- Relies on gettext toolchain semantics (`msgid`/`msgstr`, `msgfmt` validation).
- Coupled to upstream glibc source strings from many subsystems; updates in C sources require synchronized PO updates.
- Format safety depends on placeholders remaining structurally compatible with source (`%s`, `%d`, positional formats, escaped newlines, shell-escaped backticks).

### Integration role
- Feeds localized output for glibc utilities and diagnostics when locale is Korean (`LANG/LC_MESSAGES=ko*`).
- Acts as a cross-module UX layer: one file centralizes Korean messaging for many binaries/libraries in the base system.
- During build/release, this PO is compiled and packaged into locale message catalogs used at runtime.

### Risks
- Format-string mismatch risk in `c-format`/`sh-format` entries can cause runtime formatting errors or broken output.
- Escaping/quoting complexity (`\\n`, backticks, `%<PRIuMAX>`, positional specifiers) increases regression risk during edits.
- Some translator comments indicate uncertainty on specific technical terms; semantic drift or awkward terminology is possible.
- Very large surface area means upstream string churn can leave stale/outdated translations if not continuously merged.

### Study notes
- Prioritize automated checks: `msgfmt --check-format` and diff against updated POT.
- Review high-impact domains first: dynamic linker (`elf/dl-*`), `ldconfig`, `localedef`, `nscd`, `getopt`, and timezone tools.
- For future maintenance, track entries with complex format directives and shell-escaped help text as “hot spots.”

