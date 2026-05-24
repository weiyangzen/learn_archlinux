# Research: sources/desktop/qtbase/tests/CMakeLists.txt

Source group: `group-014877-411a30d6ee78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/CMakeLists.txt`

### Purpose
Top-level test build orchestration for `qtbase/tests`, with special handling when building **standalone tests** (outside a full Qt superbuild) and optional inclusion of Squish tests.

### Important symbols / configuration
- `QT_BUILD_STANDALONE_TESTS`:
  - Gates extra dependency discovery/setup needed only for standalone mode.
- `find_package(Qt6 ... COMPONENTS Core)`:
  - Explicit early `Qt6::Core` discovery.
  - Comment explains this must be plain `find_package` (not `qt_find_package`) due to component handling when super-packages are already found.
- `qt_internal_set_up_config_optimizations_like_in_qmake()`:
  - Aligns optimization flags for standalone qtbase tests with qmake-like behavior.
- `qt_find_package(...)` calls:
  - `WrapDBus1` (`dbus-1`)
  - `ICU` (`i18n`, `uc`, `data`, minimum `50.1`)
  - `WrapOpenSSL`
  - `WrapOpenSSLHeaders`
- `qt_build_tests()`:
  - Central trigger to add/build test targets.
- `QT_FEATURE_test_squish` + `add_subdirectory(squish)`:
  - Conditionally includes Squish-based test subtree.

### Dependencies
- Qt6 Core (required in standalone path).
- Optional/feature-driven external stacks: D-Bus, ICU, OpenSSL (+ headers wrapper), Squish.

### Integration role
Acts as the entry CMake layer for qtbase test infrastructure: prepares environment/dependencies, then delegates bulk test target creation to `qt_build_tests()`, with extra conditional test suite extension (`squish`).

### Risks / pitfalls
- Standalone mode can fail early if dependency wrappers/modules are missing or mismatched.
- Subtle package-resolution behavior difference between `find_package` and `qt_find_package` is explicitly called out; altering this may break standalone detection.
- Optimization-flag behavior divergence risk if helper function is removed/changed.

### Study notes
- Trace `qt_build_tests()` definition to understand how tests are enumerated and grouped.
- Verify where `QT_FEATURE_test_squish` is defined and what runtime/tooling requirements Squish adds.
- Inspect wrapper package modules (`WrapDBus1`, `WrapOpenSSL*`) for platform-specific behavior.

---

## FILE: `sources/desktop/qtbase/tests/README`

### Purpose
Runtime environment requirements for reliably executing Qt autotests/benchmarks in this directory (especially Linux X11 desktop behavior assumptions).

### Important symbols / configuration
- Requires active X11 desktop session with valid `DISPLAY`.
- Expected desktop context: KDE3/KDE4-era behavior assumptions.
- Window manager focus policy:
  - Must be **click-to-focus** (not focus-follows-mouse).
  - Disable “click to activate” behavior; newly opened windows should auto-activate.

### Dependencies
- Functional Linux X11 desktop session and permissive X11 connection environment.
- Window manager settings matching stated focus/activation semantics.

### Integration role
Serves as test-runner operational contract: documents non-code preconditions that many GUI/input-sensitive tests implicitly depend on.

### Risks / pitfalls
- Flaky or consistently failing GUI tests if WM focus rules differ.
- Headless/CI environments without real X11 desktop/session may violate assumptions.
- Desktop-environment drift (modern compositors/Wayland defaults) can invalidate KDE3/4-oriented expectations.

### Study notes
- For CI modernization, map these X11 assumptions to current tooling (`xvfb`, nested sessions, WM config scripting).
- Identify which tests are focus/mouse-sensitive and require strict environment parity.

