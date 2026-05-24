# Research: sources/gaming/wine/dlls/win32u/tests/d3dkmt.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/win32u/tests/d3dkmt.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/win32u/tests/d3dkmt.c/chunk-e64be96fa073-00001-of-00002_research.md` |
| 2 | 262144-320462 | `Docs/researches/chunks/sources/gaming/wine/dlls/win32u/tests/d3dkmt.c/chunk-e64be96fa073-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e64be96fa073-00001-of-00002`

## `sources/gaming/wine/dlls/win32u/tests/d3dkmt.c` (chunk 1/2, bytes 0-262144)

### Purpose
- Large Wine conformance test suite for `D3DKMT*` kernel-mode graphics thunks.
- Validates Windows behavior for adapter/device lifecycle, memory/resource sharing, sync objects, keyed mutex, occlusion/ownership, and cross-API shared-resource interop.

### Important symbols and configuration
- Test helpers/macros:
- `ok_*`, `ok_nt`, `ok_hr`, `ok_vk`, `todo_wine`, `flaky`, `broken` patterns define expected-vs-observed behavior including known Wine gaps.
- Handle classification:
- `is_d3dkmt_handle()`, `check_d3dkmt_global()`, `check_d3dkmt_local()` enforce global vs local D3DKMT handle bit/stride conventions.
- Reverse-engineered runtime descriptors:
- `dxgi_runtime_desc`, `d3d9_runtime_desc`, `d3d11_runtime_desc`, `d3d12_runtime_desc` with `C_ASSERT` size checks and `unknown_*` fields.
- Central probe path:
- `get_d3dkmt_resource_desc()` opens adapter/device, queries/opens shared resource (global handle or NT handle), validates metadata, and cleans up.
- Interop constructors/wrappers:
- D3D9/DXGI/D3D10/D3D11/D3D12 device/resource creation helpers.
- Vulkan instance/device + external memory/semaphore import/export helpers.
- OpenGL EXT external-memory/semaphore/keyed-mutex import helpers.
- Stress matrix:
- `MAKETEST()/GET_API()/GET_DIM()` drives many resource-type combinations in `test_shared_resources()`.

### Dependencies
- Windows graphics/kernel APIs: `d3dkmthk.h`, `NtQueryObject`, SetupAPI/CM APIs, DWM, GDI.
- User-mode graphics stacks: D3D9, DXGI 1.3, D3D11.4, D3D12.
- Vulkan (`wine/vulkan.h`) and WGL/OpenGL (`wine/wgl.h`) extension entrypoints.
- Wine test harness (`wine/test.h`) and Wine debug helpers.

### Integration role
- Acts as behavioral ground truth for Wine’s `win32u`/graphics thunk compatibility against native Windows.
- Bridges low-level D3DKMT semantics with high-level API sharing contracts (DXGI shared handles, NT named handles, Vulkan/GL external handles).
- Encodes expected OS/driver variance directly in tests (`win10 vs win11`, AMD/NVIDIA, llvmpipe, WOW64 conditions).

### Risks and fragility
- Timing-sensitive assertions (`Sleep`, occlusion/ownership transitions) can be flaky.
- Vendor/driver-specific paths (AMD/NVIDIA quirks) may hide regressions or require frequent expectation updates.
- Heavy reliance on undocumented/internal layout (`unknown_*`, exact struct sizes) is brittle across OS revisions.
- Some intentional leaks / lifetime edge tests can complicate debugging if run under strict leak tooling.
- Multiple `todo_wine` / `broken` allowances reduce strictness and may mask new regressions.

### Study notes
- Read by functional clusters: adapter open/close, device create/destroy, VidPn ownership, occlusion, memory info, adapter info, sync/keyed mutex, allocation/resource sharing, then cross-API interop.
- Track handle type transitions carefully: local D3DKMT handle, global share handle, NT handle each use different open/query functions.
- For interop understanding, start with `test_D3DKMTShareObjects()` and `test_shared_resources()` plus helper `get_d3dkmt_resource_desc()`.
- This chunk ends mid-`test_shared_resources()` import-validation logic; final interop conclusions require chunk 2.

### Chunk 2: `chunk-e64be96fa073-00002-of-00002`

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
