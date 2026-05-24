# Research: sources/desktop/gnome-control-center/po/he.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/he.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/he.po/chunk-804db9be4a13-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/he.po/chunk-804db9be4a13-00002-of-00003_research.md` |
| 3 | 524288-538985 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/he.po/chunk-804db9be4a13-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-804db9be4a13-00001-of-00003`

## `sources/desktop/gnome-control-center/po/he.po` (chunk `00001-of-00003`)

- **Purpose:** Hebrew localization catalog for GNOME Control Center UI strings (`msgid` → `msgstr`) across many panels (Apps, Network, Privacy, Power, Printers, etc.).
- **File type/scope:** GNU gettext `.po` file with source references (`#:`) to `.blp`, `.ui`, `.c`, `.desktop.in`, `.policy.in` files; this chunk is a **partial view** of a much larger file.

- **Important symbols/configuration:**
- Header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: he`, `X-Generator: Poedit 3.8`.
- Plural rules are explicitly configured: `Plural-Forms: nplurals=4; ...` (critical for Hebrew grammar).
- Context-aware keys appear via `msgctxt` (e.g., security/profile/rotation contexts), preventing ambiguous translations.
- Pluralized entries use `msgid_plural` + `msgstr[0..3]`.
- Format-sensitive entries use `#, c-format` with placeholders like `%s`, `%d`, `%u`, `%1$s`, requiring exact placeholder preservation.
- Mnemonic markers (`_`) are embedded in many UI labels and must remain consistent with GTK/GNOME shortcut behavior.

- **Dependencies:**
- Gettext pipeline (`xgettext/msgfmt`) and GNOME i18n loading at runtime.
- Source-string stability in referenced GNOME Control Center modules; msgids are tightly coupled to upstream source.
- Runtime UI frameworks consuming these strings (GTK/Libadwaita definitions in `.blp`/`.ui`).

- **Integration role:**
- Provides user-visible Hebrew text for virtually all core settings surfaces.
- Impacts accessibility and usability directly (labels, toggles, errors, confirmation dialogs, security/policy messaging).
- Also localizes `.desktop` keyword strings, affecting Settings search discoverability.

- **Risks observed in this chunk:**
- **Placeholder/date format risk:** `"%b %e, %Y"` appears translated as `"%e ב%b, 2013"` (hardcoded year), likely incorrect and potentially user-visible.
- **Semantic inconsistency risk:** some entries appear mistranslated (example: display rotation `Left` rendered as `ימין`).
- **Numeric mismatch risk:** example `1Mb/sec` appears translated as `10 מ״ב/שנייה`.
- **Terminology/typo quality risk:** multiple likely typos or awkward forms (e.g., “קביצם”, “קריעת”, “גיש לקבצים”), which can reduce UX clarity.
- **Chunk truncation risk:** ends mid-entry (`ms`), so validation of catalog completeness cannot be done from this chunk alone.

- **Study notes (next pass focus):**
- Validate all `c-format` placeholders and positional args.
- Run consistency checks for directional/system-critical terms (Left/Right, On/Off, security states).
- Audit mnemonic collisions (`_`) in high-density dialogs.
- Re-review pluralized Hebrew forms for counts 1/2/10+ edge cases.
- Continue with chunks `00002` and `00003` before drawing completeness conclusions.

### Chunk 2: `chunk-804db9be4a13-00002-of-00003`

## `sources/desktop/gnome-control-center/po/he.po` (chunk `00002/00003`)

### Purpose
- Hebrew localization catalog for GNOME Control Center, mapping English `msgid` UI strings to Hebrew `msgstr`.
- This chunk covers many panels: `users`, `universal-access`, `wacom`, `wellbeing`, `wwan`, `shell`, and `subprojects/gvc`.

