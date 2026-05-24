# Research: sources/base-system/glibc/po/nb.po

Source group: `group-002532-71ddb766eeb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/po/nb.po`

- **Purpose**: Norwegian Bokmål (`nb`/historically `no`) gettext catalog for glibc and bundled userland tools, mapping English `msgid` strings to localized `msgstr` output.
- **Important symbols/config**:
  - PO header metadata: `Project-Id-Version: libc 2.3.2`, `POT-Creation-Date: 2026-01-19`, `PO-Revision-Date: 2003-08-28`, `Language: no`, UTF-8 encoding.
  - Core PO constructs: `msgid`, `msgstr`, source refs (`#:`), format flags (`#, c-format`), translator comments.
  - Many format-sensitive entries (`%s`, `%d`, `%.*s`, `%1$s`) and quoted literals (e.g., `` `END %1$s' ``) that must remain structurally exact.
- **Dependencies**:
  - GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and glibc i18n build/install flow.
  - Runtime locale selection (`LANG/LC_MESSAGES`) determines when these strings are used.
  - Depends semantically on source strings in many glibc components (`argp`, `catgets`, `elf`, `iconv`, `locale`, `nscd`, `nss`, `posix`, `sunrpc`, `timezone`, etc.).
- **Integration role**:
  - Central localization asset spanning CLI help, diagnostics, errno/signal text, and subsystem-specific errors.
  - Tightly coupled to exact upstream `msgid`s; source-string changes can orphan translations until merged.
- **Risks**:
  - **Staleness**: header shows very old translation revision vs new POT date; likely terminology drift and untranslated/obsolete areas.
  - **Format-string safety**: placeholder mismatch or reordered specifiers can break output or crash in strict format paths.
  - **Consistency/quality**: mixed legacy wording, typos, and uneven terminology across subsystems can hurt operator clarity.
  - **Locale tag ambiguity**: `Language: no` (legacy) vs modern `nb` conventions may need normalization depending on tooling expectations.
- **Study notes**:
  - Prioritize auditing all `c-format` entries first (placeholder parity and ordering).
  - Diff against current POT to quantify untranslated/obsolete/fuzzy coverage.
  - Build validation with `msgfmt --check-format` and targeted runtime smoke tests on high-impact tools (`iconv`, `localedef`, `nscd`, `getent`, `zic`).


