# Research: sources/gaming/wine/dlls/d3d8/tests/device.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3d8/tests/device.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d8/tests/device.c/chunk-9055ed57fee4-00001-of-00002_research.md` |
| 2 | 262144-484826 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d8/tests/device.c/chunk-9055ed57fee4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9055ed57fee4-00001-of-00002`

## `sources/gaming/wine/dlls/d3d8/tests/device.c` (CHUNK `chunk-9055ed57fee4-00001-of-00002`)

### Purpose
Large Direct3D 8 conformance/regression test file for Wine.  
This chunk focuses on device creation/reset, resource lifetime semantics, shader/caps validation, fullscreen/window message behavior, mode switching, cursor behavior, and many API edge cases to match native Windows behavior.

### Important symbols / configuration
- `struct device_desc` + flags:
  - `CREATE_DEVICE_FULLSCREEN`
  - `CREATE_DEVICE_FPU_PRESERVE`
  - `CREATE_DEVICE_SWVP_ONLY`
  - `CREATE_DEVICE_LOCKABLE_BACKBUFFER`
- Core helpers:
  - `create_device()` with fallback logic (depth format + VP mode switching).
  - `reset_device()` wrapper around `IDirect3DDevice8_Reset`.
  - `save_display_modes()` / `restore_display_modes()` for display state hygiene.
  - `flush_events()` to drain pending window/X11 messages before assertions.
- Refcount/assert macros:
  - `CHECK_CALL`, `CHECK_RELEASE`, `CHECK_REFCOUNT`, `CHECK_SURFACE_CONTAINER`, etc.
- Shader blobs:
  - `simple_vs`, `simple_ps` used across shader creation/validation tests.
- Global test harness state for wndproc tests:
  - `expect_messages`, `filter_messages`, `device_window`, `focus_window`, `focus_test_device`, etc.
- Dynamic entry points:
  - `ValidateVertexShader`, `ValidatePixelShader` function pointers (used by `test_validate_vs/ps`).

### Dependencies
- D3D8 COM interfaces (`IDirect3D8`, `IDirect3DDevice8`, textures/surfaces/swapchains/shaders).
- Win32 APIs: windowing, message pump, display mode APIs, monitor APIs, threading/events.
- Wine test framework (`wine/test.h`): `ok`, `skip`, `todo_wine`, `broken`, `flaky`, `trace`.

### Integration role
- Serves as a behavior contract for Wine’s D3D8/wined3d implementation.
- Encodes many native quirks (including known divergences via `todo_wine`/`broken`) so regressions are caught during CI.
- Particularly critical for compatibility-sensitive games relying on undocumented/quirky D3D8 behavior.

### Risks / fragile areas
- Highly environment-sensitive:
  - Window manager/focus model differences (X11/KDE/FVWM/focus-follows-mouse).
  - DPI/scaling effects, virtual desktop constraints, cursor control limitations.
- Timing/race susceptibility:
  - Message ordering assertions and cooperative-level transitions can be flaky.
- System-impacting operations:
  - Frequent fullscreen/mode changes; failures can affect subsequent tests if cleanup misses.
- Intentional assumptions that may fail on unusual hardware/drivers:
  - e.g., expecting `D3DMULTISAMPLE_15_SAMPLES` unavailable.
- Contains crash-avoidance guards for known native crashes (`if (0)` blocks), showing dangerous API edges.

### Study notes
- Useful mental grouping of tests in this chunk:
  1. Resource/refcount/container semantics (`test_refcount`, `test_surface_get_container`, `test_volume_get_container`).
  2. Reset/device-lost behavior and resource pool rules (`test_reset`, `test_reset_resources`, depth-stencil reset/size tests).
  3. Window/focus/mode interaction (`test_wndproc*`, `test_mode_change`, `test_window_style`, `test_device_window_reset`).
  4. Shader/version/validation behavior (`test_shader*`, `test_validate_vs`, `test_validate_ps`).
  5. Misc state/limits/cursor/lock behavior (`test_cursor*`, `test_texture_stage_states`, `test_lockrect_invalid`, etc.).
- The chunk ends mid-`test_private_data`; full conclusions on private-data semantics require chunk 2.

### Chunk 2: `chunk-9055ed57fee4-00002-of-00002`

## `sources/gaming/wine/dlls/d3d8/tests/device.c` (chunk 2/2) Research Notes

### Purpose
This chunk is the back half of Wine’s D3D8 device conformance tests. It stress-tests runtime and driver behavior for:
- Surface/texture/volume creation, locking, block compression alignment, and update paths.
- Swapchain/reset/fullscreen/window interactions.
- Stateblock semantics, shader constants, transforms, and draw-call side effects.
- Multi-adapter / monitor behavior, display mode reporting, cursor clipping, and device creation parameters.
- Error-code and output-pointer correctness on invalid calls.

### Important Symbols / Configuration
- Entrypoint orchestration: `START_TEST(device)` invokes a long ordered test list (including all functions in this chunk).
- Core test functions added in this chunk include:
  - Resource data/locking: `test_surface_blocks`, `test_volume_blocks`, `test_lockbox_invalid`, `test_miptree_layout`, `test_mipmap_lock`, `test_writeonly_resource`, `test_resource_access`.
  - Resource creation/format rules: `test_surface_format_null`, `test_npot_textures`, `test_volume_locking`, `test_update_texture_pool`, `test_update_volumetexture`, `test_format_unknown`, `test_create_rt_ds_fail`.
  - Device/swapchain/window state: `test_lost_device`, `test_swapchain_parameters`, `test_lockable_backbuffer`, `test_swapchain_multisample_reset`, `test_destroyed_window`, `test_pixel_format`, `test_window_position`, `test_cursor_clipping`.
  - State behavior: `test_begin_end_state_block`, `test_shader_constant_apply`, `test_multiply_transform`, `test_draw_primitive`, `test_filter`.
  - Capability and adapter plumbing: `test_device_caps`, `test_get_display_mode`, `test_multi_adapter`, `test_creation_parameters`, `test_check_device_format`, `test_get_info`.
- Test idioms:
  - `ok(...)`, `skip(...)`, `todo_wine`, `broken(...)`, `winetest_push_context/pop_context`.
  - Sentinel pointers (`0xdeadbeef`) validate output pointer writes on failure paths.
  - Capability-gated branching via `IDirect3DDevice8_GetDeviceCaps()` and `CheckDeviceFormat()`.

### Dependencies
- Direct3D8 COM interfaces (`IDirect3D8`, `IDirect3DDevice8`, texture/surface/volume/buffer interfaces).
- Win32 windowing/display APIs (`CreateWindow`, `SetWindowPos`, `GetMonitorInfo`, `ChangeDisplaySettingsEx`, `ClipCursor`, `GetPixelFormat`, etc.).
- Test harness helpers/macros from earlier file context (`create_window`, `create_device`, `reset_device`, `adapter_is_warp`, `registry_mode`, etc.).

### Integration Role
This chunk defines much of the behavioral contract Wine’s D3D8 layer must satisfy across:
- API validation (`D3D_OK` vs `D3DERR_INVALIDCALL` / `D3DERR_NOTAVAILABLE` / `E_FAIL` / `S_FALSE`).
- Driver/runtime compatibility quirks (XP/Vista+/Win10/WARP differences).
- Resource lifetime/refcount and state consistency after draw/update/reset operations.
It is effectively a compatibility safety net for regressions in D3D8 + wined3d interaction.

### Risks / Fragility Areas
- Hardware/driver variance is high; many tests explicitly tolerate divergent behavior (`broken`, `todo_wine`).
- Some API combinations are known crash-prone on native drivers (noted inline for r200 / ATI2N / XP).
- Display topology mutation (`ChangeDisplaySettingsEx`) and fullscreen focus logic can be flaky in CI/VMs.
- Subtle output-pointer semantics differ by API and error path (some preserve pointer, some null it).
- Lost-device behavior is OS-version dependent (Windows 10 differences called out).

### Study Notes
- Best read order by topic:
  1. Block-compressed lock semantics: `test_surface_blocks`, `test_volume_blocks`, `test_lockbox_invalid`.
  2. Pool/usage legality matrices: `test_resource_access`, `test_update_texture_pool`, `test_npot_textures`.
  3. Stateblock edge semantics: `test_begin_end_state_block`, `test_shader_constant_apply`, `test_multiply_transform`, `test_draw_primitive`.
  4. Platform integration: `test_swapchain_parameters`, `test_lost_device`, `test_get_display_mode`, `test_multi_adapter`.
- Key behavioral nuggets:
  - `ApplyStateBlock` does not overwrite shader constants not captured in source block.
  - `Draw*UP` clears current stream/index bindings, and that reset is not stateblock-recorded.
  - `Create*` invalid-call handling has per-API differences in whether output pointers are nulled or untouched.
  - Scratch/system/default/managed pools are heavily differentiated for lockability and update legality.
