# Research: sources/desktop/gtk/po/ms.po

Source group: `group-010683-f3072f53203f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/ms.po`

- **Purpose**: Malay (`ms`) GNU gettext catalog for GTK/GDK UI and runtime messages, including dialogs, accessibility labels, printing, file chooser, inspector, media, and backend/platform-specific error strings.
- **Important symbols/configuration**: PO header metadata (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ms`, `Plural-Forms: nplurals=2; plural=n != 1;`). Uses `msgid`/`msgstr`, plural entries (`msgid_plural` + `msgstr[0|1]`), and many `msgctxt` domains (`keyboard label`, `Action name`, `Stock label`, `OpenType layout`, etc.).
- **Dependencies**: Gettext toolchain and GTK i18n loading path; source-reference comments map strings to C/UI files (`gdk/*`, `gtk/*`, `modules/*`, `gtk/ui/*.ui`) but are not code dependencies themselves.
- **Integration role**: Runtime localization asset consumed by GTK when Malay locale is active; affects visible UI text, accelerator labels, error wording, and command/tool help output across multiple GTK subsystems and backends (X11/Wayland/Win32/CUPS/etc.).
- **Risks**:  
  - Placeholder/format mismatch risk (`%s`, `%d`, `%p`, `%lu`, etc.) can break formatting at runtime if altered incorrectly.  
  - Context-sensitive collisions risk: same English source text may require different translations via `msgctxt`.  
  - Keyboard mnemonic/accelerator risks (`_` markers) can create conflicts or missing shortcuts.  
  - Translation quality drift/typos are visible (example inconsistencies like “Vilkan”, “Veris”, mixed untranslated key labels), and can reduce UX clarity.  
  - Large `#~` obsolete/fuzzy tail indicates migration debt and potential confusion during maintenance.
- **Study notes**: Treat this as data, not logic. For changes, validate with `msgfmt --check`, review plural rules and `%` specifiers first, preserve `msgctxt`, and regression-test high-impact flows (file chooser, print dialog, inspector, clipboard/DnD errors) under `LANG=ms`.

