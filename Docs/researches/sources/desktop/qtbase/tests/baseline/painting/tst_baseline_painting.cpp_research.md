# Research: sources/desktop/qtbase/tests/baseline/painting/tst_baseline_painting.cpp

Source group: `group-016851-f4f7b305be1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/baseline/painting/.gitignore`
- **Purpose:** Ignores local test executable/artifact `tst_lancelot` in this baseline painting test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_lancelot`.
- **Dependencies:** None at code level; tied to local build output naming.
- **Integration role:** Prevents accidental commit of generated test binary during local/CI builds.
- **Risks:** If build output name changes, stale binaries may stop being ignored.
- **Study notes:** Confirms historical/internal test name is “Lancelot,” matching class `tst_Lancelot` in source.

### `sources/desktop/qtbase/tests/baseline/painting/CMakeLists.txt`
- **Purpose:** Defines the `tst_baseline_painting` baseline-rendering test target, test data collection, and embedded resources.
- **Important symbols/configuration:**
  - `file(GLOB_RECURSE ... scripts/* fonts/*)` collects runtime test assets into `TESTDATA`.
  - `qt_internal_add_test(tst_baseline_painting ...)` wires sources from `../shared` plus `tst_baseline_painting.cpp`.
  - Links: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Network`; conditionally `Qt::OpenGL` via `qt_internal_extend_target(... QT_FEATURE_opengl)`.
  - `qt_internal_add_resource(... PREFIX "/" FILES images/* fonts/*)` embeds image/font fixtures into Qt resource system.
  - Standalone test bootstrap branch uses `Qt6BuildInternals` when not building inside full Qt tree.
- **Dependencies:** Qt test infrastructure (`qt_internal_*`), shared baseline helpers, GUI/Network/OpenGL modules, and resource/testdata files.
- **Integration role:** Build-system entry point that ensures baseline scripts/fonts/images are available both as testdata and resource-backed inputs for rendering comparisons.
- **Risks:**
  - `GLOB_RECURSE` may hide missing explicit file tracking; CMake regeneration behavior can surprise when files are added/removed.
  - OpenGL test coverage depends on feature flag and platform/runtime support.
- **Study notes:** Dual asset path is intentional: `.qps` scripts are filesystem testdata; many images/fonts are resource-embedded for deterministic lookup (`:/...`).

### `sources/desktop/qtbase/tests/baseline/painting/tst_baseline_painting.cpp`
- **Purpose:** Implements baseline image-rendering tests across multiple paint backends/formats (Raster, OpenGL, Pdf) using script-driven paint commands and baseline-server comparison.
- **Important symbols/configuration:**
  - Core class: `tst_Lancelot : QObject`.
  - Engine enum: `Raster`, `OpenGL`, `Pdf`.
  - Lifecycle: `initTestCase()` connects to baseline server, loads `.qps` scripts + checksums, registers test fonts; `cleanupTestCase()` disconnects.
  - Data/exec pattern: each `*_data()` calls `setupTestSuite(...)`; each test calls `runTestSuite(engine, format, [surfaceFormat])`.
  - Baseline hooks/macros: `QBASELINE_SKIP_IF_BLACKLISTED`, `QBaselineTest::newRow(...)`, `QBASELINE_TEST(rendered)`, `QBASELINETEST_MAIN(...)`.
  - OpenGL precondition probes: `checkSystemGLSupport()` and `checkSystemCoreGLSupport()`.
  - PDF path is macOS-gated (`testPdf_data` skips elsewhere) and uses `sips` via `QProcess` to rasterize generated PDF for comparison.
  - Uses `PaintCommands` with type switch (`ImageType`, `OpenGLBufferType`, `PdfType`) in `paint(...)`.
- **Dependencies:**
  - Local/shared helpers: `paintcommands.h`, `qbaselinetest.h`, `baselineprotocol`, `lookup3`.
  - Qt modules: Gui, Test, FontDatabase, PdfWriter, TemporaryFile, Process, and optional OpenGL classes.
  - External runtime tool for PDF test: macOS `sips`.
- **Integration role:** This is the runtime test orchestrator for baseline painting fidelity, driving script inputs through backend-specific devices and reporting rendered output to the baseline infrastructure.
- **Risks:**
  - Environment sensitivity: baseline server availability, script file discovery, GPU/driver capability, and `sips` presence/behavior.
  - OpenGL assumptions: multisample/depth-stencil FBO creation may fail on CI/headless systems; BGR30 internal format handling differs for GLES vs desktop GL.
  - Legacy macro use: file explicitly undefines `QT_NO_FOREACH`; modernization debt remains.
  - PDF verification portability is limited (implemented only for macOS path).
- **Study notes:**
  - Script checksum is used in row registration, likely for baseline key stability/versioning.
  - Local blacklist excludes `rasterops.qps` for GL/CoreGL suites, indicating known backend divergence for that script.
  - Render target size is fixed at `800x800` across backends to keep baseline comparisons aligned.

