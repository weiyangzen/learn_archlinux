## CHUNK Notes — `sources/desktop/gtk/po/el.po` (bytes 0–262144)

### Purpose
- Greek (`el`) gettext catalog for GTK/GDK/GSK UI text, errors, tool messages, accessibility labels, print dialogs, and inspector/tooling strings.
- Maps English `msgid` → Greek `msgstr`, including contextual variants via `msgctxt`.

### Important symbols/configuration
- PO header metadata is present and significant:
  - `Language: el`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-02-19`, `PO-Revision-Date: 2023-08-14` (catalog appears older than template)
- Uses gettext constructs heavily:
  - `msgid_plural` + `msgstr[0]/msgstr[1]`
  - `#, c-format` entries with `%s/%d/%u/%p/...`
  - `msgctxt` domains such as `keyboard label`, `accessibility`, `printer option`, `OpenType layout`.
- Contains `#, fuzzy` markers and some empty `msgstr ""` untranslated entries.
- Includes obsolete strings (`#~ ...`) near the end of this chunk.

### Dependencies
- GNU gettext pipeline (`xgettext/msgmerge/msgfmt`) and GTK i18n loading.
- Source references point across GTK subsystems (`gdk/*`, `gtk/*`, `gsk/*`, `tools/*`), indicating wide coupling to runtime UI and diagnostics.

### Integration role
- This file is the Greek localization source used to produce compiled MO catalogs consumed by GTK apps.
- Directly affects end-user UI text quality across desktop backends (X11/Wayland/Win32/macOS), printing, accessibility, inspector, and CLI tools.

### Risks observed in this chunk
- Translation freshness risk: POT date newer than PO revision date.
- Runtime-format risk: any mismatch in `c-format` placeholders can cause incorrect output or runtime warnings.
- Incomplete localization risk: fuzzy/empty entries will degrade UX consistency (fallback to English).
- Terminology consistency risk across technical domains (OpenGL/Vulkan, accessibility, typography/OpenType, printing).
- Chunk is partial and ends mid-obsolete section, so full-file completion status cannot be concluded from this view alone.

### Study notes
- Prioritize audit of:
  - `#, fuzzy` and empty `msgstr` entries.
  - All `c-format` strings for placeholder parity/order.
  - Pluralized entries for Greek grammar correctness under `n != 1`.
- For this catalog, key high-impact areas are error paths (clipboard, graphics backends, file chooser, printing) and accessibility role/action labels.
