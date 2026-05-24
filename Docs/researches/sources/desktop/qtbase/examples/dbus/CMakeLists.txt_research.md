# Research: sources/desktop/qtbase/examples/dbus/CMakeLists.txt

Source group: `group-013497-70c138014a97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/dbus/CMakeLists.txt`

**Purpose**
- Declares which D-Bus examples in `qtbase/examples/dbus` are built under CMake, with platform/feature/module gating.

**Important symbols/configuration**
- `if(NOT TARGET Qt6::DBus) return()`: hard gate; skips all examples if DBus module target is unavailable.
- `if(NOT ANDROID)`: excludes `pingpong` and `complexpingpong` on Android.
- `qt_internal_add_example(pingpong)`: always added on non-Android when DBus exists.
- `if(QT_FEATURE_process) qt_internal_add_example(complexpingpong)`: feature gate for process support.
- `if(TARGET Qt6::Widgets)`: adds widget-based examples only when Widgets module is present:
  - `chat`
  - `remotecontrolledcar`

**Dependencies**
- Build-time targets/features:
  - `Qt6::DBus` (mandatory for any example here)
  - `Qt6::Widgets` (for GUI examples)
  - `QT_FEATURE_process` (for `complexpingpong`)
- Implied Qt internal CMake API: `qt_internal_add_example`.

**Integration role**
- Acts as the CMake-side dispatcher for this example folder.
- Encodes portability policy (Android exclusion) and module/feature capability checks.
- Should stay behaviorally aligned with `dbus.pro` for dual build-system consistency.

**Risks**
- Drift risk versus qmake manifest (`dbus.pro`) if example list or gates change in only one file.
- Silent omission risk: unmet targets/features lead to examples not being built without explicit error.
- Android policy is broad (`NOT ANDROID`) and may hide examples that could be partially supported.

**Study notes**
- Compare with qmake conditions to verify parity:
  - DBus required globally.
  - `complexpingpong` tied to process capability.
  - Widgets examples tied to Widgets module.
- For troubleshooting missing examples, inspect configured targets/features in the CMake cache/build summary.

---

## FILE: `sources/desktop/qtbase/examples/dbus/dbus.pro`

**Purpose**
- qmake subdirs project file enumerating D-Bus examples and gating them by module/feature availability.

**Important symbols/configuration**
- `requires(qtHaveModule(dbus))`: project-level prerequisite; aborts/ignores if DBus module missing.
- `TEMPLATE = subdirs`: this `.pro` aggregates child example projects.
- `SUBDIRS = pingpong`: baseline example.
- `qtConfig(process): SUBDIRS += complexpingpong`: adds process-dependent example.
- `qtHaveModule(widgets) { SUBDIRS += chat remotecontrolledcar }`: adds Widgets-based examples only when available.

**Dependencies**
- qmake test functions:
  - `qtHaveModule(dbus)`
  - `qtHaveModule(widgets)`
  - `qtConfig(process)`
- Child subprojects:
  - `pingpong`
  - `complexpingpong`
  - `chat`
  - `remotecontrolledcar`

**Integration role**
- Legacy/parallel build-system counterpart to the CMake file.
- Defines the same example-set policy for qmake-based builds and CI paths still using qmake metadata.

**Risks**
- No explicit Android gate here, unlike CMake; potential behavior mismatch depending on qmake platform handling in child projects.
- Same drift risk: edits in CMake may not be mirrored here (or vice versa), causing inconsistent example coverage.

**Study notes**
- Validate parity with CMake as part of maintenance checks.
- If platform-specific differences appear, inspect child `.pro` files to see whether Android filtering is delegated downstream.

