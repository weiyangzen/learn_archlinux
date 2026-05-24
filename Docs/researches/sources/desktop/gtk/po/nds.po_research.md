# Research: sources/desktop/gtk/po/nds.po

Source group: `group-010686-00ee9ed439ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/nds.po`

- **Purpose**
  - GNU gettext PO catalog for GTK+ 2.0 in Low German (`Language: nds`).
  - Localizes user-facing strings across GDK/GTK subsystems: file chooser, print dialogs, color/font selectors, keyboard labels, input methods, error messages, and CLI option help text.

- **Important symbols/configuration**
  - Header metadata defines locale behavior and provenance:
    - `Plural-Forms: nplurals=2; plural=n != 1;`
    - `Content-Type: text/plain; charset=UTF-8`
    - `POT-Creation-Date: 2010-10-01`, `PO-Revision-Date: 2010-03-08`
  - Uses `msgctxt` for disambiguation (for example `keyboard label`, `Stock label`, `paper size`, `print operation status`).
  - Contains many `%`-formatted strings (`%s`, `%d`, `%H:%M`), plural pairs (`msgid`/`msgid_plural`), and accelerator markers (`_`).
  - Includes translation state markers:
    - Untranslated entries (`msgstr ""`)
    - `#, fuzzy` entries needing review
    - Obsolete historical entries prefixed with `#~`.

- **Dependencies**
  - Standard gettext toolchain and runtime locale loading (`.po` compiled to `.mo`).
  - Bound to GTK/GDK source references (`gdk/...`, `gtk/...`, `modules/printbackends/...`) and therefore to upstream msgid stability.
  - Formatting correctness depends on C-format placeholder parity with source strings.

- **Integration role**
  - Acts as a shared UI language layer for nearly all classic GTK2 desktop interactions.
  - Affects both Linux/X11 and Win32 code paths (seen in `gdk/win32`, `gdk/x11`, print backends, input modules).

- **Risks**
  - Incomplete localization is visible: many untranslated strings remain in English.
  - Mixed language quality appears in places (Low German plus Standard German fragments), which can reduce consistency.
  - `fuzzy` translations and accelerator markers may produce ambiguous UI labels.
  - Placeholder or punctuation mismatches could cause runtime formatting issues if not validated.

- **Study notes**
  - Prioritize auditing `msgstr ""` and `#, fuzzy` entries in high-traffic UX flows (file chooser, print, auth prompts, error dialogs).
  - Verify format safety and plural handling with gettext checks (`msgfmt --check-format` style validation).
  - Treat `#~` entries as historical context only; they are not active translations unless restored.

