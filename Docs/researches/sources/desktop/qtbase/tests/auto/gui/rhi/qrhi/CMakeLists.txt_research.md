# Research: sources/desktop/qtbase/tests/auto/gui/rhi/qrhi/CMakeLists.txt

Source group: `group-016264-9cf7cc2c9a2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/rhi/qrhi/BLACKLIST`

**Purpose**
- Defines platform/backend-specific expected skips for `tst_qrhi`, avoiding false negatives where driver/runtime limitations are known.

**Important Symbols / Configuration**
- `[tessellation vulkan]` + `android`: skips Vulkan tessellation case on Android emulator due to software GL / missing GLES 3.0 capability path.
- `[tessellation:OpenGL]` + `ohos`: skips OpenGL tessellation with custom per-vertex varyings on HarmonyOS.
- `[storageBufferRuntimeSizeGraphics:OpenGL]` + `ohos`: skips OpenGL graphics-stage runtime-sized SSBO test due to `GL_MAX_VERTEX_SHADER_STORAGE_BLOCKS = 0`.

**Dependencies**
- Depends on Qt test blacklist parsing conventions (section headers map to test function/tag/backend combinations).
- Implicitly depends on runtime platform detection (`android`, `ohos`) and graphics backend selection (Vulkan/OpenGL).

**Integration Role**
- Acts as policy glue between generic RHI test logic and platform reality; keeps CI signal useful by distinguishing regressions from known unsupported feature sets.

**Risks**
- Can mask real regressions if entries become stale after driver/platform improvements.
- Section naming drift (test renames/tag changes) can silently invalidate intended skips.
- Limited explanatory metadata (no bug IDs) reduces traceability for future cleanup.

**Study Notes**
- Verify how `tst_qrhi` names test functions/data tags to ensure these selectors still match.
- Check whether Qt’s blacklist format supports comments with tracking IDs; if so, consider adding issue references.
- Periodically revalidate on newer HarmonyOS/OpenGL and Android emulator stacks to prune obsolete skips.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/rhi/qrhi/CMakeLists.txt`

**Purpose**
- Build script for the `tst_qrhi` auto test, supporting both in-tree Qt builds and standalone test builds.

**Important Symbols / Configuration**
- Conditional standalone bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(tst_qrhi)`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Resource collection:
  - `file(GLOB_RECURSE qrhi_resource_files RELATIVE ... data/*)`.
- Test target:
  - `qt_internal_add_test(tst_qrhi ...)`
  - `SOURCES tst_qrhi.cpp`
  - `LIBRARIES Qt::Gui Qt::GuiPrivate`
  - `TESTDATA ${qrhi_resource_files}`
  - `BUILTIN_TESTDATA` (embeds test assets into the binary/package flow for robust execution).

**Dependencies**
- CMake >= 3.16 in standalone mode.
- Qt build internals module for standalone test setup.
- Links against public and private Qt GUI APIs (`Qt::GuiPrivate` indicates reliance on internal interfaces).
- Requires `data/` subtree contents for test assets.

**Integration Role**
- Connects RHI test code/resources into Qt’s internal test harness; ensures resources are available across build/test environments.
- The dual-mode bootstrap allows this test to be built both as part of qtbase and independently.

**Risks**
- `GLOB_RECURSE` can miss intended rebuild triggers depending on generator/workflow; newly added files may require reconfigure.
- Dependence on `Qt::GuiPrivate` increases fragility across internal API refactors.
- `BUILTIN_TESTDATA` may increase binary size and hide filesystem-path-related issues that only appear with external data.

**Study Notes**
- Confirm whether qtbase policy accepts `GLOB_RECURSE` here or prefers explicit file listing for deterministic diffs.
- Inspect `tst_qrhi.cpp` for which private GUI/RHI symbols are actually needed; potential future hardening is to reduce private API coupling.
- Validate how `TESTDATA` + `BUILTIN_TESTDATA` interact in Qt CI runners (embedded vs deployed resource paths).

