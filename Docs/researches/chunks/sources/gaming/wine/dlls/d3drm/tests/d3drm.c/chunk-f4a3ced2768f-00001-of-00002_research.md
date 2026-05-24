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
