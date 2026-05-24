# Research: sources/desktop/gtk/po/ko.po

Source group: `group-010672-a962286a50e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/po/ko.po`

**Purpose**
- Korean (`ko`) gettext catalog for GTK/GDK/GSK/GTK tools UI and error strings.
- Maps English `msgid` to Korean `msgstr` for runtime localization across core widgets, rendering backends, accessibility, printing, inspector, and command-line tools.

**Important symbols / configuration**
- PO header metadata defines locale behavior and ownership:
  - `Language: ko`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;` (Korean single plural form)
  - `POT-Creation-Date` and `PO-Revision-Date` track sync freshness.
- Translation mechanics used heavily:
  - `msgctxt` for disambiguation (e.g., `keyboard label`, `accessibility`, `printer option`).
  - `msgid_plural` + `msgstr[0]` for plural-capable source strings under Korean rules.
  - `#, c-format` indicates printf-style placeholders must be preserved exactly.
- Maintainer notes set terminology policy (e.g., accessibility wording style, specific term choices like “정보 창” for infobar).

**Dependencies**
- Depends on gettext/libintl PO compilation and GTK locale loading.
- Tied to source extraction points (`#:` paths) spanning many GTK modules (`gdk/*`, `gtk/*`, `gsk/*`, `tools/*`).
- Depends on UI definition files and backend-specific code paths (X11, Wayland, Win32, macOS, Android, print backends).

**Integration role**
- Acts as a cross-cutting language pack for nearly all end-user strings:
  - Runtime UI labels, dialogs, menus, accessibility role/action names.
  - Backend and rendering diagnostics (OpenGL/EGL/Vulkan, clipboard/DnD, image loaders).
  - Printing stack and GTK utility tool command help/errors.
- Ensures consistent Korean UX across desktop, accessibility tech, and developer tooling.

**Risks**
- Placeholder integrity risk in `c-format` entries (`%s`, `%d`, `%p`, ordering like `%1$s/%2$s`).
- Context-sensitive terminology drift risk across repeated concepts (`default`, `none`, `open`, `type`).
- Potentially intentional non-translations (keyboard legends, protocol tokens, API names) can be mis-edited by future contributors.
- Obsolete `#~` entries indicate historical strings; accidental resurrection or confusion during merges is possible.
- Large file size increases chance of subtle inconsistency and review fatigue.

**Study notes**
- When reviewing, prioritize:
  - Format specifier parity and plural handling.
  - `msgctxt`-specific consistency (same English word may require different Korean forms).
  - Translator comments and “NOTE” lines; they encode project-specific style decisions.
- High-impact zones for regressions: accessibility terms, print dialog option labels, CLI usage/help text, backend error diagnostics.

