# Research: sources/desktop/gtk/po/uz.po

Source group: `group-010707-61717e27d4a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/uz.po`

### Purpose
Uzbek localization catalog for GTK/GDK/GSK/tooling UI and runtime error strings, in GNU gettext `.po` format. It maps upstream English `msgid` values to Uzbek `msgstr` translations used at runtime in dialogs, accessibility labels, print/file chooser UIs, backend errors, and developer tools.

### Important symbols/configuration
- Header metadata defines catalog identity and behavior:
  - `Project-Id-Version: uz@cyrillic`
  - `POT-Creation-Date: 2025-12-10`
  - `PO-Revision-Date: 2025-12-17`
  - `Language: uz`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses gettext constructs extensively:
  - `msgid` / `msgstr`
  - `msgid_plural` with indexed `msgstr[0..]`
  - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `paper size`, etc.)
  - Flags like `#, c-format` and `#, fuzzy`
  - Obsolete entries prefixed `#~`
- Source references (`#: path:line`) tie each string to GTK/GDK source locations for traceability.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgfmt`, `msgmerge`, Poedit workflows).
- GTK runtime i18n loading (locale domain lookup of compiled `.mo` from this `.po`).
- String-level coupling to C code formatting contracts (`%s`, `%d`, `%u`, `%p`, escaped quotes, Unicode punctuation).

### Integration role
- This file is part of GTK’s localization layer, not logic code.
- It influences user-visible text quality across:
  - Core widgets (file chooser, print dialogs, about/inspector UI)
  - Platform backends (X11/Wayland/Win32/macOS/Android error paths)
  - Accessibility role/action names
  - Developer CLI tools (`gtk4-builder-tool`, `gtk4-image-tool`, etc.)
- Compiled output is consumed by distro/package builds and loaded by locale at runtime.

### Risks
- High number of empty `msgstr ""` and `fuzzy` entries indicates incomplete or low-confidence translations.
- `c-format` entries are sensitive: placeholder count/order/type mismatches can break runtime formatting.
- Plural handling must match Uzbek grammar; incorrect `msgstr[n]` usage causes wrong UI text.
- Inconsistent terminology across domains (UI, accessibility, printing, tools) may degrade UX consistency.
- Obsolete `#~` blocks can create maintenance noise if not periodically pruned.

### Study notes
- Prioritize QA on:
  - `#, c-format` + pluralized messages
  - Accessibility (`msgctxt "accessibility"`) and keyboard label contexts
  - Newly added backend/tooling error strings (many currently untranslated)
- Run validation tooling during updates (`msgfmt --check`, fuzzy review passes).
- Keep terminology glossary for recurring domains (file/print/network/accessibility) to reduce drift.


