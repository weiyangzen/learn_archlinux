# Research: sources/desktop/gtk/po/rw.po

Source group: `group-010696-1fb24e78ac0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/rw.po`

- **Purpose:** Kinyarwanda (`rw`) gettext catalog for GTK/GDK user-facing strings, including dialogs, errors, CLI option help, keyboard labels, print/file chooser UI, and backend status messages.
- **Important symbols/config:**
  - PO header metadata: `Project-Id-Version: gtk+`, `Language: rw`, `Content-Type: UTF-8`.
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Extensive use of `msgctxt` (for disambiguation like `keyboard label`, `Stock label`, `paper size`, `print operation status`).
  - Contains `#, fuzzy` flags and many empty `msgstr ""` entries (unfinished or uncertain translations).
  - Includes pluralized entries (`msgid_plural` + `msgstr[0/1]`) and printf-style format strings (`%s`, `%d`, `%u`, `%H:%M`), which must stay placeholder-compatible.
- **Dependencies:** GNU gettext toolchain (`msgfmt`, `msgmerge`) plus GTK runtime i18n loading (`LC_MESSAGES`). Source references point to many GTK/GDK modules (`gtkfilechooser`, `gtkprint*`, `gtkstock`, `gtkaboutdialog`, input/print backends).
- **Integration role:** Supplies locale text used across core GTK widgets and platform-specific backends (X11/Win32/CUPS/file/LPR/test). If installed/compiled, this file controls Kinyarwanda UI text in GTK-based applications.
- **Risks:**
  - Header dates suggest staleness (`POT-Creation-Date` 2010 vs `PO-Revision-Date` 2004), likely drift from current source strings.
  - Many fuzzy/blank translations can cause mixed-language UI fallback to English.
  - Potential functional breakage if placeholders, mnemonics (`_`), or context-sensitive terms are mistranslated.
  - Keyboard/stock-label translations can introduce shortcut conflicts or semantic ambiguity.
- **Study notes:**
  - Prioritize auditing `fuzzy` and empty entries in high-visibility flows: file chooser, print dialogs, auth prompts, error messages.
  - Validate with `msgfmt --check --check-format` to catch placeholder/plural issues.
  - Review context-heavy areas (`msgctxt`) separately to avoid incorrect one-to-many term reuse.
  - Verify accelerator consistency (`_Open`, `_Save`, etc.) for collision reduction in Kinyarwanda UI.

