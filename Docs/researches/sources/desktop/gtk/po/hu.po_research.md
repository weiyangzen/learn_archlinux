# Research: sources/desktop/gtk/po/hu.po

Source group: `group-010661-8c963482eeda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/po/hu.po`

**Purpose**
- Hungarian (`hu`) gettext catalog for GTK/GDK/GSK and GTK tooling UI/diagnostic strings.
- Provides localized runtime messages across core widgets, accessibility roles, file dialogs, printing stack, inspector, and command-line tools.

**Important symbols / configuration**
- Standard PO header metadata is present and current-looking for this snapshot:
  - `Language: hu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-03-09`
  - `PO-Revision-Date: 2026-03-11`
- Heavy use of:
  - `msgctxt` for disambiguation (e.g., `keyboard label`, `accessibility`, `printer option`, `OpenType layout`).
  - `c-format` and plural pairs (`msgid_plural` + `msgstr[0/1]`), requiring strict placeholder parity.
- Locale behavior strings embedded as translatable control values:
  - `calendar:week_start:1`
  - `calendar:YM`
  - digit/time/date format patterns (`%d`, `%H:%M`, etc.).

**Dependencies**
- Gettext toolchain (`xgettext/msgmerge/msgfmt`) and GTK i18n loading.
- Directly tied to message IDs extracted from many source modules (`gdk/*`, `gtk/*`, `gsk/*`, `tools/*`); line refs indicate origin points.
- Relies on translator comments/instructions for semantic correctness (keyboard key naming, formatting conventions, protocol literals).

**Integration role**
- Central localization asset consumed at runtime to render Hungarian text in:
  - GUI controls/dialogs (file chooser, print, inspector, media controls, accessibility UI),
  - platform/backend errors (X11/Wayland/Win32/macOS/OpenGL/Vulkan/EGL),
  - developer tools/help/error output (`gtk-builder-tool`, `gtk-image-tool`, `gtk-path-tool`, `gtk-rendernode-tool`, `updateiconcache`).

**Risks**
- Placeholder or plural-index mismatch can cause runtime formatting errors or broken strings.
- Context collisions if identical `msgid` values are translated inconsistently without respecting `msgctxt`.
- Very large surface area increases maintenance risk during upstream string churn (new/changed/deprecated IDs).
- Some strings are protocol/format sensitive (`ftp://`, `dav://`, `%s`, `%d`, `calendar:*` tokens); accidental translation of control tokens can break behavior.

**Study notes**
- Validate with `msgfmt --check --check-format` to catch format/plural issues.
- Review high-risk domains first: printing options/status, file chooser errors, backend diagnostics, and tool CLI usage blocks.
- Preserve literal tokens and examples exactly where translator notes require it.
- For future diffs, track:
  - header date/version drift,
  - newly introduced `msgctxt` buckets,
  - changes in calendar/time/number format directives.

