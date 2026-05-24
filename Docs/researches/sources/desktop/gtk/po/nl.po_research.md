# Research: sources/desktop/gtk/po/nl.po

Source group: `group-010687-40c4d6b8911b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/nl.po`

### Purpose
Dutch (`nl`) gettext catalog for GTK/GDK/GSK core, bundled tools, inspector UI, and print/media backends. It localizes runtime errors, dialogs, menus, accessibility labels, keyboard key names, and CLI help text.

### Important symbols / configuration
- Header metadata defines catalog identity and lifecycle:
  - `Project-Id-Version: gtk+`
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date` / `PO-Revision-Date` (both 2023-09-19 here)
- Uses `msgctxt` heavily (`keyboard label`, `accessibility`, `printer option`, etc.) to disambiguate identical English strings by UI context.
- Contains pluralized entries (`msgid_plural` + `msgstr[0/1]`) and many `c-format` strings with positional placeholders (`%s`, `%d`, `%1$s`, `%2$d`).
- Includes translator policy comments and locale-control tokens that must stay structurally valid (e.g., `calendar:week_start:1`, `default:mm`, `%Y`, `%d`).

### Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`-generated POT workflow).
- GTK source string extraction from many modules (`gdk/*`, `gtk/*`, `modules/*`, `tools/*`).
- Runtime locale loading by GTK/GLib for Dutch users.

### Integration role
This file is the Dutch language layer for GTK itself, so its strings surface across:
- GTK app common dialogs (file chooser, print, about, shortcuts, mount/auth).
- Accessibility speech/role naming.
- Developer tooling (`gtk-builder-tool`, `gtk-rendernode-tool`, `updateiconcache`).
- Backend/platform-specific diagnostics (Wayland/X11/Win32/macOS, GL/EGL/Vulkan).

### Risks / quality concerns observed in this file
- Some entries are untranslated (`msgstr ""`) in visible tool paths (e.g., messages around preview/simplify/validate).
- At least one `#, fuzzy` block is present for `gtk-rendernode-tool` usage text, indicating potentially stale or partially migrated translation.
- Potential semantic inconsistencies/typos appear in chunked content (examples: suspicious plural meaning inversion, repeated/wrong envelope labels, “Super A” mapped to “Super B”, minor punctuation artifacts).
- Large volume of `c-format` strings increases placeholder-order/type mismatch risk.
- Mixed terminology choices across historical contributors may reduce consistency (expected in long-lived PO files).

### Study notes
- Validate with strict checks: `msgfmt --check --check-format`.
- Prioritize review of:
  1. empty `msgstr` entries,
  2. `fuzzy` entries,
  3. plural pairs with possible semantic drift,
  4. high-impact UI/common dialog strings and tool usage text.
- Keep locale control tokens and format specifiers unchanged except where grammar requires positional reordering.

