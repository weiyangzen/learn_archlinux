# Research: sources/desktop/qtbase/examples/corelib/platform/CMakeLists.txt

Source group: `group-013445-e9e22a6811e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/corelib/platform/CMakeLists.txt`

### Purpose
Defines which `corelib/platform` examples are built in the CMake build system for this directory.

### Important symbols / configuration
- `if(ANDROID AND QT_FEATURE_widgets)`: gate that requires both:
  - Android target platform.
  - Qt Widgets feature enabled.
- `qt_internal_add_example(androidnotifier)`
- `qt_internal_add_example(androidlanguageexchange)`

These are internal Qt example-registration macros, likely wiring each example subdir into the examples build graph.

### Dependencies
- CMake-based Qt build infrastructure (`qt_internal_add_example` must be available from Qt’s CMake modules).
- Build-time feature variable `QT_FEATURE_widgets`.
- Android toolchain/target context (`ANDROID` variable).

### Integration role
Acts as the CMake-side entry point for Android-specific platform examples under `corelib/platform`. It decides whether these examples are visible to the top-level examples build.

### Risks / observations
- Conditional is strict: non-Android builds and Android builds without Widgets will silently skip both examples.
- Possible build-system drift with `platform.pro`: this CMake file includes `androidlanguageexchange`, while the `.pro` file does not.

### Study notes
- Verify where `androidnotifier` and `androidlanguageexchange` subdirectories live and whether both are maintained for all build systems.
- Confirm whether `QT_FEATURE_widgets` is intended for both examples or only one.

---

## `sources/desktop/qtbase/examples/corelib/platform/platform.pro`

### Purpose
qmake project file for the same example group, defining subdirectories for legacy/non-CMake workflows.

### Important symbols / configuration
- `TEMPLATE = subdirs`: this project aggregates child projects.
- `CONFIG += no_docs_target`: disables doc target generation for this project scope.
- `android: SUBDIRS += androidnotifier`: only adds `androidnotifier` when building for Android.

### Dependencies
- qmake toolchain and mkspec platform scoping (`android:` condition).
- Child subproject `androidnotifier`.

### Integration role
Provides qmake-era inclusion rules for platform examples, parallel to CMake logic in this directory.

### Risks / observations
- Divergence from CMake: missing `androidlanguageexchange` here suggests either:
  - intentional qmake exclusion, or
  - stale/incomplete qmake config.
- If both build systems are expected to be equivalent, this mismatch can cause inconsistent example availability and CI coverage gaps.

### Study notes
- Check commit history for intentional deprecation of qmake support for `androidlanguageexchange`.
- If qmake parity is still required, evaluate whether `SUBDIRS` should include the second Android example.

