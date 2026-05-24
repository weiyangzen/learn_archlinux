## `sources/desktop/gnome-control-center/po/crh.po` (chunk `00002/00002`)

- **Purpose**
  - This chunk is a gettext PO localization segment for GNOME Control Center’s `crh` locale.
  - It is dominated by **obsolete entries** (`#~`) and many **fuzzy markers** (`#, fuzzy`), indicating historical translations retained for reference, not current active UI strings.

- **Important symbols / format details**
  - `msgid` / `msgstr`: source string and translation.
  - `#~`: obsolete message (ignored in normal compiled catalogs).
  - `#, fuzzy`: translation quality flag (needs review).
  - `msgctxt`: disambiguates identical source strings in different contexts.
  - UI-specific syntax appears frequently: mnemonic underscores (`_File`, `_Password`), printf placeholders (`%s`, `%.0lf%%`), and markup (`<b>...</b>`, `<span ...>`).

- **Dependencies**
  - Standard GNU gettext toolchain semantics apply (`msgfmt`, `msgmerge`, PO parsing rules).
  - String consumers are GNOME Control Center panels/modules (keyboard, display, power, network, sound, etc.), inferred from message content.

- **Integration role**
  - Acts as locale text data for desktop settings UI.
  - In this chunk specifically, most content appears archival/legacy; active runtime impact is limited unless entries are reactivated upstream.

- **Risks**
  - Placeholder or markup mismatch can break UI text rendering if reactivated.
  - Mnemonic collisions (`_`) can degrade keyboard accessibility.
  - Large obsolete/fuzzy backlog increases maintenance noise and translator uncertainty.
  - Mixed historical terminology (including Unity-era strings) suggests drift from current product wording.

- **Study notes**
  - Prioritize non-obsolete entries elsewhere in the file for current behavior.
  - If cleanup is desired, review with gettext utilities (for obsolete/fuzzy filtering) before manual edits.
  - Treat this chunk as translation history/reference, not authoritative current UI copy.
