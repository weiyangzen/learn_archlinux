# Research: sources/desktop/qtbase/tests/auto/corelib/platform/CMakeLists.txt

Source group: `group-015314-16bcb409dbce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for platform-specific `corelib/platform` auto-tests in `qtbase`. It conditionally includes subtest directories by target platform and packaging mode.

### Important symbols / configuration
- `if(ANDROID)`: enables Android test subsets:
  - `android`
  - `android_appless`
  - `androiditemmodel`
  - `androidactivityalias`
  - `android_legacy_packaging` only when `NOT QT_USE_ANDROID_MODERN_BUNDLE`
- `if(WIN32)`: enables `windows` platform tests.
- `QT_USE_ANDROID_MODERN_BUNDLE`: feature flag controlling whether legacy Android packaging tests are built.

### Dependencies
- Relies on CMake platform variables/macros: `ANDROID`, `WIN32`.
- Relies on presence of listed subdirectories containing their own `CMakeLists.txt`.
- Relies on Qt build configuration exposing `QT_USE_ANDROID_MODERN_BUNDLE`.

### Integration role
Acts as a platform gate in the test tree: it decides which platform test modules are part of the build, affecting test coverage matrix across Android/Windows and Android packaging variants.

### Risks
- Coverage blind spots if platform flags are misdetected or CI matrix does not include both packaging modes.
- Legacy packaging tests can silently be skipped when modern bundle mode is enabled.
- Missing/renamed subdirectories would fail configuration at include time.

### Study notes
- Next step: inspect each referenced subdirectory’s `CMakeLists.txt` to map exact test targets and whether they are compile-only vs runtime tests.
- Verify CI jobs build both `QT_USE_ANDROID_MODERN_BUNDLE=ON/OFF` if legacy compatibility is still required.

