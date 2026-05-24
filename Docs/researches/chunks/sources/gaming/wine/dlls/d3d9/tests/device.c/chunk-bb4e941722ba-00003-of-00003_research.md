### CHUNK Notes: `sources/gaming/wine/dlls/d3d9/tests/device.c` (chunk `00003/00003`)

**Purpose**
- Final segment of Wine’s D3D9 device conformance tests.
- Focuses on edge-case behavior and API contract verification for resource creation/access, swapchain/reset semantics, adapter/display interactions, shader validation, and D3D9On12 interop.
- Encodes expected Windows behavior via `ok(...)`, `todo_wine`, `broken(...)`, and `skip(...)` patterns.

**Important symbols / configuration**
- Test entry points in this chunk include:
  - Resource/state tests: `test_writeonly_resource`, `test_resource_priority`, `test_resource_access`, `test_stretch_rect`, `test_miptree_layout`, `test_lockable_backbuffer`, `test_vertex_buffer_read_write`, `test_multiply_transform`.
  - Device lifecycle/mode tests: `test_lost_device`, `test_swapchain_parameters`, `test_swapchain_multisample_reset`, `test_get_display_mode`, `test_multi_adapter`, `test_cursor_clipping`, `test_window_position`, `test_destroyed_window`.
  - Format/validation tests: `test_check_device_format`, `test_format_unknown`, `test_get_render_target_data`, `test_render_target_device_mismatch`.
  - Capability tests: `test_device_caps` + helper `_test_device_caps_adapter_group`.
  - Shader validator tests: `test_shader_validator` with custom `IDirect3DShaderValidator9` vtbl shape and callback capture context.
  - D3D9On12 tests: `init_d3d9on12_modules`, `create_d3d9on12_device_`, `test_d3d9on12`.
- Key config/constants:
  - `D3DPOOL_*`, `D3DUSAGE_*`, `D3DSWAPEFFECT_*`, `D3DPRESENTFLAG_LOCKABLE_BACKBUFFER`, `D3DMULTISAMPLE_*`.
  - `CREATE_DEVICE_FULLSCREEN`, `CREATE_DEVICE_LOCKABLE_BACKBUFFER`, `CREATE_DEVICE_SWVP_ONLY`.
  - Vendor/runtime tolerance via `todo_wine` and `broken(...)`.
- Main harness wiring:
  - `START_TEST(device)` registers a window class, validates display mode preconditions, and runs all test functions in sequence (this chunk contributes the tail of that sequence).

**Dependencies**
- Direct3D9 COM interfaces (`IDirect3D9`, `IDirect3DDevice9`, textures/surfaces/buffers/swapchains).
- Win32 windowing/display APIs (`CreateWindowA`, `SetForegroundWindow`, `GetMonitorInfoW`, `EnumDisplayDevicesA`, `ChangeDisplaySettingsExA`, cursor clipping APIs).
- Dynamic module/proc loading for D3D9On12 path:
  - `d3d9.dll`, `dxgi.dll`, `d3d12.dll`.
  - `Direct3DCreate9On12`, `CreateDXGIFactory2`, `D3D12CreateDevice`.
- Relies on helpers defined elsewhere in file: `create_window`, `create_device`, `reset_device`, `flush_events`, `adapter_is_warp`, `get_virtual_rect`, etc.

**Integration role**
- Serves as a regression/compatibility specification for Wine’s D3D9 implementation and wined3d backend behavior.
- Verifies not only success paths but exact error codes (`D3DERR_INVALIDCALL`, `D3DERR_DEVICELOST`, `E_NOINTERFACE`, etc.) and subtle state transitions.
- The `START_TEST(device)` orchestration makes this chunk part of a large end-to-end API behavior matrix.

**Risks / fragility hotspots**
- High environment sensitivity:
  - Multi-adapter and mode-change tests can be flaky on CI, virtual GPUs, remote sessions, or unusual monitor configs.
  - Foreground-window/device-lost tests depend on window manager behavior and timing.
- Vendor/runtime divergence:
  - Many checks have `todo_wine` / `broken(...)`, indicating known differences across Windows versions, WARP, and GPU drivers.
- D3D9On12 tests are opportunistic:
  - Skip when modules/exports are absent; behavior depends on host OS/runtime support.
- Resource-lock assumptions:
  - Tests probe lockability/pitch/layout rules that can differ for compressed/driver-specific formats.

**Study notes**
- Good map of practical D3D9 invariants:
  - Which pools/usages are legal for each resource type.
  - When lock/readback operations are valid.
  - Swapchain/reset parameter normalization behavior.
- `test_resource_access()` is especially dense and worth reading first for policy coverage (pool × usage × format × resource type matrix).
- `test_shader_validator()` documents expected validator callback/error semantics and is useful for implementing/diagnosing `Direct3DShaderValidatorCreate9`.
- `test_d3d9on12()` clarifies expected COM exposure boundaries (`IDirect3DDevice9On12` availability and `GetD3D12Device` behavior).
