# Research: sources/desktop/qtbase/tests/auto/gui/platform/CMakeLists.txt

Source group: `group-016258-d09e5e78d8eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/platform/CMakeLists.txt`

### Purpose
This CMake file conditionally includes a platform-specific GUI test subdirectory for Qt’s `qtbase` auto tests.

### Important symbols / configuration
- `QT_FEATURE_xcb`: Feature flag indicating whether XCB (X11 backend support) is enabled in this Qt build.
- `add_subdirectory(qx11info)`: Adds/builds the `qx11info` test suite only when the feature is on.

### Dependencies
- Depends on Qt’s feature configuration system exposing `QT_FEATURE_xcb`.
- Depends on the existence of the `qx11info` subdirectory and its own build definitions.

### Integration role
- Acts as a gate in the test tree under `tests/auto/gui/platform`.
- Ensures X11/XCB-specific tests are compiled only on compatible configurations, avoiding irrelevant or failing builds on non-X11 platforms.

### Risks
- If `QT_FEATURE_xcb` is misconfigured, X11 tests may be silently skipped (coverage gap) or incorrectly included.
- No fallback or diagnostic message is present; skipped tests are implicit.

### Study notes
- This file is intentionally minimal and declarative.
- To understand actual test behavior, inspect `tests/auto/gui/platform/qx11info/` next.

