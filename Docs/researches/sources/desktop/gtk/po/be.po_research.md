# Research: sources/desktop/gtk/po/be.po

Source group: `group-010631-c53970ff4236`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/be.po`

### Purpose
Belarusian (`be`) gettext catalog for GTK/GDK/GSK strings: runtime errors, UI labels, accessibility text, print/file dialogs, inspector/tooling messages, and command-line help for GTK tools.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: gtk main 414beta`
  - `POT-Creation-Date: 2025-03-17`
  - `PO-Revision-Date: 2025-04-10`
  - `Language: be`
  - `Plural-Forms: nplurals=3; ...` (Belarusian 3-form plural rule)
- Uses `msgctxt` heavily (`keyboard label`, `accessibility`, `paper size`, `printing option`, etc.) to disambiguate identical English strings.
- Contains pluralized entries via `msgid_plural` + `msgstr[0..2]`.
- Includes many obsolete entries (`#~`) preserving historical translations from older GTK string sets.

### Dependencies
- Consumed by gettext/libintl at runtime after compilation to `.mo`.
- Source references (`#: gtk/...`, `gdk/...`, `tools/...`) map strings back to GTK components.
- Depends on locale selection (`be`) and gettext domain loading in GTK apps/tools.

### Integration role
- Central localization asset for Belarusian UX across GTK stack:
  - Core widget UI (`gtkfilechooser`, `gtkaboutdialog`, menus, shortcuts)
  - Accessibility roles/actions (AT-SPI-facing text)
  - Rendering/graphics backend diagnostics (EGL/GL/Vulkan, clipboard/DnD)
  - Printing backend strings (CUPS/CPDB/file backends)
  - Developer tools (`gtk4-builder-tool`, `gtk4-image-tool`, `gtk4-path-tool`, `gtk4-rendernode-tool`)

### Risks / quality concerns
- Mixed untranslated key labels (e.g., many keys remain `Tab`, `Return`, `Home`) may be intentional but should be style-checked for locale consistency.
- Some apparent translation typos/format drift:
  - `GetClipboardDats()` in msgstr (likely typo for `GetClipboardData()`).
  - `GlobalLoc()` in msgstr (likely typo for `GlobalLock()`).
- Some terminology looks awkward/inconsistent (e.g., “Запускальны” for Executive paper size, varying render/printing vocabulary).
- For `%`/format strings and placeholders (`%s`, `%d`, `%p`), any mismatch would be high-risk at runtime; needs `msgfmt --check` validation.

### Study notes
- Prioritize context-sensitive review buckets:
  1. Error/diagnostic strings with format specifiers.
  2. Accessibility/context labels (must be precise and stable).
  3. Print/media/tool CLI text where technical terms matter.
- Run automated PO QA (`msgfmt -c`, `pofilter`) and then targeted human review on high-frequency UI flows (file chooser, print dialog, inspector).

