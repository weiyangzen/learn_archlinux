# Research: sources/desktop/gnome-control-center/po/eu.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/eu.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/eu.po/chunk-fdea2cbe6a8e-00001-of-00002_research.md` |
| 2 | 262144-408976 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/eu.po/chunk-fdea2cbe6a8e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fdea2cbe6a8e-00001-of-00002`

### `sources/desktop/gnome-control-center/po/eu.po` (chunk `00001/00002`)

**Purpose**
- Basque (`eu`) gettext catalog for `gnome-control-center`.
- Provides localized UI text across many Settings panels (Apps, Network, Privacy, Power, Printers, Users, etc.).

**Important symbols / configuration**
- Standard gettext structure: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`/`msgstr[n]`, and source refs via `#:`.
- Header metadata is meaningful for tooling and release sync:
  - `Project-Id-Version: gnome-control-center master`
  - `POT-Creation-Date: 2026-03-28`
  - `PO-Revision-Date: 2026-03-30`
  - `Language: eu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Many entries are flagged `c-format`, so placeholder order/count must match.
- Mnemonics use `_` prefixes (e.g., `_Cancel`, `_Add`) and must remain unique/usable per dialog.
- Markup-bearing strings appear (e.g., `<a href=...>`, `<b>...</b>`) and require tag-safe translation.

**Dependencies**
- GNU gettext runtime and build-time extraction/merge flow (`.po` from `.pot`).
- Tightly coupled to upstream source strings in `.blp`, `.ui`, `.c`, and `.desktop.in` files referenced in `#: ...`.
- Relies on GNOME localization conventions (mnemonics, plural rules, context disambiguation via `msgctxt`).

**Integration role**
- Acts as a cross-cutting localization layer for the whole control-center UX.
- Translated status/error/security/privacy wording directly affects user trust and correctness of system operations.
- Desktop metadata/search keyword localization in `.desktop.in` strings impacts discoverability in GNOME Settings search.

**Risks observed in this chunk**
- Placeholder and plural mismatches can break runtime formatting or show wrong counts.
- Mnemonic collisions (`_`) can reduce keyboard accessibility.
- Markup/escaping mistakes can break rendering.
- Terminology consistency risk across many modules (same concept appears in multiple panels).
- At least one entry appears suspicious/mixed-language and likely needs review (the long ICC profile instruction string around `cc-color-panel.ui:313`).

**Study notes**
- Prioritize QA on: `c-format` entries, plural forms, markup strings, and security/privacy-critical dialogs.
- Run automated checks (`msgfmt --check` / gettext lint equivalents) plus UI smoke tests for dialogs with accelerators.
- Compare repeated terms (e.g., “Disabled”, “Automatic”, “Network”, “Security”) for consistency before finalizing translations.

### Chunk 2: `chunk-fdea2cbe6a8e-00002-of-00002`

## Chunk Notes: `sources/desktop/gnome-control-center/po/eu.po` (chunk 2/2)

### Purpose
This chunk is the latter half of the Basque (`eu`) gettext catalog for GNOME Control Center. It localizes UI text across multiple panels, especially:
- Users
- Universal Access
- Wacom
- Wellbeing
- WWAN (mobile network)
- Shell/app metadata
- Subproject `gvc` audio strings  
It also includes many obsolete translations (`#~`) retained for history.

### Important symbols / localization mechanics
- `msgid` / `msgstr`: source string to Basque translation mapping.
- `msgctxt`: disambiguation for identical English strings in different UI contexts.
- `msgid_plural` + `msgstr[0|1]`: plural handling.
- `#, c-format`: formatted strings requiring placeholder fidelity (`%s`, `%u`, `%d`, `%ld`, positional `%1$u` etc.).
- Keyboard accelerators via leading underscore (`_`) and mnemonic markers inside words.
- Translator constraints in comments:
  - Keep semicolon-delimited search keywords format (and trailing `;`).
  - Preserve format placeholders and special punctuation expectations.

### Dependencies and integration role
- Consumed by gettext at build/runtime; keys originate from:
  - `.blp` UI blueprints
  - `.c` source files
  - `.desktop.in`, `.policy.in`, `.gschema.xml`, appdata/metainfo templates
- Tightly coupled to GNOME Settings panel behavior and discoverability:
  - Panel names/descriptions/search terms
  - Dialog actions/errors
  - Accessibility labels and chart narration strings
- Obsolete `#~` entries are not active UI strings but influence translator maintenance and future resurrection of strings.

### Risks
- Format-string mismatch risk in `c-format` entries (runtime/UI errors).
- Mnemonic conflicts or broken accelerators from misplaced `_`.
- Search keyword quality risk: bad/duplicate terms reduce Settings search discoverability.
- Markup-sensitive strings (`<b>…</b>`) can break rendering if tags are altered.
- Plural/category correctness risk for numeric messages.
- Drift risk from large obsolete block: maintainers may edit stale entries instead of active ones.

### Study notes
- Treat this file as localization data, not logic; behavior is defined in referenced source/UI files.
- For QA focus:
  1. `msgfmt --check-format` and plural validation.
  2. Mnemonic collision scan per panel.
  3. Search-term delimiter and trailing-semicolon checks.
  4. Spot-check long accessibility/wellbeing explanatory strings in real UI for truncation/readability.
- This chunk shows broad cross-panel surface area, so localization regressions here can affect many Settings sections simultaneously.
