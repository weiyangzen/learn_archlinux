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
