# Research: sources/gaming/wine/dlls/d3drm/tests/d3drm.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3drm/tests/d3drm.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3drm/tests/d3drm.c/chunk-f4a3ced2768f-00001-of-00002_research.md` |
| 2 | 262144-426966 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3drm/tests/d3drm.c/chunk-f4a3ced2768f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f4a3ced2768f-00001-of-00002`

## Chunk Notes: `sources/gaming/wine/dlls/d3drm/tests/d3drm.c` (bytes 0–262144, chunk 1/2)

### Purpose
This chunk is the first half of Wine’s Direct3D Retained Mode (`d3drm`) conformance test suite. It validates COM interface behavior, object lifecycle/refcount semantics, parser/load behavior for `.x` mesh data, transform math, and retained-mode device/viewport/frame/light/material/texture APIs across `IDirect3DRM`, `IDirect3DRM2`, and `IDirect3DRM3`.

### Important Symbols / Configuration
- Test helpers:
  - `get_refcount()`, `CHECK_REFCOUNT` for COM lifetime assertions.
  - `compare_float()` / `expect_matrix()` / `expect_vector()` for float/geometry checks with ULP tolerances.
  - `test_class_name()`, `test_object_name()` for `IDirect3DRMObject` metadata contract.
- Embedded fixture data:
  - `data_bad_version`, `data_no_mesh`, `data_ok`, `data_full`, `data_d3drm_load`, `data_frame_mesh_materials`.
  - These encode textual `.x` files used to validate load success/failure and parsed material/group properties.
- Stateful globals:
  - `nb_objects`, `mesh_builder`, callback order arrays (`corder`, `d3drm_corder`), `groups[]` expectations.
- Compatibility annotations:
  - `todo_wine` and `broken(...)` mark behavior differences vs native/older implementations.

### Dependencies
- Headers/APIs:
  - `d3d.h`, `d3drm.h`, `d3drmwin.h`, `initguid.h`, Win32 windowing (`CreateWindowA`, `AdjustWindowRect`).
  - DirectDraw / Direct3D immediate-mode interop (`IDirectDraw*`, `IDirect3DDevice*`, `IDirect3DViewport*`).
- Test harness:
  - `wine/test.h` (`ok`, `todo_wine`, `win_skip`, `winetest_push_context`).

### Integration Role
- Acts as behavioral contract for Wine’s `d3drm` implementation:
  - COM QueryInterface matrix and vtable identity checks (`test_qi`, `test_*_qi`).
  - Retained-mode object creation via class IDs (`IDirect3DRM*_CreateObject`).
  - Scene graph semantics (`Frame` parenting/children, visuals/lights, traversal options).
  - Resource creation paths (`CreateDeviceFromClipper`, `CreateDeviceFromSurface`) and depth-buffer attachment policy.
  - Data loading and callback dispatch (`IDirect3DRM_Load`, destroy callbacks, object load callbacks).
- This is test-only code, but failures here indicate regressions in core `d3drm` runtime behavior and interop.

### Risks / Fragility
- Heavy refcount assertions can be sensitive to minor implementation differences; many tests depend on exact addref/release timing.
- Float comparisons use ULP windows; still fragile across compiler/arch/runtime math behavior.
- Global mutable state (`nb_objects`, `mesh_builder`, callback arrays) can cause ordering coupling if tests are reordered/parallelized.
- Many tests depend on legacy DirectDraw/Direct3D environment and window/display mode behavior (potential CI/environment flakiness).
- `todo_wine`/`broken` indicate known divergence areas; changes can flip expected pass/fail profiles unexpectedly.
- Chunk ends mid-function (`create_device1`), so some setup/cleanup and later expectations are not visible yet.

### Study Notes
- Most valuable sections for understanding retained-mode contracts:
  1. `test_object()` + `test_destroy_callback()` for object factory/refcount/callback semantics.
  2. `test_Viewport()` for init-state vs initialized-state API behavior and invalid-arg matrix.
  3. `test_frame_transform()` for transform combine mode semantics (`REPLACE/BEFORE/AFTER`).
  4. `test_create_device_from_clipper*` and `test_create_device_from_surface*` for DD/D3D interop expectations.
- The `.x` text fixtures are effectively protocol-level specs for parser behavior (error codes, defaults, material/group mapping).

### Chunk 2: `chunk-f4a3ced2768f-00002-of-00002`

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
