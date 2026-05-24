# Research: sources/desktop/gtk/po/id.po

Source group: `group-010664-55a801a1ad1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/id.po`

**Purpose**
- Indonesian (`Language: id`) GNU gettext PO catalog for GTK (`Project-Id-Version: gtk gtk-4-20`), translating runtime/UI/error/tooling strings across GDK, GSK, GTK, print backends, inspector, and CLI tools.
- Acts as localization data, not executable logic.

**Important Symbols / Configuration**
- PO header metadata controls catalog behavior:
  - `POT-Creation-Date: 2025-12-29`, `PO-Revision-Date: 2026-01-03`.
  - `Plural-Forms: nplurals=1; plural=0;` (Indonesian uses one plural form).
  - `Content-Type: text/plain; charset=UTF-8`.
- Uses standard gettext constructs:
  - `msgid` / `msgstr`.
  - `msgctxt` for disambiguation (e.g., `"keyboard label"`, `"accessibility"`, `"printer option"`).
  - `msgid_plural` with `msgstr[0]`.
  - `#, c-format` entries requiring strict placeholder preservation (`%s`, `%d`, `%u`, `%p`, etc.).
- Keyboard/UI specifics rely on syntax correctness:
  - Mnemonics via `_` prefixes (e.g., `_Open`, `Ba_tal`).
  - Escaped quotes and ellipsis consistency (`…` vs `...`).

**Dependencies**
- Runtime dependency on gettext/libintl loading Indonesian locale catalog.
- Tightly coupled to upstream source references (`#:` paths in `gdk/*`, `gtk/*`, `tools/*`); msgids must match source exactly for lookup.
- Depends on translation tooling conventions (Poedit metadata present).

**Integration Role**
- Provides localized text for:
  - Core app UX (dialogs, file chooser, printing, accessibility labels, inspector panels).
  - Backend/renderer/runtime diagnostics (OpenGL/EGL/Vulkan, clipboard/DnD, image loaders).
  - Developer tooling command output (`gtk4-builder-tool`, `gtk4-image-tool`, `gtk4-path-tool`, `gtk4-rendernode-tool`, etc.).
- Affects both end-user GUI strings and terminal diagnostics.

**Risks / Quality Flags**
- High regression risk if format specifiers or positional parameters drift from source.
- Mnemonic collisions or misplaced `_` can break shortcut UX.
- Some translations appear potentially inconsistent/erroneous and worth QA review, e.g.:
  - `"Con_nect"` translated as `"CON-PATH"`.
  - Time format anomalies (`"%d:%02d:%02d"` translated with leading `-`; `"%d: %02d"` has extra space).
  - Typo-like strings (`"meumuat"`, `"Pereenderan"`).
- Technical tokens that often must remain stable (protocols/identifiers) need careful preservation (`ftp://`, `sftp://`, `%s`, `GTK_IM_MODULE`, etc.).

**Study Notes**
- For any update workflow, prioritize automated checks:
  - `msgfmt --check` (format/placeholder validation).
  - Mnemonic and accelerator collision review in GTK UI.
  - Spot-check context-sensitive entries (`msgctxt`) and plural forms.
- Useful review slices:
  - `c-format` entries for placeholder safety.
  - `msgctxt "keyboard label"` and accessibility sections for UX correctness.
  - Tool help/usage text for command-line clarity and token integrity.

