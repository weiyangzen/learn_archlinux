# Research: sources/gaming/wine/dlls/d3dx9_36/tests/resources.h

Source group: `group-018693-edd4d32de337`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dx9_36/tests/math.c`
- **Purpose:** Main conformance/regression test suite for `d3dx9_36` math APIs in Wine (`D3DXColor*`, matrix/plane/quaternion/vector ops, SH functions, float16 conversion, matrix stack, cubemap SH projection).
- **Important symbols/configuration:**
  - ULP-based comparators: `compare_float`, `compare_vec*`, `compare_matrix`, etc.
  - Assertion helpers: `expect_vec*`, `expect_color`, `expect_plane`, `expect_quaternion`, `expect_matrix`, `expect_vec4_array`.
  - Test entrypoint: `START_TEST(math)` orchestrates all test groups.
  - D3D setup helpers: `create_window()`, `create_device()` for GPU-backed tests (`D3DXSHProjectCubeMap`).
- **Dependencies:**
  - Wine test harness (`wine/test.h`) and `ok()/broken()/skip()`.
  - Direct3D9 + D3DX9 headers/APIs (`d3dx9.h`, COM interfaces).
  - Win32 windowing APIs for device creation.
- **Integration role:** Validates Wine’s `d3dx9_36` behavior against native Windows semantics, including edge cases (`NULL` args, out-of-range SH orders, aliasing inputs/outputs, singular matrices, identity checks).
- **Risks / fragility points:**
  - Large set of hardcoded expected floats with ULP tolerances can be sensitive to platform/compiler FP differences.
  - `compare_float` uses type-punning via pointer cast (`*(int *)&f`), which is technically strict-aliasing-unsafe in standard C (though common in low-level test code).
  - GPU/device-dependent tests may skip on unavailable hardware/caps, reducing coverage in constrained environments.
- **Study notes:**
  - Read in layers: helper compare/expect utilities -> per-domain tests (color/matrix/quaternion/vector/SH) -> `START_TEST`.
  - The file doubles as behavioral documentation for many undocumented edge behaviors (especially SH APIs and `NULL` handling).

## `sources/gaming/wine/dlls/d3dx9_36/tests/res.vsh`
- **Purpose:** Minimal vertex shader assembly source embedded as a test resource.
- **Important symbols/configuration:**
  - `#define REGISTER r0`
  - `vs.1.1` shader model declaration.
- **Dependencies:** Parsed/consumed by D3DX shader/resource-loading test paths (via resource script embedding).
- **Integration role:** Provides deterministic tiny shader payload for resource-based tests.
- **Risks:** Extremely minimal content; behavior depends on assembler/resource loading pipeline elsewhere.
- **Study notes:** Treat as fixture data, not executable test logic.

## `sources/gaming/wine/dlls/d3dx9_36/tests/resources.h`
- **Purpose:** Resource ID registry for this test module.
- **Important symbols/configuration:**
  - `IDB_BITMAP_1x1`, `IDD_BITMAPDATA_1x1`, `IDS_STRING`, `IDB_ASMSHADER`.
- **Dependencies:** Included by `rsrc.rc` (and potentially C tests that look up resource IDs).
- **Integration role:** Keeps resource identifiers centralized and stable across resource and test code.
- **Risks:** ID collisions if expanded carelessly.
- **Study notes:** Small but important contract between `.rc` and C-side resource consumers.

## `sources/gaming/wine/dlls/d3dx9_36/tests/rsrc.rc`
- **Purpose:** Compiles test assets into the module’s Windows resource section.
- **Important symbols/configuration:**
  - `STRINGTABLE`: `IDS_STRING -> "nobitmap"`.
  - Bitmap embedding as both `BITMAP` and raw `RCDATA` (`bmp1x1.bmp`).
  - Shader embedding as `RCDATA` (`res.vsh`).
  - `/* @makedep: ... */` annotations to wire build dependencies.
- **Dependencies:** `resources.h`, `bmp1x1.bmp`, `res.vsh`, resource compiler toolchain.
- **Integration role:** Supplies deterministic embedded assets used by resource-loading tests in the `d3dx9_36/tests` suite.
- **Risks:** Build/runtime failures if resource IDs drift from consumers or referenced files are missing.
- **Study notes:** Key file for understanding how test fixtures are packaged and made available at runtime.

