# Research: sources/desktop/gtk/po/hy.po

Source group: `group-010662-e6922df27947`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/hy.po`

### Purpose
Armenian (`hy`) gettext catalog for GTK/GDK user-facing strings: CLI help, dialogs, file chooser, printing, input methods, accessibility labels, and runtime errors. It localizes one large cross-module surface (core GTK + platform backends + test utilities).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gtk+.HEAD.hy`
  - `POT-Creation-Date: 2010-10-01`
  - `PO-Revision-Date: 2010-08-23`
  - `Language: hy`
  - `Plural-Forms: nplurals=2; plural=n > 1;`
- Translation mechanics present:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., `"keyboard label"`, `"Stock label"`, `"print operation status"`)
  - plural entries via `msgid_plural` + `msgstr[0/1]`
  - flags: `#, c-format`, `#, fuzzy`
- Many entries are intentionally untranslated/empty (`msgstr ""`) for key labels/paper names, so runtime may fall back to source text.
- Mnemonics are embedded with `_` in many UI strings and must stay unique/usable per dialog.

### Dependencies
- GNU gettext PO/MO toolchain (`msgfmt`, merge/update workflows).
- GTK runtime i18n loading by locale (`hy`), with source references mapping to GDK/GTK/CUPS/filechooser/print backend code paths.
- Formatting safety depends on C printf placeholders and GTK markup expectations in source strings.

### Integration role
Acts as a single localization layer consumed across:
- core UI widgets (`gtkaboutdialog`, `gtkfilechooser*`, `gtkprintunixdialog`, `gtkstock`, etc.),
- platform-specific paths (`gdk/win32`, `gdk/x11`, CUPS/LPR/PAPI backends),
- utility tooling (`updateiconcache`),
- test-facing messages (`tests/testfilechooser.c`).

### Risks
- **Staleness**: timestamps indicate an old snapshot; likely drift from newer POT templates.
- **Quality uncertainty**: many `fuzzy` entries and empty translations can cause mixed-language UX.
- **Format correctness risk**: `%s/%d`, plural branches, and escaped/newline strings must remain structurally exact.
- **Mnemonic collisions**: `_` accelerators may conflict or be inconsistent after edits.
- **Context sensitivity**: identical English msgids in different `msgctxt` domains must not be merged incorrectly.

### Study notes
- Prioritize auditing:
  - all `#, fuzzy` entries,
  - all empty `msgstr`,
  - all `c-format` and pluralized entries.
- Validate with `msgfmt --check` and runtime smoke tests for file chooser, print dialogs, and keyboard/accelerator labels.
- Track context-heavy domains (`Stock label`, `keyboard label`, print statuses) separately to avoid semantic cross-contamination.

