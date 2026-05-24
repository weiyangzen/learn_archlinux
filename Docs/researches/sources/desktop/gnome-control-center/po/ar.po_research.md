# Research: sources/desktop/gnome-control-center/po/ar.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/ar.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ar.po/chunk-4087024e05f2-00001-of-00002_research.md` |
| 2 | 262144-328964 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ar.po/chunk-4087024e05f2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4087024e05f2-00001-of-00002`

### `sources/desktop/gnome-control-center/po/ar.po` (chunk 1/2)

- **Purpose**
  - Arabic localization catalog for GNOME Control Center (Settings), mapping UI source strings (`msgid`) to Arabic (`msgstr`) across many panels (Applications, Network, Power, Privacy, Users, etc.).
  - This chunk includes active translations plus obsolete historical entries (`#~`).

- **Important symbols/configuration**
  - PO header metadata:
    - `Project-Id-Version: gnome-control-center master`
    - `POT-Creation-Date` / `PO-Revision-Date` (both 2019-03-17 in this chunk)
    - `Language: ar`
    - `Plural-Forms: nplurals=6; ...` (Arabic 6-form plural logic)
    - `X-Project-Style: gnome`
  - Core PO constructs used heavily:
    - `msgid` / `msgstr`
    - `msgctxt` for disambiguation (e.g., status labels, calibration quality, printer states)
    - `msgid_plural` with indexed `msgstr[0..5]`
    - `#, c-format` placeholders (`%s`, `%d`, etc.)
    - `#, fuzzy` markers (needs translator review)
    - Obsolete strings prefixed `#~`

- **Dependencies**
  - Standard GNU gettext toolchain/runtime behavior (PO parsing, `msgfmt` compilation to MO, runtime lookup).
  - Tight coupling to source keys in C/UI/XML/desktop/policy/gschema files referenced by `#:` comments.

- **Integration role**
  - Central i18n asset for Arabic UI in GNOME Settings.
  - Impacts user-facing text in dialogs, toggles, error messages, search keywords, accessibility labels, and security/network flows.
  - Correctness is especially important where placeholders, plural forms, and contextual strings drive runtime formatting.

- **Risks observed in this chunk**
  - **Translation completeness gaps:** several entries have empty `msgstr ""` (untranslated strings).
  - **Quality drift markers:** multiple `#, fuzzy` entries indicate uncertain/outdated translations.
  - **Terminology/consistency issues:** mixed transliteration/wording and some apparent typos across long catalog sections.
  - **Formatting risks:** many `c-format` strings require exact placeholder preservation; any mismatch can break runtime output.
  - **Search keyword behavior:** desktop search-term entries mix Arabic and English tokens; poor choices can reduce discoverability.

- **Study notes (next pass)**
  - Validate this PO with `msgfmt --check` and dedicated placeholder checks.
  - Review all `fuzzy` and empty `msgstr` entries first (highest localization debt).
  - Run terminology consistency pass for recurring UI nouns (permissions, profiles, security, network terms).
  - Since this is **chunk 1/2**, confirm whether additional untranslated/fuzzy/obsolete blocks appear in chunk 2 before final assessment.

### Chunk 2: `chunk-4087024e05f2-00002-of-00002`

## `sources/desktop/gnome-control-center/po/ar.po` (chunk 2/2, partial file)

### Purpose
This chunk is an Arabic (`ar`) gettext catalog segment for GNOME Control Center UI strings, mostly historical/obsolete entries marked with `#~`. It preserves prior translations for many settings panels (display, network, power, accounts, accessibility, printers, input devices, etc.).

### Important symbols / configuration
- `msgid` / `msgstr`: source English string to Arabic translation.
- `#~`: obsolete translation unit (kept for history; normally ignored at runtime).
- `msgctxt`: disambiguates same English words by UI context (for example `proxy method`, `printer state`, `Password strength`).
- `msgid_plural` + indexed `msgstr[n]`: Arabic plural handling (6 forms appears in entries like `%u active`, `%i year/month/week`).
- `#, fuzzy`: translation flagged as uncertain/outdated.
- Format and UI markers present and must be preserved exactly:
  - printf placeholders: `%s`, `%d`, `%u`, `%.0lf%%`
  - mnemonic underscores in labels (`_Search`, `_Options`)
  - escaped newlines and inline markup (`\n`, `<a href=...>`, `<b>...</b>`)

### Dependencies
- GNU gettext toolchain (`msgfmt`, `msgmerge`, PO parsing rules).
- GNOME Control Center i18n integration (panel strings exported from code/UI definitions).
- Arabic locale rules (plural forms, RTL presentation).

### Integration role
This file is the Arabic localization resource for gnome-control-center; this chunk specifically acts as translation memory for removed/renamed strings and older UI flows.

### Risks
- Placeholder/mnemonic drift can break runtime formatting or keyboard shortcuts if reactivated.
- `fuzzy`/obsolete entries can hide stale wording quality issues.
- Mixed punctuation/ellipsis styles and occasional apparent typos may reduce consistency.
- Old strings reference deprecated tech/UX flows, creating maintenance noise.

### Study notes
- Treat this chunk as historical i18n debt, not active UI truth.
- If cleaning: validate with `msgfmt --check-format`, audit `fuzzy`, and prune obsolete units only with upstream localization workflow alignment.
