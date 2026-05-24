## CHUNK: `sources/desktop/gtk/po/el.po` (bytes 262144–343751)

### Purpose
This chunk is part of the Greek gettext catalog for GTK, and is dominated by **obsolete entries** (`#~`) plus a few `fuzzy` markers. It preserves historical translations for UI strings, diagnostics, and format/plugin messages.

### Important symbols and localization mechanics
- `#~ msgid` / `#~ msgstr`: obsolete source/translation pairs (kept for history, not active).
- `msgctxt`: disambiguation contexts (`"Stock label"`, `"Action name"`, `"input method menu"`, `"paper size"`, etc.).
- `#, fuzzy`: translation flagged as uncertain/outdated.
- Placeholder-sensitive strings: `%s`, `%d`, `%ld`, `%u`, `%p`, plural forms (`msgid_plural` + indexed `msgstr[n]`).
- Mnemonic markers with underscores (`_Open`, `C_redits`) used for keyboard accelerators.

### Dependencies
- GNU gettext toolchain and PO parsing rules.
- GTK/GDK/GdkPixbuf string extraction and runtime i18n lookup.
- Correct printf-style formatting behavior in callers (format placeholders must match exactly).

### Integration role
- Acts as localization data backing GTK-related UX and error text in Greek.
- In this chunk specifically, many strings are legacy GTK stock actions, inspector/debug labels, file chooser text, printing options, and extensive image-loader error messages (BMP/GIF/PNG/TIFF/etc.).
- Because entries are mostly `#~`, this section likely serves as translation memory/reference more than active runtime catalog content.

### Risks
- **Placeholder drift risk** if obsolete strings are revived without revalidation.
- **Mnemonic collisions** in translated `_` accelerator keys.
- **Terminology inconsistency** across old UI paradigms (GTK stock items, legacy wording).
- **Fuzzy carryover** can reintroduce low-confidence translations.
- Technical strings (codec/format errors) are easy to mistranslate and can reduce troubleshooting clarity.

### Study notes
- Treat this chunk as historical context; check non-`#~` portions of `el.po` for active behavior.
- If reactivating entries, verify:
  1. placeholder parity,
  2. accelerator uniqueness per dialog/menu,
  3. current GTK terminology alignment,
  4. plural rule correctness for Greek.
