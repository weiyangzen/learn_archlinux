## Chunk `chunk-c806c250dbf9-00001-of-00002` — `sources/desktop/gtk/po/pa.po` (partial)

### Purpose
Punjabi (`pa`) GNU gettext catalog for GTK, translating user-facing strings across GTK/GDK/GSK core, platform backends, inspector UI, print stack, media modules, and GTK tooling.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gtk+.HEAD`
  - `Language: pa`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2023-08-31`
  - `PO-Revision-Date: 2023-09-01`
- Uses standard gettext fields:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `print option`, etc.)
  - plural entries: `msgid_plural`, `msgstr[0]`, `msgstr[1]`
  - translator-state flags like `#, fuzzy`
  - obsolete history entries marked `#~`

### Dependencies
- Gettext toolchain and format semantics (`msgfmt`, PO parsing rules, plural logic, c-format placeholders).
- Upstream source references (`#:`) tie strings to GTK C/UI files, e.g.:
  - `gdk/*`, `gtk/*`, `modules/printbackends/*`, `tools/*`, `gtk/ui/*.ui`.
- Runtime integration depends on locale loading of compiled catalogs (`.mo`) by GTK/gettext stack.

### Integration role
- Central localization layer for Punjabi in GTK:
  - Core runtime errors (clipboard, GL/EGL/GLX, Vulkan, DnD, file chooser, networking, printing).
  - Accessibility role/action names (AT-SPI/UIA-facing text).
  - Inspector/debugger UI labels and tool help text.
  - Printing backend options and printer states.
  - CLI tool usage/help/error output (`gtk-builder-tool`, `gtk-path-tool`, `gtk-rendernode-tool`, `updateiconcache`, etc.).
- This file directly affects UX clarity and diagnostics quality for Punjabi users across desktop and developer tooling.

### Risks
- Multiple untranslated/empty entries in this chunk (`msgstr ""`) and many `fuzzy` entries can leak English text or low-confidence translations.
- Placeholder correctness risk in `c-format` strings (`%s`, `%d`, `%p`, reordered `%1$s/%2$d`): mistranslation can cause formatting/runtime issues.
- Accelerator/key-label consistency risk (`_` mnemonics, short key names like `Ctrl`, `Alt`, `KP`) can degrade usability.
- Large catalog spanning many subsystems increases drift risk when upstream msgids change.
- Presence of obsolete blocks (`#~`) indicates churn; stale translations may persist if not cleaned and reviewed.

### Study notes
- Validate with strict checks: `msgfmt --check --verbose`.
- Prioritize review buckets:
  1. `fuzzy` + empty `msgstr` entries.
  2. All `c-format` and pluralized strings.
  3. Accessibility and keyboard-label contexts (high UX sensitivity).
  4. Tool help/usage blocks (developer-facing correctness).
- Since this is chunk `1/2`, finalize quality conclusions only after scanning remaining half for completion/fuzzy ratios and consistency patterns.
