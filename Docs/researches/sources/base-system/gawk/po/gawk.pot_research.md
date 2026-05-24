# Research: sources/base-system/gawk/po/gawk.pot

Source group: `group-002149-d009045dee8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/po/fr.po`
- **Purpose**: French localization catalog for gawk runtime/diagnostic/debugger messages.
- **Important symbols/config**:
  - Header indicates active maintenance: `Project-Id-Version: gawk 5.3.66`, `POT-Creation-Date: 2026-02-22`, `PO-Revision-Date: 2026-02-12`, `Language: fr`.
  - `Plural-Forms: nplurals=2; plural=(n > 1);` controls plural selection.
  - Heavy use of `#, c-format` entries with placeholders (`%s`, `%d`, `%.*s`, `%ld`) that must stay structurally exact.
- **Dependencies**:
  - GNU gettext PO workflow (`msgmerge`, `msgfmt`) and gawk source msgids from many modules (`awkgram.y`, `io.c`, `debug.c`, `builtin.c`, etc.).
- **Integration role**:
  - Consumes msgids from template (`gawk.pot`) and provides French `msgstr`; compiled output is used when locale is `fr`.
- **Risks**:
  - Placeholder/order mismatch risk in `c-format` strings.
  - Large surface area (parser/debugger/errors/extensions) increases drift chance after upstream msgid updates.
  - Minor translation-quality typos appear present (wording/typo-level), worth lint/review pass.
- **Study notes**:
  - This is a near-current, high-coverage catalog; use it as the “modern maintained locale” baseline when comparing other PO files.

## `sources/base-system/gawk/po/ga.po`
- **Purpose**: Irish localization catalog for gawk, but clearly legacy/stale.
- **Important symbols/config**:
  - Header is old: `Project-Id-Version: gawk 3.1.5h`, `POT-Creation-Date: 2011-03-18`, `PO-Revision-Date: 2007-10-01`.
  - `Content-Type: ... charset=ISO-8859-1`; visible mojibake (`�`) suggests encoding/display mismatch.
  - Many `#, fuzzy` entries and historical `#~` obsolete strings.
- **Dependencies**:
  - Same gettext toolchain, but tied to much older msgid set and line references.
- **Integration role**:
  - Intended Irish locale file, but likely far behind current `gawk.pot`; likely low runtime coverage for modern diagnostics/features.
- **Risks**:
  - High drift from current source/template (missing new msgids, outdated semantics).
  - Encoding risk can corrupt translator workflow or runtime readability if not converted/validated.
  - Fuzzy/obsolete density increases uncertainty of translation correctness.
- **Study notes**:
  - Treat as migration candidate: rebase with `msgmerge` against current POT, normalize encoding to UTF-8, then triage fuzzy/obsolete entries.

## `sources/base-system/gawk/po/gawk.pot`
- **Purpose**: Canonical gettext template containing all translatable gawk msgids (no translations).
- **Important symbols/config**:
  - `Project-Id-Version: GNU gawk 5.4.0`, `POT-Creation-Date: 2026-02-22`.
  - Boilerplate translator header fields (`PO-Revision-Date`, `Last-Translator`, `Language`) intentionally unset.
  - Includes translator-sensitive flags/comments (`c-format`, translator notes) and exact source references.
- **Dependencies**:
  - Generated from source tree extraction (`xgettext`-style pipeline) across core, debugger, extensions, regex, CLI parsing, MPFR, etc.
- **Integration role**:
  - Source of truth for locale sync; locale `.po` files should be merged from this template and compiled for runtime.
- **Risks**:
  - Any msgid churn in source creates immediate downstream merge debt for all locales.
  - Format-string complexity means translation QA must enforce placeholder integrity.
- **Study notes**:
  - Use this file to measure locale freshness (header dates, untranslated count, fuzzy count) and prioritize maintenance (e.g., `ga.po` first).

