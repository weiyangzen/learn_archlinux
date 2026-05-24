# Research: sources/desktop/gtk/po/ang.po

Source group: `group-010626-a48b63d45bc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/ang.po`

### Purpose
Old English (`ang`) gettext catalog for GTK/GDK user-facing strings. It localizes core toolkit UI text (dialogs, file chooser, print UI, input methods, errors, keyboard labels, stock actions) referenced across GTK source modules.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gtk+2.4`
  - `POT-Creation-Date: 2010-10-01`
  - `PO-Revision-Date: 2004-08-08`
  - `Language: ang`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- gettext structures used throughout:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., `"keyboard label"`, `"Stock label"`, `"paper size"`)
  - `msgid_plural` + indexed `msgstr[0]`, `msgstr[1]`
- Quality/state markers:
  - Many entries are empty `msgstr ""` (untranslated).
  - Many `#, fuzzy` entries (needs review).
  - Large `#~` obsolete block at end (historical removed strings).
- UI mnemonic/accelerator markers (`_`) are embedded in many strings and must remain semantically correct per locale.

### Dependencies
- GNU gettext toolchain and PO parsing conventions.
- GTK/GDK message domains and source references (`#:` paths like `gtk/*.c`, `gdk/*.c`, `modules/*`).
- Runtime locale loading for `ang` via GTK/glib i18n infrastructure.

### Integration role
Acts as a locale resource consumed at build/install/runtime to produce translated GTK UI text. It touches many subsystem surfaces: windowing options, file chooser, printing backends (CUPS/LPR/file), icon cache tooling, text serialization errors, and widget stock labels.

### Risks
- Staleness: header revision is much older than template date; likely incomplete against current message set.
- High untranslated/fuzzy volume can yield mixed-language UX and inconsistent terminology.
- Potential semantic errors in fuzzy carryovers (e.g., mistranslated technical labels/placeholders).
- Mnemonic collisions or broken accelerators due to untranslated/incorrect underscore placement.
- Obsolete `#~` content can confuse maintainers if mistaken for active strings.

### Study notes
- Treat this as partially maintained legacy localization rather than complete language pack.
- Prioritize review of:
  - Empty critical UI/error strings.
  - `fuzzy` entries in high-frequency surfaces (file chooser, print dialogs, stock actions).
  - Pluralized entries and context-specific labels.
- For maintenance audits, useful checks are gettext stats/validation (`msgfmt --statistics`, format-string checks) and mnemonic conflict review in GTK dialogs.

