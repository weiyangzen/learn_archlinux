## `sources/desktop/gtk/po/pt.po` (chunk 1/2)

### Purpose
Portuguese (`pt`) gettext catalog for GTK/GDK/GSK and bundled GTK tools. It localizes runtime errors, widget labels, accessibility role/action names, print dialogs, inspector UI, and CLI help/output.

### Important symbols and configuration
- PO header metadata:
  - `Project-Id-Version: gtk`
  - `POT-Creation-Date: 2026-03-02`
  - `PO-Revision-Date: 2026-03-03`
  - `Language: pt`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Core PO constructs heavily used:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `print option`, etc.)
  - `msgid_plural` + `msgstr[0..1]`
  - `#, c-format` for `%s/%d/%u/%p/%lx` placeholders
- Source references `#:` map each string back to GTK source files (good traceability for audits).
- Large translated enumerations are present:
  - keyboard key labels
  - accessibility roles
  - color names
  - OpenType feature names
  - paper-size names
  - printing option labels/values

### Dependencies
- GNU gettext toolchain and format semantics.
- GTK/GDK/GSK source string extraction/update pipeline.
- GNOME l10n workflow (header points to GNOME team and issue tracker).
- Runtime locale loading by GLib/GTK message catalogs.

### Integration role
This file is the Portuguese UI/error-text surface for a wide cross-section of GTK:
- platform backends (`x11`, `wayland`, `win32`, `macos`, `android`)
- rendering paths (OpenGL/EGL/GLX/Vulkan)
- file chooser, places sidebar, print stack, dialogs
- accessibility and inspector/dev tooling
- command-line helper tools under `tools/`

### Risks
- Placeholder correctness risk in `c-format` strings (order, count, and type).
- Pluralization correctness risk in `msgid_plural` entries.
- Context-sensitive collisions if `msgctxt` semantics are ignored during edits.
- Accelerator/shortcut marker risk (`_` mnemonics) causing duplicates/conflicts in UI.
- Literal-token translation risk (protocols, format tokens, CLI flags, `%` patterns).
- Terminology consistency drift (pt-PT style vs mixed variants) across massive catalogs.
- This chunk ends mid-file; avoid interpreting completeness/state from chunk 1 alone.

### Study notes
- High-impact audit zones in this chunk:
  - backend/graphics error paths (debuggability-critical)
  - file chooser + print dialogs (high user exposure)
  - accessibility role/action strings (assistive-tech quality)
  - inspector/tooling messages (developer UX)
- Preserve translator comments that constrain formatting and non-translatable tokens.
- Obsolete entries (`#~`) are included; they are historical and should not be treated as active runtime strings.
