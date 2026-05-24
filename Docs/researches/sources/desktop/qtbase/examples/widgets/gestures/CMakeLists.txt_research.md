# Research: sources/desktop/qtbase/examples/widgets/gestures/CMakeLists.txt

Source group: `group-013621-7d062abb2cb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/widgets/gestures/CMakeLists.txt`

### Purpose
Defines the CMake-side entry point for the `widgets/gestures` example set, and conditionally registers the `imagegestures` example only when Qt Widgets is available.

### Important symbols / configuration
- `if(NOT TARGET Qt6::Widgets) return()`: hard gate; skips this example directory if Widgets target is not present in the build.
- `qt_internal_add_example(imagegestures)`: Qt internal macro to add the `imagegestures` example subproject.

### Dependencies
- Requires a configured Qt build exporting `Qt6::Widgets`.
- Relies on Qt’s internal CMake API (`qt_internal_add_example`), so it is tied to Qt’s own build system conventions.

### Integration role
Acts as the CMake integration node for this example folder, forwarding build inclusion to the single child example `imagegestures`.

### Risks / caveats
- If used outside expected Qt superbuild context, internal macro availability may break.
- Silent `return()` can make missing example builds easy to overlook when Widgets is unintentionally absent.

### Study notes
- This file is minimal by design: capability check + one example registration.
- Useful pattern for optional example trees gated by module presence.

---

## FILE: `sources/desktop/qtbase/examples/widgets/gestures/gestures.pro`

### Purpose
Provides the qmake equivalent project definition for the same example group, organizing `imagegestures` as a subdir project and guarding on Widgets availability.

### Important symbols / configuration
- `requires(qtHaveModule(widgets))`: qmake-time feature gate; project is skipped if Widgets module is unavailable.
- `TEMPLATE = subdirs`: declares this as a container project.
- `SUBDIRS = imagegestures`: includes one child project.

### Dependencies
- Requires qmake and Qt module detection via `qtHaveModule`.
- Depends on the `imagegestures` subproject existing and being qmake-compatible.

### Integration role
Legacy/qmake build-system counterpart to the CMake file; keeps example discoverable/buildable in qmake workflows.

### Risks / caveats
- Dual build-system maintenance risk: CMake and qmake definitions can drift if one is updated without the other.
- `requires(...)` skip behavior may hide configuration issues similarly to CMake’s early return.

### Study notes
- Mirrors the same intent as CMake file with qmake idioms.
- Confirms this directory is an aggregator, not an implementation-bearing project itself.

