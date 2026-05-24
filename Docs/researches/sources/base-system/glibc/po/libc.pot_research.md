# Research: sources/base-system/glibc/po/libc.pot

Source group: `group-002531-3dda08ddc715`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/po/libc.pot`

- **Purpose**: Master gettext template (`.pot`) for glibc user-facing diagnostics, help text, and status/error strings across many subsystems.
- **Important symbols/configuration**:
  - Header metadata: `Project-Id-Version: libc 2.42.9000`, `POT-Creation-Date: 2026-01-19`.
  - `msgid` entries are canonical English source strings; `msgstr ""` placeholders indicate untranslated template entries.
  - Source references (`#:`) map each string to exact C/shell source locations.
  - Format flags (`#, c-format`, `#, sh-format`) mark strings requiring strict placeholder compatibility.
- **Dependencies**:
  - GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and glibc build i18n flow.
  - Directly coupled to messages in modules like `elf/*`, `locale/*`, `nscd/*`, `nss/*`, `posix/*`, `timezone/*`, etc.
- **Integration role**:
  - Upstream source-of-truth for all locale `.po` files.
  - Drives translation updates and runtime localized output for glibc tools/libraries.
- **Risks**:
  - Placeholder-sensitive strings can break if translators alter `%` specifiers/order incorrectly.
  - Large cross-module surface means frequent churn; stale locale files are likely if not regularly merged.
  - Security/ops diagnostics rely on precise wording; mistranslation can hinder debugging.
- **Study notes**:
  - Prioritize auditing `c-format`/`sh-format` entries and critical runtime-loader/network/security messages.
  - Track high-churn areas (`elf`, `locale`, `nscd`, `timezone`) for translation drift.
  - Use this file as baseline when evaluating coverage/completeness of language-specific `.po` files.

## FILE: `sources/base-system/glibc/po/lt.po`

- **Purpose**: Lithuanian translation catalog for glibc messages.
- **Important symbols/configuration**:
  - Header shows legacy lineage: `Project-Id-Version: libc-2.7`, `PO-Revision-Date: 2009-02-12`, while POT date is 2026.
  - Locale metadata: `Language: lt`, `Plural-Forms: nplurals=3; ...` (Lithuanian plural logic).
  - Contains translated `msgstr` values for a subset of `libc.pot` `msgid`s; many entries preserve `c-format` requirements.
- **Dependencies**:
  - Must stay synchronized with `libc.pot` via gettext merge workflow.
  - Validated by `msgfmt` checks (especially format-string safety).
- **Integration role**:
  - Provides Lithuanian runtime/help/error output where available.
  - Falls back to English for untranslated/missing/new strings.
- **Risks**:
  - Clear version/date gap suggests potential staleness and partial coverage versus current `libc.pot`.
  - Format or escaping mismatches in translated strings can cause runtime formatting issues.
  - Terminology consistency risk across subsystems due long-lived incremental updates.
- **Study notes**:
  - Compare against current `libc.pot` to quantify missing/fuzzy/outdated entries.
  - Re-run `msgmerge` and `msgfmt --check-format` as first maintenance pass.
  - Review critical domains first (dynamic loader, locale tooling, NSS/NSCD, timezone diagnostics).

