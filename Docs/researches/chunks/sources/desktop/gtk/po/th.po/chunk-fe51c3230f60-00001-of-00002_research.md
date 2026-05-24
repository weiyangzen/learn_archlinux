## CHUNK Notes — `sources/desktop/gtk/po/th.po` (bytes `0-262144`, chunk `1/2`)

### Purpose
Thai gettext catalog for GTK/GDK/GSK and related GTK tools. It maps English `msgid` strings to Thai `msgstr` for runtime UI/errors/help text localization.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gtk+`
  - `POT-Creation-Date: 2025-10-17`
  - `PO-Revision-Date: 2025-10-23`
  - `Language: th`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;` (Thai has one plural form in this catalog)
- Uses gettext conventions:
  - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `printer option`, etc.)
  - `#, c-format` entries with `%s`, `%d`, `%u`, `%p`, `%lx` placeholders
  - plural entries via `msgid_plural` + `msgstr[0]`
- UI accelerator markers are preserved in translations via `_` (e.g. `_Open`, `_Cancel`) and must remain unique per dialog/menu scope.
- Contains locale behavior directives encoded as strings, e.g.:
  - `calendar:week_start:0`
  - `calendar:MY`
  - year/number format tokens (`%Y` → `%EY`, `%d`, time formats)

### Dependencies
- Consumed by gettext/libintl tooling (`msgfmt`, runtime locale loading).
- Source references span many GTK subsystems:
  - `gdk/*` (clipboard, drag/drop, GL/EGL/GLX/WGL/Vulkan, loaders)
  - `gtk/*` (dialogs, file chooser, accessibility, inspector, print)
  - `tools/*` CLI utilities (`gtk4-builder-tool`, `gtk4-image-tool`, `gtk4-path-tool`, `gtk4-rendernode-tool`, etc.)

### Integration role
- Acts as the Thai localization layer for both app-facing GTK widgets/dialogs and developer tooling diagnostics.
- High breadth: core desktop UX (file dialogs, printing, places sidebar), accessibility role names, graphics backend errors, and tool help/usage text.
- Context-rich translations ensure the same English token can be translated differently by feature domain.

### Risks
- Placeholder integrity risk: any mismatch in `%` specifiers/order can break formatting at runtime.
- Accelerator conflicts risk: duplicate `_` mnemonics in same UI scope can degrade keyboard navigation.
- Context drift risk: same `msgid` across contexts can be mistranslated if `msgctxt` handling is missed.
- Terminology consistency risk across very large domain coverage (graphics, print, accessibility, CLI).
- Chunk ends mid-file (`too`), so validation requires chunk 2 for full-catalog checks.

### Study notes
- Prioritize QA checks on:
  - all `c-format`/plural entries,
  - accelerator uniqueness in major dialogs,
  - calendar/number/time locale directives,
  - high-impact user flows (file chooser, print dialog, mount/network UI).
- This chunk shows broad and recently updated coverage; full confidence requires whole-file compile/lint (`msgfmt --check`) after including chunk 2.
