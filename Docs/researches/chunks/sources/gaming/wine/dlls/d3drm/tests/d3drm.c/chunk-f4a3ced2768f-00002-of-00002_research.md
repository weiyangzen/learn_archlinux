## Chunk Notes: `sources/gaming/wine/dlls/d3drm/tests/d3drm.c` (chunk-f4a3ced2768f-00002-of-00002)

### Purpose
This chunk is the back half of Wine’s `d3drm` conformance tests. It validates Direct3DRM object behavior against native Windows across:
- Device creation from existing D3D devices (`d3d1`/`d3d2` paths, RM v1/v2/v3).
- Texture loading and pixel/palette interpretation.
- COM `QueryInterface` matrices for texture, viewport, animation, wrap objects.
- Viewport clear semantics (color/depth behavior, scene state side effects).
- Texture-from-surface lifetime rules.
- Animation options/key ordering/deletion semantics.
- Final test registration via `START_TEST(d3drm)`.

### Important Symbols / Configuration
- Device helpers: `create_device2()`, `create_device2_without_ds()`.
- Texture image generators/checkers:
  - `create_bitmap(w,h,palettized)` creates deterministic BMPs in temp files.
  - `test_bitmap_data()` validates `D3DRMIMAGE` layout, orientation, palette, masks.
  - Color constants: `MOD_R=247`, `MOD_G=239`, `MOD_B=251`.
- Viewport/render helpers:
  - `get_surface_color()`, `clear_depth_surface()`.
  - D3D1 execute-buffer emitters: `emit_set_ts`, `emit_set_rs`, `emit_process_vertices`, `emit_tquad`, `emit_end`.
  - Draw routines: `d3d_draw_quad1()` (exec buffer) and `draw_quad2()` (DrawPrimitive).
- Error/behavior contracts heavily asserted with `ok(...)`; known divergence markers via `todo_wine`.

### Dependencies
- DirectDraw (`IDirectDraw*`, surfaces, clippers, z-buffer attachment APIs).
- Direct3D immediate mode (`IDirect3D*`, `IDirect3DDevice*`, viewport interfaces, execute buffers).
- Direct3DRM v1/v2/v3 (`IDirect3DRM*`, device/viewport/texture/animation/wrap interfaces).
- Win32 file APIs (`GetTempPathA`, `GetTempFileNameA`, `CreateFileA`, `WriteFile`, `DeleteFileA`) for texture fixtures.
- Test harness utilities (`ok`, `todo_wine`, `win_skip`, `test_qi`, `CHECK_REFCOUNT`, `get_refcount`).

### Integration Role
This chunk defines behavioral contracts for Wine’s `d3drm` implementation:
- Cross-version object identity and refcount ownership rules.
- Accepted vs rejected argument combinations (`D3DRMERR_BADVALUE`, `D3DRMERR_BADOBJECT`, `E_NOINTERFACE`, etc.).
- Real rendering side effects (clear color/depth, depth test pass/fail, scene-state interactions).
- Binary image decode expectations (orientation differences between texture versions, palette promotion rules).

### Risks / Fragile Areas Highlighted
- Refcount leaks are explicitly expected in some failing init paths; tests manually drain leaked refs with `while (Release() > baseline)`.
- Version-specific inconsistencies are intentional and tested (e.g., `LoadTexture(NULL)` differs between RM v1 and v2/v3).
- `todo_wine` blocks flag known Wine/native mismatches (important when triaging regressions).
- Comment notes indicate native crash risk for invalid `AddRotateKey` input (`NULL` quaternion), so test avoids invoking crash path.
- Clear/Configure behavior for viewport2 appears stateful and non-intuitive (“without Configure, Clear doesn’t work” case).

### Study Notes
- Treat this as a compatibility spec, not just unit coverage: many “odd” behaviors are expected legacy semantics.
- For debugging failures, prioritize:
  1. COM refcount ownership on failed init/re-init paths.
  2. Texture orientation/palette conversion rules by RM interface version.
  3. Viewport clear begin-scene/depth interactions after detach/reattach of z-surfaces.
- `START_TEST(d3drm)` order at the end shows intended execution sequence and dependency flow for reproducing failures.
