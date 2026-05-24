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
