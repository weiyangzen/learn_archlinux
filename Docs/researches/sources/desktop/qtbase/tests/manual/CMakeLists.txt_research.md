# Research: sources/desktop/qtbase/tests/manual/CMakeLists.txt

Source group: `group-017059-5131e60aaf9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/CMakeLists.txt`

- **Purpose**: Top-level CMake aggregator for `qtbase` manual tests. It conditionally includes many manual-test subdirectories based on platform and Qt feature flags.
- **Important symbols/configuration**:
  - `if(UIKIT) return()` disables all manual tests for iOS targets.
  - Platform gates: `WIN32`, `UNIX`, `ANDROID`.
  - Feature gates: `QT_FEATURE_graphicsframecapture`, `QT_FEATURE_opengl`, `QT_FEATURE_openssl`, `QT_FEATURE_permissions`, `QT_FEATURE_xcb`, `QT_FEATURE_vulkan`, `QT_FEATURE_egl`.
  - Temporarily disabled suites are documented inline (`embeddedintoforeignwindow`, `foreignwindows`, `qopengltextureblitter`, `qopenglcontext`) with “broken in dev” comments.
- **Dependencies**:
  - Depends on Qt’s feature-detection variables being exported to CMake.
  - Many subtests imply optional module/runtime dependencies (OpenGL/EGL/Vulkan/OpenSSL/XCB, Android content URI stack, Unix networking behavior).
- **Integration role**:
  - Acts as the CMake-era entrypoint for manual test tree composition.
  - Encodes CI/build-graph variability per platform/feature without modifying individual test folders.
- **Risks**:
  - Drift from legacy qmake manifest can silently omit/manual-test coverage (notably disabled or missing dirs).
  - “Broken in dev” commented entries may become stale and never re-enabled.
  - Feature flag naming/availability mismatches across Qt versions can skip expected tests.
- **Study notes**:
  - Compare this list against `manual.pro` to identify migration deltas.
  - Track disabled entries as technical debt items with owner/issue references if available.
  - Validate whether platform exclusions (`UIKIT`, `WIN32` Unix stress tests) still reflect current support policy.

---

### FILE: `sources/desktop/qtbase/tests/manual/manual.pro`

- **Purpose**: Legacy qmake `subdirs` project file that defines the manual test suite composition for `qtbase`.
- **Important symbols/configuration**:
  - `TEMPLATE=subdirs`.
  - `QT_FOR_CONFIG += network-private gui-private` indicates private module config usage for feature probing/build config.
  - Base `SUBDIRS` includes a broad static list.
  - Conditional edits:
    - `!qtConfig(openssl): SUBDIRS -= qssloptions`
    - `qtConfig(opengl) { SUBDIRS += qopengltextureblitter; qtConfig(egl): SUBDIRS += qopenglcontext }`
    - `win32: SUBDIRS -= network_remote_stresstest network_stresstest`
    - `qtConfig(vulkan): SUBDIRS += qvulkaninstance`
    - `qtConfig(xcb): SUBDIRS += xembed`
- **Dependencies**:
  - qmake feature system (`qtConfig(...)`) and private config modules.
  - Same optional stacks as CMake side (OpenSSL/OpenGL/EGL/Vulkan/XCB, platform-specific behavior).
- **Integration role**:
  - Historical/compatibility build manifest for manual tests in qmake-based workflows.
  - Serves as a reference for expected test set when validating CMake migration completeness.
- **Risks**:
  - Possible divergence from CMake file:
    - Present here but absent/commented in CMake (e.g., `fontfeatures`, `embeddedintoforeignwindow`, `foreignwindows`, OpenGL-related entries).
  - qmake-only conditions may no longer be exercised in modern CMake-first builds.
- **Study notes**:
  - Treat as baseline for “intended coverage,” then reconcile with CMake actuals.
  - Check whether omitted tests were intentionally dropped, temporarily broken, or accidentally lost in migration.
  - If maintaining both systems, enforce parity checks to prevent long-term behavioral skew.

