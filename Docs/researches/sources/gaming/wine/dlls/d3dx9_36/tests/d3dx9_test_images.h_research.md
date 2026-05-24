# Research: sources/gaming/wine/dlls/d3dx9_36/tests/d3dx9_test_images.h

Source group: `group-018692-6e4e3883e9ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/d3dx9_36/tests/Makefile.in`
- **Purpose:** Build manifest for Wine’s `d3dx9_36` test DLL.
- **Key config:** `TESTDLL = d3dx9_36.dll`, `EXTRADEFS = -DD3DX_SDK_VERSION=36`.
- **Dependencies:** Links against `d3dx9`, `d3d9`, `user32`, `gdi32`.
- **Integration role:** Enumerates test units (`asm.c`, `core.c`, `line.c`, `surface.c`, etc.) and resource script (`rsrc.rc`) that become one test binary.
- **Risk/maintenance note:** SDK version macro is central; behavior guards in tests depend on this value and can flip expected outcomes when changed.
- **Study note:** Use this file first to map test surface area and dependency boundaries.

### `sources/gaming/wine/dlls/d3dx9_36/tests/asm.c`
- **Purpose:** Validates shader assembly/preprocess APIs (`D3DXAssembleShader*`, `D3DXPreprocessShader*`) including include resolution, file/resource loading, and error codes.
- **Important symbols:** `test_include` (`ID3DXInclude` impl), `testD3DXInclude_open/close`, `assembleshader_test()`, `d3dxpreprocess_test()`, `START_TEST(asm)`.
- **Key behaviors tested:** `#include` recursion/path handling, `parent_data` expectations, terminated vs non-terminated include buffers, null argument handling, missing files/resources, ANSI/Wide variants.
- **Dependencies:** Win32 file APIs (`CreateFileA`, `WriteFile`, temp paths), D3DX9 interfaces/buffers, Wine test macros (`ok`, `todo_wine`, `winetest_push_context`).
- **Integration role:** Regression suite for D3DX shader text pipeline compatibility against Windows behavior.
- **Risks:** Temporary file/directory state and platform path semantics can cause flaky behavior; many `todo_wine` markers indicate known divergence zones.

### `sources/gaming/wine/dlls/d3dx9_36/tests/bmp1x1.bmp`
- **Purpose:** Tiny BMP fixture used by image/surface/texture tests.
- **Observed structure:** Valid BMP header with 1x1 dimensions and minimal pixel payload (small canonical sample).
- **Integration role:** Deterministic on-disk input for loader/conversion paths where in-memory blobs are not used.
- **Risk:** Binary test assets are opaque in review and easy to corrupt accidentally; treat as immutable fixture.
- **Study note:** Cross-reference with callers in `surface.c` / `texture.c` for exact expected decode semantics.

### `sources/gaming/wine/dlls/d3dx9_36/tests/core.c`
- **Purpose:** Broad conformance tests for core D3DX9 objects and helper APIs.
- **Important symbols:** `test_ID3DXBuffer`, `test_ID3DXSprite`, `test_ID3DXFont`, `test_D3DXCreateRenderToSurface`, `test_ID3DXRenderToSurface`, `test_D3DXCreateRenderToEnvMap`, `test_ID3DXRenderToEnvMap`, plus device-state helpers (`retrieve_device_state`, `apply_device_state`, `compare_device_state`).
- **Coverage highlights:** Argument validation, refcount correctness, transform/state side effects, scene lifecycle correctness, text layout behavior (`DrawText*` flag matrix), glyph cache/texture properties, render-to-surface/envmap descriptor normalization and state restoration.
- **Dependencies:** D3D9 device/window setup, GDI text metrics and glyph APIs, D3DX core interfaces, Wine test framework.
- **Integration role:** Main behavior contract for many D3DX9 COM wrappers and stateful rendering helpers; catches ABI, state leakage, and semantic mismatches.
- **Risks:** Heavy dependence on driver/device capabilities and host font/GDI behavior; extensive `todo_wine` sections indicate known parity gaps and potential future expectation updates.

### `sources/gaming/wine/dlls/d3dx9_36/tests/d3dx9_test_images.h`
- **Purpose:** Shared test-fixture and assertion utility header for image/texture/surface/volume tests.
- **Important symbols/config:** DDS header/format structs, DDS flag constants, large embedded fixtures (BMP/PNG/JPG/DDS/raw pixel blocks), format/debug helpers (`debug_d3dformat`, `get_bpp_for_d3dformat`), validation macros (`check_image_info`, `check_dds_header`), readback helpers for volume/texture verification.
- **Dependencies:** `d3dx9tex.h`, `ddraw.h`, Direct3D types, Wine debug/test helpers, `<assert.h>`.
- **Integration role:** Centralizes golden data and comparison logic, enabling consistent checks across multiple test C files.
- **Risks:** Very large inline binary arrays raise maintenance cost and review difficulty; helper assertions assume specific format coverage (asserts fire if new formats are used without updates).
- **Study note:** Treat as both fixture repository and mini test-utility library; understanding this file is key to decoding expectations in `surface.c`, `texture.c`, and `volume.c`.

### `sources/gaming/wine/dlls/d3dx9_36/tests/line.c`
- **Purpose:** Focused tests for `ID3DXLine` creation, device association, transform side effects, and width validation.
- **Important symbols:** `compare_matrix`, `expect_mat`, `test_create_line`, `test_line_width`, `START_TEST(line)`.
- **Key behaviors tested:** Invalid-call handling for null args, `GetDevice` identity/ref behavior, `Begin/End` world transform save/restore, default width (`1.0f`), invalid width rejection (`<=0`), valid width update.
- **Dependencies:** D3D9 device/window bootstrap and D3DX line interface; Wine test macros.
- **Integration role:** Regression guard for a smaller but stateful D3DX API surface that can leak device state if mishandled.
- **Risks:** Floating-point matrix comparison tolerance and device creation prerequisites can introduce environment-sensitive failures.
- **Study note:** Good entry point for understanding Wine’s test style around COM lifetime + render-state invariants.

