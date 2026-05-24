# Research: sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/CMakeLists.txt

Source group: `group-017736-ca0662862dfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/src/kirigami-filepicker/CMakeLists.txt`

### Purpose
Builds the `KirigamiFilepicker` component as a static library, assembling API + declarative/QML-facing file picker sources and wiring logging, include paths, and framework dependencies.

### Important symbols / configuration
- `filepicker_lib_SRCS`: source list for the library:
  - API layer: `api/mobilefiledialog.*`
  - Declarative models/helpers/callbacks: `declarative/dirmodel*`, `filechooserqmlcallback*`, `fileplacesmodel*`
  - QML resource bundle: `declarative/filepicker.qrc`
- `ecm_qt_declare_logging_category(...)`:
  - Identifier: `KirigamiFilepicker`
  - Runtime category: `xdp-kde-file-chooser`
  - Generated header: `mobilefiledialog_debug.h`
- `add_library(KirigamiFilepicker STATIC ...)`: static archive, not shared plugin.
- `POSITION_INDEPENDENT_CODE ON`: enables PIC for static lib reuse in shared contexts.
- Include visibility:
  - `PRIVATE declarative`
  - `PUBLIC api` (exposes API headers to consumers)

### Dependencies
Linked targets:
- `Qt::Quick`
- `Qt::Qml`
- `KF6::I18n`
- `KF6::KIOCore`
- `KF6::KIOFileWidgets`

Build-system dependency pattern indicates ECM/KF tooling (`ecm_qt_declare_logging_category`) and Qt/KF6 stack.

### Integration role
This target is a reusable file-picker implementation unit within `xdg-desktop-portal-kde`, likely consumed by higher-level portal/file chooser components. Public API headers under `api/` suggest other targets include and instantiate its dialog-facing interfaces while internal declarative models stay private.

### Risks / maintenance concerns
- Static linking can increase binary size and duplicate code across consumers if reused in multiple final binaries.
- `PUBLIC api` include exposure means API header changes can ripple into downstream build breaks.
- QML resource (`filepicker.qrc`) must stay synchronized with runtime QML expectations; missing assets become runtime failures.
- Logging category/header coupling (`mobilefiledialog_debug.h`) can break compile paths if renamed/moved without matching CMake updates.

### Study notes
- Map where `KirigamiFilepicker` is linked to identify actual portal integration entry points.
- Inspect `mobilefiledialog.*` for the exported API surface and portal contract assumptions.
- Inspect declarative models for filesystem/place handling behavior and permission boundaries.
- Verify whether consumers rely on the logging category name (`xdp-kde-file-chooser`) for diagnostics/filtering.

