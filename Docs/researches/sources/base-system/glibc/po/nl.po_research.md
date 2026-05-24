# Research: sources/base-system/glibc/po/nl.po

Source group: `group-002533-72dddae062a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/po/nl.po`

**Purpose**
- Dutch (`nl`) gettext catalog for glibc user-facing strings: CLI help, diagnostics, runtime linker errors, locale tooling messages, NSS/NIS/NSCD text, timezone tool output, signal/error names.
- Maps `msgid` (English source text) to `msgstr` (Dutch translation), with source references (`#:`) to originating C/shell files and lines.

**Important symbols / configuration**
- PO header metadata is significant:
  - `Project-Id-Version: libc-2.42.9000`
  - `POT-Creation-Date: 2026-01-19`
  - `PO-Revision-Date: 2026-01-25`
  - `Language: nl`, `charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Format flags (`c-format`, `sh-format`) indicate placeholder-sensitive entries that must preserve `%` tokens and escaping.
- Embedded translator comments and `FIXME` notes indicate known ambiguity or source-string quality issues.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and glibc i18n build/install flow.
- Runtime locale selection (`LANG/LC_*`) determines when this catalog is used.
- Tight coupling to upstream source strings from many glibc subsystems; msgid drift requires sync with updated POT.

**Integration role**
- Central localization surface for glibc binaries and libraries; affects UX/operability of core system tools in Dutch.
- Cross-cutting impact: a single catalog file influences output from many commands (`ldconfig`, `localedef`, `iconv`, `nscd`, `zic`, etc.).

**Risks**
- Placeholder mismatch (`%s`, `%d`, positional formats, escaped newlines) can break output or cause runtime format errors.
- Shell-escaped strings (`\\n`, backticks, `$vars`) are fragile and easy to mistranslate.
- Inconsistent terminology across subsystems can reduce operator clarity during incidents.
- Large file size increases merge-conflict and stale-translation risk when upstream msgids change.
- Some translations are intentionally adapted from vague originals; potential divergence from upstream intent should be reviewed case-by-case.

**Study notes**
- Validate with strict checks (`msgfmt -c`) and focus review on `c-format`/`sh-format` entries first.
- Diff against current POT to identify obsolete/new/untranslated entries before semantic review.
- Build a glossary for repeated technical terms (cache, linker, namespace, locale, signal) to improve consistency.
- Prioritize high-impact paths: dynamic loader/linker errors, `nscd`, locale compilation, timezone tools, and security/permission diagnostics.

