## CHUNK: `sources/desktop/gtk/po/ne.po` (`chunk-09cd800840dc-00002-of-00002`)

### Purpose
This chunk is a Nepali (`ne`) gettext PO localization segment for GTK/GDK desktop UI and runtime error messages, largely covering legacy UI labels, file chooser dialogs, input methods, and image loader/format errors.

### Important symbols / configuration
- Core PO fields: `msgctxt`, `msgid`, `msgstr`, plus plural entries (`msgid_plural`, `msgstr[0/1]`).
- Heavy use of `#~` (obsolete entries): most strings here are retired from active catalogs.
- Frequent `#, fuzzy`: translation marked uncertain/outdated.
- Accelerator markers (`_`) and format placeholders (`%s`, `%d`, `%u`, `%ld`, `%p`) are common and must stay structurally correct.
- Context namespaces include UI domains like `"Stock label"`, `"Action name"`, `"input method menu"`, keyboard labels, and image format diagnostics.

### Dependencies
- Gettext toolchain behavior (`msgfmt`/PO parsing rules, fuzzy/obsolete handling).
- GTK/GDK UI string consumers (dialogs, widgets, accessibility labels, key names).
- GdkPixbuf/image codec modules reflected by errors for PNG/JPEG/GIF/TIFF/XPM/etc.

### Integration role
- Provides Nepali translations for desktop stack messages.
- In this chunk’s state, it functions mostly as historical/archival translation data (because entries are obsolete), useful for migration reference and potential reuse when strings reappear.

### Risks
- High staleness risk: many fuzzy + obsolete strings suggest low active coverage.
- Placeholder mismatch risk in translated runtime errors (`%` tokens must match exactly).
- Mnemonic/access-key drift risk from `_` markers in translated labels.
- Possible encoding/merge artifact at chunk start (`��त्र"`), worth validating file integrity.
- Older terminology may conflict with modern GTK wording (regression in UX consistency).

### Study notes
- Run strict validation (`msgfmt --check --check-format`) on full `ne.po`.
- Quantify active vs obsolete/fuzzy entries before relying on this locale for UI quality.
- If modernizing, reconcile with current upstream POT and prioritize:
  1. Active non-obsolete entries,
  2. Format-string safety,
  3. Accelerator uniqueness in menus/dialogs.
- Treat this chunk as partial view; confirm conclusions against complete file header/metadata (plural rules, charset, revision fields).
