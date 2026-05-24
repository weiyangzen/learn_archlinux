# Research: sources/desktop/gtk/po/de.po

Source group: `group-010644-7f77d0f93915`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/de.po`

**Purpose**
- German localization catalog for GTK/GDK/GSK/GTK tools UI and runtime messages.
- Maps English `msgid` strings to German `msgstr`, including errors, dialogs, accessibility labels, print UI, inspector UI, and CLI tool output.

**Important symbols / configuration**
- PO header metadata defines behavior and provenance:
  - `Project-Id-Version: GTK+ master`
  - `POT-Creation-Date: 2026-04-17`
  - `PO-Revision-Date: 2026-04-17`
  - `Language: de`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 3.8`
- Core PO constructs used heavily:
  - `msgid` / `msgstr` (base translations)
  - `msgid_plural` + indexed `msgstr[0/1]` (plural handling)
  - `msgctxt` (context disambiguation, e.g., `"keyboard label"`, `"accessibility"`, `"printer option"`)
  - Source references `#:` pointing to C/UI files and line numbers.
  - Obsolete entries `#~` retained for history.

**Dependencies**
- Gettext toolchain and PO/MO compilation flow.
- GTK string extraction from C sources and `.ui` files (builder XML).
- Runtime i18n consumers in GTK, GDK, print backends, inspector, and CLI tools.
- Formatting conventions shared with GLib/GTK (`c-format`, `%d`, `%s`, `%p`, escaped markup).

**Integration role**
- Acts as the German language layer across nearly all user-facing GTK subsystems:
  - Platform backends (X11/Wayland/Win32/macOS/Android)
  - Rendering/GL/Vulkan diagnostics
  - File chooser, print dialogs, accessibility roles/actions
  - GTK Inspector and developer tools (`gtk4-builder-tool`, `gtk4-image-tool`, etc.)
- Context-specific translations ensure correct labels in shortcuts, key names, print options, and accessibility APIs.

**Risks**
- Placeholder integrity risk: `%` tokens, positional formats (`%1$s`, `%2$d`), and markup must stay exact.
- Context collision risk: same English token appears in different `msgctxt`; wrong reuse changes semantics.
- Keyboard/accelerator risk: underscore mnemonic placement and key-label abbreviations can conflict or degrade UX.
- Quality drift indicators visible in chunk:
  - `#, fuzzy` entry present.
  - Some untranslated/empty `msgstr` values exist.
  - Translator `CHECK` comments suggest unresolved wording decisions.
- Large catalog size increases chance of inconsistency in terminology across subsystems.

**Study notes**
- Treat this file as a cross-cutting API surface: translation changes can affect runtime behavior and UX conventions.
- Prioritize review of:
  - `c-format` entries
  - pluralized entries
  - accessibility/contextual strings
  - print/tool command strings where precision matters.
- Obsolete `#~` block is historical reference only; active runtime strings are non-obsolete entries.

