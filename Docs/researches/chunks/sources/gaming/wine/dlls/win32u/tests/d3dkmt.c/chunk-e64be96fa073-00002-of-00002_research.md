## Chunk Notes: `sources/gaming/wine/dlls/win32u/tests/d3dkmt.c` (`chunk-e64be96fa073-00002-of-00002`)

### Purpose
This chunk is the back half of `d3dkmt` win32u tests focused on cross-API GPU object sharing and synchronization interop. It stress-tests resource/fence import-export behavior across D3D11, D3D12, Vulkan, and OpenGL, plus a small `D3DKMTEscape` validation block, then wires everything into `START_TEST(d3dkmt)`.

### Important symbols and configuration
- `test_shared_resources()` tail:
  - Validates handle-based and name-based shared resource imports.
  - Branches on KMT vs NT handles (`is_d3dkmt_handle(handle)`), resource dimension (`GET_DIM(test)`), API profile (`GET_API(test)`), keyed mutex flags, and `desc->version/format`.
  - Exercises Vulkan handle types (`OPAQUE_WIN32[_KMT]`, `D3D11_TEXTURE[_KMT]`, `D3D12_RESOURCE`) and GL handle types (`GL_HANDLE_TYPE_*`).
  - Includes handle-lifetime checks (reopen-by-name after `CloseHandle`, vendor-specific expectations).
- Vulkan capability helpers:
  - `has_timeline_semaphore()`
  - `get_timeline_semaphore_limit()`
- Fence/semaphore interop tests:
  - `test_vulkan_semaphore_from_d3d12_fence()`
  - `test_d3d12_fence_from_vulkan_timeline()`
  - `test_d3d12_fence_from_vulkan_binary()`
  - `test_import_opengl_semaphore()`
- `test_shared_fences()`:
  - Main matrix driver for fence/semaphore sharing scenarios.
  - Builds resources from D3D11/D3D12/Vulkan exports, imports into other APIs, and asserts expected behavior.
  - Uses `MAKETEST/GET_API` encoded test ids.
- `test_escape()`:
  - Negative-parameter tests for `D3DKMTEscape`, including Wine-specific escape types.
- `START_TEST(d3dkmt)`:
  - Entry point running all earlier unit blocks plus `test_shared_resources`, `test_shared_fences`, `test_escape`.

### Dependencies
- COM/DXGI/D3D interfaces: `IDXGIFactory3`, `IDXGIAdapter`, `ID3D11Device5`, `ID3D12Device`, fence/resource interfaces.
- Vulkan extension paths: external semaphore/memory Win32 interop, timeline semaphore features/properties.
- OpenGL WGL extension proc loading for external memory/semaphore import.
- Wine test harness macros/utilities: `ok_hr`, `ok_vk`, `ok_nt`, `todo_wine`, `broken`, `win_skip`, `winetest_push_context`.
- Win32 object primitives: named objects, `HANDLE`, `CreateEventW`, `WaitForSingleObject`, `CloseHandle`.

### Integration role
This code is an interop conformance/regression matrix for Wine’s win32u + graphics stack boundaries. It verifies that shared handles, named objects, synchronization primitives, and lifecycle semantics match native Windows (including known vendor quirks) across multiple graphics backends.

### Risks and edge cases
- Heavy vendor-specific divergence already encoded (`AMD`/`NVIDIA` `broken()` paths, crash skips); behavior may drift with new drivers.
- Test fragility from timing (`WaitForFences`, event waits with fixed timeouts).
- Wide scenario matrix increases maintenance burden; partial failures can mask root cause without careful context logging.
- Lifetime semantics differ by backend (e.g., imported GL/Vulkan objects retaining handles differently), easy to regress.

### Study notes
- Read this chunk alongside chunk 1 for setup helpers (`create_*`, import/export wrappers, keyed mutex helpers) to fully map call flows.
- The most valuable logic is in test matrices and expected-status branching; treat `todo_wine` and `broken()` as explicit compatibility annotations.
- For debugging failures, start from `winetest_push_context("%u:%u", GET_API(test), test & 15)` identifiers to pinpoint matrix cell quickly.
