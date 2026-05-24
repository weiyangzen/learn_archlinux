# Research: sources/desktop/qtbase/tests/manual/wasm/a11y/CMakeLists.txt

Source group: `group-017338-0ba55ef3deeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/a11y/CMakeLists.txt`

**Purpose**
- Top-level CMake gate for a WASM accessibility manual test area.
- Conditionally includes the `basic_widgets` manual test only when Qt Widgets support is enabled.

**Important symbols / configuration**
- `QT_FEATURE_widgets`: Feature flag checked via `if(...)`.
- `add_subdirectory(basic_widgets)`: Registers/builds the child test directory when the flag is true.

**Dependencies**
- Build-system dependency on Qt’s feature configuration exposing `QT_FEATURE_widgets`.
- Structural dependency on the presence of `basic_widgets/` subdirectory and its own build scripts.

**Integration role**
- Acts as a lightweight dispatcher in the manual test tree (`tests/manual/wasm/a11y`).
- Prevents widget-based WASM a11y manual tests from being added in non-widgets builds.

**Risks**
- If `QT_FEATURE_widgets` is off, this directory contributes no tests; coverage gap is easy to miss.
- Misconfigured feature detection could silently skip intended manual tests.
- Renaming/removing `basic_widgets` without updating this file will break CMake configure.

**Study notes**
- Verify where `QT_FEATURE_widgets` is defined/populated in qtbase feature configuration.
- Check `basic_widgets/CMakeLists.txt` for actual test targets, runtime expectations, and wasm/a11y scope.
- For test coverage mapping, treat this file as a conditional entry point, not a test definition itself.