### Important symbols and localization mechanics
- `#:` source references tie each string to UI/code files (`.blp`, `.c`, `.desktop.in`, `.policy.in`, `.gschema.xml`).
- `msgctxt` disambiguates same English text in different contexts (for example fingerprint state, shortcut dialog labels).
- `#, c-format` marks strings with runtime placeholders (`%s`, `%u`, `%d`) that must be preserved exactly.
- Plurals use `msgid_plural` with multiple `msgstr[n]` entries; Hebrew plural handling is active in this chunk.
- Mnemonics are encoded via `_` in translatable labels and must remain unique per dialog.
- Obsolete history entries use `#~` and include a large backlog of removed/legacy strings.

### Dependencies and integration role
- Consumed by gettext at build/runtime; depends on stable msgids emitted by GNOME Control Center modules.
- Integrates directly with UI behavior and accessibility copy (errors, hints, onboarding, warnings, device states).
- Search-term strings in `.desktop.in` entries are localization-critical for GNOME Settings panel discoverability.

### Risks observed in this chunk
- Placeholder/markup safety risk: many strings include `%` placeholders and HTML-like tags (`<b>…</b>`).
- Mnemonic collision risk: heavy use of `_` accelerators across dense dialogs.
- Terminology drift risk across panels (domain/realm/login/security terms, WWAN/network labels).
- Mixed translation completeness: some `gschema` entries remain English in `msgstr` in this chunk.
- BiDi/punctuation consistency risk due to Hebrew plus Latin tokens (`SIM`, `5G`, `PIN`, `%s`) and directional marks.
- Large `#~` obsolete section can hide regressions and increase maintenance noise.

### Study notes
- Verify header/plural rule section in chunk `00001` before editing pluralized entries.
- Run `msgfmt --check` and placeholder-format checks after changes.
- Audit accelerator uniqueness per dialog (`users`, `wwan`, `universal-access`) rather than per-file globally.
- If reducing maintenance debt, consider pruning stale `#~` entries only with project policy confirmation.

### Chunk 3: `chunk-804db9be4a13-00003-of-00003`

## CHUNK Notes: `sources/desktop/gnome-control-center/po/he.po` (chunk `00003/00003`)

### Purpose
This chunk is the tail of the Hebrew (`he`) gettext catalog for GNOME Control Center UI strings.  
It mostly contains **obsolete translations** (`#~ msgid` / `#~ msgstr`) preserved for translator history.

### Important Symbols / Configuration
- `#~`: marks removed/obsolete entries (not active runtime translations in normal gettext build flow).
- `msgid` / `msgstr`: source string and Hebrew translation.
- `_` in strings (e.g., `_Alt`, `_Reset to Defaults`): mnemonic/accelerator markers.
- Format placeholders: `%s`, `%u` must stay structurally correct.
- Inline markup appears in some strings (e.g., `<b>...</b>`), which must remain valid.
- Time format patterns (`%l:%M %p`) and punctuation reflect locale-specific formatting.

### Dependencies
- GNU gettext toolchain (`msgfmt`, PO processing).
- GNOME Control Center modules that emitted these strings historically (themes, display, accessibility, window prefs, startup/programs UI, etc.).
- GTK/GNOME runtime expecting valid translated accelerators, placeholders, and markup.

### Integration Role
- This file provides localization content for Hebrew UI.
- In this specific chunk, entries are largely archival, documenting past UI messages from older GNOME components/settings pages.

### Risks
- If obsolete entries are reactivated manually without review, translations may be outdated or inconsistent with current UI.
- Placeholder or markup mismatch (`%s`, `%u`, tags) can cause runtime formatting/UI issues.
- Mnemonic conflicts in Hebrew can reduce keyboard accessibility.
- Mixed translated/untranslated historical strings suggest potential quality drift.

### Study Notes
- Prioritize active (non-`#~`) entries elsewhere in the file for current behavior analysis.
- Use this chunk as historical context for removed GNOME settings features (theme installer, legacy accessibility/window/display dialogs).
- For localization QA, focus on:
  - placeholder integrity,
  - mnemonic uniqueness,
  - RTL readability,
  - consistency with modern GNOME terminology.
