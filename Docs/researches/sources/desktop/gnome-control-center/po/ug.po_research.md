# Research: sources/desktop/gnome-control-center/po/ug.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/ug.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ug.po/chunk-4f392b362760-00001-of-00002_research.md` |
| 2 | 262144-453044 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ug.po/chunk-4f392b362760-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4f392b362760-00001-of-00002`

## `sources/desktop/gnome-control-center/po/ug.po` (Chunk `00001/00002`)

### Purpose
Uyghur (`ug`) gettext catalog for `gnome-control-center` UI.  
This chunk contains translated strings for many Settings panels (Apps, Background, Bluetooth, Color, Display, Keyboard, Network, Power, Printers, Privacy, Sharing, Sound, System, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Language: ug`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `POT-Creation-Date: 2026-02-27`
  - `PO-Revision-Date: 2026-03-02`
- Standard gettext entries:
  - `msgid` / `msgstr`
  - plural pairs: `msgid` + `msgid_plural` + `msgstr[0]`
  - context-qualified keys via `msgctxt` (e.g., keyboard keys, Wi-Fi security, calibration quality)
- Format/markup-sensitive entries:
  - `#, c-format` placeholders (`%s`, `%d`, `%u`, `%1$s`, etc.)
  - UI markup in strings (`<a href=...>`, `<b>...</b>`)
  - mnemonic markers via `_` in labels (accelerator keys)
- Source mapping comments (`#:`) tie strings to `.blp`, `.ui`, and `.c` files across the project.

### Dependencies
- GNU gettext toolchain and GNOME i18n plumbing.
- Runtime consumers in GNOME Control Center panels and libadwaita/GTK UI definitions.
- Correct behavior depends on compatibility with source code expectations (format args, contexts, plurals, markup).

### Integration role
- Provides localized UI text at runtime for Uyghur users.
- Drives translated panel names, toggles, warnings, dialogs, status text, and search keywords in desktop entry metadata.
- Affects both rendering and interaction (labels, button mnemonics, validation/error text).

### Risks in this chunk
- Placeholder or specifier mismatch in `c-format` strings can cause runtime formatting issues.
- Broken markup (`<a>`, `<b>`) or escaped entities (`&amp;`) can render incorrectly.
- Mnemonic `_` collisions or missing markers can hurt keyboard accessibility.
- Search keyword entries using semicolon-delimited lists are brittle if separators are changed.
- Terminology consistency risk across many modules due to catalog size/scope.
- Chunk is partial (file continues), so completeness and cross-entry consistency cannot be fully assessed yet.

### Study notes
- This is localization data, not business logic; correctness is mostly linguistic + format-safety.
- High-value review targets: all `c-format` entries, pluralized entries, `msgctxt`-sensitive keys, and strings containing markup/links.
- Chunk ends mid-file (Date & Time month list), so final QA should include chunk 2 before conclusions.

### Chunk 2: `chunk-4f392b362760-00002-of-00002`

## `sources/desktop/gnome-control-center/po/ug.po` (CHUNK `chunk-4f392b362760-00002-of-00002`)

### Purpose
Uyghur (`ug`) localization catalog for GNOME Control Center strings. This chunk covers late-file entries across many panels (System, Users, Accessibility, Wacom, Wellbeing, WWAN, shell metadata) plus many obsolete (`#~`) historical translations.

### Important Symbols / Configuration
- `msgid` / `msgstr`: source string to Uyghur translation mapping.
- `msgctxt`: disambiguates same English text in different UI contexts (for example, password mode, cursor size, network mode).
- `msgid_plural` + `msgstr[0]`: plural handling for counts.
- `#, c-format`: format-string entries requiring placeholder fidelity (`%s`, `%u`, `%d`, etc.).
- Translator comments (`Translators:`) include strict rules, especially search-term semicolon formatting and date/time formatting.
- Obsolete entries are prefixed with `#~` and are not active at runtime.

### Dependencies
- GNU gettext toolchain and `.po` parsing rules.
- GNOME Control Center modules referenced by source paths (`.blp`, `.c`, `.desktop.in`, `.policy.in`, `.gschema.xml`).
- Runtime locale selection for `ug` in GNOME.

### Integration Role
- Supplies localized UI text, error messages, panel metadata, and search keywords.
- Supports accessibility and policy/authentication prompts where clarity is high-impact.
- Desktop search discoverability depends on correctly localized keyword lists (with required semicolon syntax).

### Risks
- Placeholder/markup mismatch risk in `c-format` and markup-bearing strings (`<b>`, `%s`), which can break UI rendering or runtime formatting.
- Mnemonic collisions or broken accelerators from `_` markers in translated labels.
- Search keyword degradation if punctuation/terminators violate translator instructions.
- Inconsistent terminology quality across modules (especially security/network/auth flows) can hurt usability.
- Obsolete blocks can mislead maintainers during manual edits if confused with active strings.

### Study Notes
- This chunk is broad and cross-panel; best reviewed by domain: `datetime/region`, `remote-desktop/ssh`, `users/fingerprint/password`, `universal-access`, `wacom`, `wellbeing`, `wwan`, then `shell`.
- Prioritize QA on:
  1. `c-format` strings,
  2. policy/authentication text,
  3. desktop search-term entries,
  4. pluralized strings and context-specific duplicates.
