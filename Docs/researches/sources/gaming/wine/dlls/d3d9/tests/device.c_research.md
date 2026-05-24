# Research: sources/gaming/wine/dlls/d3d9/tests/device.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3d9/tests/device.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d9/tests/device.c/chunk-bb4e941722ba-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d9/tests/device.c/chunk-bb4e941722ba-00002-of-00003_research.md` |
| 3 | 524288-680958 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d9/tests/device.c/chunk-bb4e941722ba-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bb4e941722ba-00001-of-00003`

## `sources/gaming/wine/dlls/d3d9/tests/device.c` (Chunk `00001/00003`, bytes `0-262144`)

### Purpose
This chunk defines the core harness and a large first set of conformance tests for `IDirect3DDevice9` behavior in Wine’s D3D9 test suite.  
It validates API semantics against Windows behavior, especially around:
- vertex declaration/FVF mapping,
- resource/refcount lifetime,
- reset/lost-device behavior,
- swapchains/backbuffers,
- cursor and window/focus handling,
- display mode transitions,
- message ordering (`WM_*`),
- edge-case draw and state behavior.

### Important symbols / configuration
- Global dynamic-entry handles/function pointers:
  - `d3d9_handle`, `d3d12_handle`, `dxgi_handle`
  - `pDirect3DCreate9On12`, `pCreateDXGIFactory2`, `pD3D12CreateDevice`
- Device creation flags / config:
  - `CREATE_DEVICE_FULLSCREEN`, `CREATE_DEVICE_NOWINDOWCHANGES`, `CREATE_DEVICE_FPU_PRESERVE`, etc.
  - `struct device_desc` (adapter/window/size/flags)
- Test utility helpers:
  - `create_window()`, `flush_events()`, `create_device()`, `reset_device()`
  - `save_display_modes()` / `restore_display_modes()`
  - `compare_elements()` (vertex declaration comparison)
- Refcount/assertion macros:
  - `CHECK_CALL`, `CHECK_RELEASE`, `CHECK_REFCOUNT`, `CHECK_SURFACE_CONTAINER`, etc.
- Message-testing infrastructure:
  - `test_proc`, `wndproc_thread`, `expect_messages`, `filter_messages`, `DEVICE_WINDOW/FOCUS_WINDOW`
- FPU control-word test support (x86/x64 non-arm64ec):
  - `set_fpu_cw()`, `get_fpu_cw()`, dummy `IUnknown` callbacks.

### Dependencies
- DirectX/Windows headers: `d3d9.h`, `d3d9on12.h`, `dxgi1_4.h`, `psapi.h`, Win32 window/display APIs.
- Wine test framework via `utils.h` (`ok`, `skip`, `todo_wine`, `flaky`, `trace`, `broken`).
- Heavy reliance on real OS/window-manager/display-driver behavior.

### Integration role in repository
- Acts as high-signal regression coverage for Wine D3D9 device correctness.
- Encodes observed native Windows quirks as expected behavior (including unstable or driver/WM-specific paths).
- Protects wined3d/d3d9 changes from silently breaking compatibility-critical app/game behavior.

### Risks / fragility
- Highly environment-sensitive:
  - multi-monitor, fullscreen mode changes, focus rules, WM policy (KDE/fvwm), DPI scaling.
- Contains many known unstable allowances (`todo_wine`, `flaky`, `broken`), so signal can be noisy.
- Some tests intentionally avoid known crash paths on old hardware/Windows.
- Global mutable test state (`expect_messages`, window globals, registry/display mode interactions) increases coupling and ordering sensitivity.
- Display mode mutation tests can interfere with subsequent tests if cleanup fails.

### Study notes
- `test_refcount()`, `test_reset()`, `test_wndproc()`, and `test_mode_change()` are the most behavior-dense sections for understanding Wine/Windows parity expectations.
- The file distinguishes “implicit” objects (swapchain/backbuffer/depth-stencil) from explicit resources with nuanced lifetime/refcount semantics.
- FVF/declaration conversion tests document compatibility assumptions that are easy to regress in vertex pipeline code.
- This chunk ends at the start of `test_set_rt_vp_scissor()`; additional behavior is likely in later chunks.

### Chunk 2: `chunk-bb4e941722ba-00002-of-00003`

## `sources/gaming/wine/dlls/d3d9/tests/device.c` (chunk `00002-of-00003`)

**Purpose**
- This chunk is a large conformance block for D3D9 device/resource behavior: viewport/scissor resets, volume/surface container semantics, lock/unlock rules, query behavior, shader creation/constant limits, mipmap/autogen behavior, texture/surface format handling, and stateblock capture/apply semantics.
- It encodes Windows behavior (including version/driver quirks) as executable expectations for Wine’s D3D9 implementation.

**Important symbols / configuration**
- Core test entry points here include: `test_volume_get_container`, `test_volume_resource`, `test_vb_lock_flags`, `test_vertex_buffer_alignment`, `test_query_support`, `test_occlusion_query`, `test_timestamp_query`, `test_unsupported_shaders`, `test_mipmap_gen`, `test_filter`, `test_lockrect_invalid`, `test_surface_blocks`, `test_volume_blocks`, `test_lockbox_invalid`, `test_shared_handle`, `test_begin_end_state_block`, `test_shader_constant_apply`, `test_vdecl_apply`, `test_resource_type`, etc.
- Common harness/macros: `ok`, `skip`, `broken`, `todo_wine`, `win_skip`, `trace`, `winetest_push_context/pop_context`.
- Capability gating is pervasive via `IDirect3DDevice9_GetDeviceCaps()` and flags like `D3DPTEXTURECAPS_*`, shader version fields, and format checks via `IDirect3D9_CheckDeviceFormat()`.
- Device creation modes are explicitly varied (`CREATE_DEVICE_SWVP_ONLY`, `CREATE_DEVICE_MIXED_ONLY`, fullscreen flags, unknown backbuffer format, lockable backbuffer) to test HWVP/SWVP differences.
- Many assertions validate strict HRESULT contracts and pointer side effects (e.g., output pointer must remain unchanged on failure, expected NULLing, refcount deltas).

**Dependencies**
- Direct3D9 COM interfaces and resource families: textures (2D/cube/volume), surfaces, buffers, queries, shaders, stateblocks, declarations.
- Win32/windowing and GDI paths (`HWND`, `HDC`, `GetDC`, pixel format APIs, `DIBSECTION`) for `GetDC` and pixel format behavior.
- Timing/perf APIs (`QueryPerformanceCounter/Frequency`) for query throughput and timeout-avoidance checks.
- Local helpers not shown in this chunk but required: `create_window`, `create_device`, `wait_query`, `get_refcount`, `adapter_is_warp`, globals like `registry_mode`.

**Integration role**
- This is compatibility-spec coverage: it documents and enforces edge-case D3D9 behavior that real games/drivers depend on, including odd legacy behaviors (XP vs Win7 divergences, undocumented query enum `0x16`, WARP differences, driver-specific high-byte outputs).
- It protects Wine from regressions in state management, resource lifetime/refcounting, memory layout, and API validation logic.

**Risks / fragility**
- Several tests are intentionally driver/OS-sensitive and use `broken()`/`todo_wine`; behavior may differ across GPUs/runtime versions.
- Timing-dependent logic (occlusion query loops, skip thresholds) can be flaky under load.
- Some noted Windows crash paths are guarded with `if (0)`; accidental enablement would destabilize runs.
- This chunk is partial (starts/ends mid-function), so exact call ordering and surrounding fixtures are incomplete in this view.

**Study notes**
- Useful mental grouping:
  - Query semantics: support probing, data-size/partial-buffer writes, begin/end ordering, overflow behavior.
  - Lock semantics: valid/invalid rect/box geometry, double-lock/unlock behavior, block-compressed alignment/offset math.
  - Shader limits: supported model validation, constant register boundaries, SWVP vs HWVP differences.
  - State capture semantics: `BeginStateBlock/EndStateBlock`, shader constants/declarations capture vs apply behavior.
- This chunk is a good reference for “what D3D9 actually does” rather than what headers/spec text alone imply.

### Chunk 3: `chunk-bb4e941722ba-00003-of-00003`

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
