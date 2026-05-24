# Research: sources/desktop/qtbase/tests/manual/wasm/CMakeLists.txt

Source group: `group-017337-954cc5006695`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/wasm/CMakeLists.txt`

**Purpose**
- Defines which manual WebAssembly test/example subprojects are built under `qtbase/tests/manual/wasm`.
- Uses feature-gating so widget-dependent tests are only included when widgets are enabled.

**Important symbols / configuration**
- `add_subdirectory(...)`: pulls child test directories into the build graph.
- `if(QT_FEATURE_widgets) ... endif()`: conditional inclusion for widget-based/manual GUI tests.
- Always-included modules: `eventloop`, `rasterwindow`, `a11y`.
- Widget-gated modules: `cursors`, `localfiles`, `localfonts`, `qstdweb`, `clipboard`, `windowmanagement`, `foreignwindows`.

**Dependencies**
- CMake project context from Qt’s build system.
- Qt feature variable `QT_FEATURE_widgets` (set upstream by Qt configure/build options).
- Each listed subdirectory must contain valid CMake targets.

**Integration role**
- Acts as the top-level aggregator for wasm manual tests in this folder.
- Encodes platform/feature test coverage boundaries (core vs widget-enabled scenarios).

**Risks / caveats**
- If `QT_FEATURE_widgets` is off, many manual tests silently disappear from build coverage.
- Build break risk if any referenced subdirectory is missing or has invalid CMake.
- No explicit comments explaining why each test is gated; intent must be inferred.

**Study notes**
- Cross-check each subdirectory’s own `CMakeLists.txt` to map test binaries and runtime expectations.
- Compare with CI/build presets to see when `QT_FEATURE_widgets` is enabled for wasm.

---

### FILE: `sources/desktop/qtbase/tests/manual/wasm/README.md`

**Purpose**
- Human-oriented index of manual wasm examples/tests and what each demonstrates.
- Positions these as reference implementations for Qt-for-WebAssembly application behavior.

**Important symbols / configuration**
- Describes focus areas:
  - `cursors`: cursor handling
  - `eventloop`: startup, event loops, dialog `exec()`
  - `localfiles`: browser upload/download flows
  - `rasterwindow`: basic GUI/event handling
  - `qtwasmtestlib`: native auto test framework (mentioned here, not shown in provided CMake file)

**Dependencies**
- Conceptual dependency on Qt for WebAssembly runtime behavior and browser integration constraints.
- Documentation depends on folder names staying aligned with actual build layout.

**Integration role**
- Serves as onboarding/readme for developers exploring manual wasm test coverage.
- Bridges test folders to practical platform concerns (event loop semantics, file I/O, UI behavior).

**Risks / caveats**
- Drift risk: README content may not match current build inclusions (e.g., `qtwasmtestlib` listed here but not in provided `CMakeLists.txt` snippet).
- Contains typos (“demonstrates”, “WebAssambly”), which can reduce clarity/searchability.
- Not exhaustive for all directories currently in CMake (`a11y`, `clipboard`, etc. absent in listed content).

**Study notes**
- Verify whether README is outdated versus current directory set.
- If doing repo-wide mapping, reconcile README entries with actual CMake targets to identify stale docs.

