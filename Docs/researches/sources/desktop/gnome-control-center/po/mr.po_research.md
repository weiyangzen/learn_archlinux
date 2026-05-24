# Research: sources/desktop/gnome-control-center/po/mr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/mr.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/mr.po/chunk-31c55dd244b6-00001-of-00002_research.md` |
| 2 | 262144-354360 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/mr.po/chunk-31c55dd244b6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-31c55dd244b6-00001-of-00002`

## CHUNK Notes — `sources/desktop/gnome-control-center/po/mr.po` (chunk `31c55dd244b6-00001-of-00002`)

- **Purpose**: Marathi (`mr`) localization catalog for GNOME Control Center UI strings, covering many panels (Background, Color, Network, Power, Users, etc.) plus desktop metadata keywords.
- **Important symbols/config**:
  - PO header defines translation metadata and workflow fields: `Project-Id-Version`, `POT-Creation-Date (2014-09-21)`, `PO-Revision-Date`, `Last-Translator`, `Language: mr`.
  - `Plural-Forms: nplurals=2; plural=(n!=1);` controls plural selection.
  - Uses `msgctxt` to disambiguate same English text in different contexts (e.g., background style, signal strength, proxy method).
  - Uses `#, c-format` entries with placeholders (`%s`, `%d`, `%i`) and translated markup-bearing strings (`<a href=...>`).
  - Includes obsolete historical strings prefixed by `#~`.
- **Dependencies**:
  - GNU gettext toolchain (`msgid`/`msgstr`, plural blocks, context handling).
  - GNOME Control Center source references (`#:`) to C files and generated `.ui.h`/`.desktop.in.in.h` strings.
  - Runtime locale selection and panel loading in GNOME shell/control-center.
- **Integration role**:
  - Provides end-user Marathi text across nearly all Settings panels.
  - Supports search discoverability via translated keyword lists in `.desktop` entries.
  - Contributes to accessibility/security UX clarity (auth errors, password hints, network warnings).
- **Risks observed in this chunk**:
  - **Staleness risk**: header dates are from 2014; likely drift against modern strings/features.
  - **Quality/consistency risk**: visible mistranslation/odd mapping in some entries (e.g., `Day` mapped to unrelated text, duplicate/awkward phrasing in multiple places).
  - **Format safety risk**: many placeholder/markup strings; any placeholder mismatch can break runtime formatting.
  - **Mnemonic risk**: underscore accelerators (`_`) may conflict or be missing in translated labels.
  - **Chunk-boundary risk**: this chunk ends mid-content; final integrity cannot be judged yet.
- **Study notes / next checks**:
  - Validate full file after chunk 2: encoding completeness, unmatched quotes, and final entry closure.
  - Run gettext validation (`msgfmt --check --check-format`) on the complete file.
  - Audit high-impact strings first: auth dialogs, destructive confirmations, networking/security prompts, and date/time labels.
  - Compare `#~` obsolete entries with current upstream to decide cleanup vs retention strategy.

### Chunk 2: `chunk-31c55dd244b6-00002-of-00002`

## `sources/desktop/gnome-control-center/po/mr.po` (chunk `31c55dd244b6-00002-of-00002`)

**Purpose**
- Marathi (`mr`) gettext catalog content for GNOME Control Center UI strings.
- This chunk is dominated by **obsolete entries** (`#~`), i.e., historical translations kept in the PO file but not active for current message extraction.

**Important symbols/configuration**
- `msgid` / `msgstr`: source English string to Marathi translation mapping.
- `msgctxt`: disambiguation context (for example rotation/contrast/password strength variants).
- `msgid_plural` + `msgstr[0]` / `msgstr[1]`: plural handling.
- Format placeholders and tokens appear throughout (`%s`, `%d`, `%u`, `%a %R`, `%l:%M %p`) and must stay structurally correct.
- Mnemonic/accelerator markers (`_`) are embedded in many UI labels and need uniqueness/valid placement per dialog.
- Initial `��...` indicates possible encoding/chunk-boundary artifact in this excerpt view.

**Dependencies**
- GNU gettext PO semantics/tooling (parser, merge/update, compile pipeline for locale resources).
- Upstream GNOME string extraction workflow (the file is data consumed by localization build steps, not executable logic).

**Integration role**
- Supplies localized UI text across many control-center domains (display, network, power, users, accessibility, themes, keyboard/mouse, proxy, etc.).
- Because entries here are mostly `#~`, they mainly serve as translator history/reference; active runtime localization depends on non-obsolete entries elsewhere in the same PO.

**Risks**
- Placeholder drift risk: incorrect `%` specifiers or order can break runtime formatting.
- Accelerator conflicts: duplicated `_` mnemonics may degrade keyboard navigation.
- Obsolete-heavy sections can hide stale/incorrect terminology and increase maintenance noise.
- Potential encoding issues (as seen at chunk start) can corrupt display if present in actual file bytes.

**Study notes**
- When reviewing this file, separate active entries from `#~` first; prioritize active untranslated/fuzzy keys.
- Validate format strings and plural forms with gettext QA (`msgfmt --check*` style checks).
- If modernizing translations, cross-check terminology consistency across repeated domains (e.g., “System Settings”, “Display”, “Accessibility”, “Proxy”).
