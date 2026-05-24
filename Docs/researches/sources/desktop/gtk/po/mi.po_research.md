# Research: sources/desktop/gtk/po/mi.po

Source group: `group-010677-c6f33687e1a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/mi.po`

### Purpose
Māori (`mi`) gettext catalog for GTK+ UI/runtime strings. It localizes messages from many GTK/GDK modules (core widgets, file chooser, printing, input methods, icon cache tools, etc.) into Māori.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: gtk+ 2.3.2`
  - `POT-Creation-Date: 2010-10-01`
  - `PO-Revision-Date: 2004-01-27`
  - `Language: mi`
- Standard gettext entries:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (e.g., `"keyboard label"`, `"Stock label"`, `"paper size"`)
  - plural forms via `msgid_plural` + `msgstr[0/1]`
  - flags like `#, fuzzy` (translation uncertain/stale)
- Special literal-control entries that must stay exact for behavior:
  - `calendar:MY`, `calendar:week_start:1`
  - `default:mm`, `default:LTR`
  - format placeholders (`%s`, `%d`, `%H:%M`, `%Y`, `%d %%`)

### Dependencies
- GNU gettext toolchain and PO/MO compilation.
- GTK runtime’s i18n lookup (`msgid` keys from source references like `gtk/*.c`, `gdk/*.c`, `modules/printbackends/*`).
- Locale data and rendering support for calendar/number/date formatting behavior.

### Integration role
Acts as one locale asset in GTK’s translation set; consumed at runtime to present Māori UI text across dialogs, menus, error messages, print backends, and accessibility/keyboard labels. It is cross-cutting, touching many subsystems in one catalog.

### Risks
- **Staleness risk:** revision is much older than template date; many entries are empty or fuzzy.
- **Quality risk:** some fuzzy mappings appear semantically off (example patterns like key labels mapped to unrelated verbs).
- **Runtime-format risk:** wrong placeholder/count/order or altered control tokens can break output or logic.
- **Plural/grammar risk:** plural entries exist but header appears minimal; missing/incorrect plural metadata can cause wrong branch selection.
- **Coverage risk:** large untranslated surface means mixed-language UI and poor UX.

### Study notes
- Prioritize non-negotiable technical strings first (format specifiers, control tokens, context-sensitive labels).
- Review all `#, fuzzy` and empty `msgstr` entries; treat keyboard/navigation/print strings as high-visibility.
- Validate with `msgfmt --check` and runtime smoke tests in file chooser + print dialogs.
- Compare against adjacent locale files to identify drift patterns and legacy terminology inconsistencies.

