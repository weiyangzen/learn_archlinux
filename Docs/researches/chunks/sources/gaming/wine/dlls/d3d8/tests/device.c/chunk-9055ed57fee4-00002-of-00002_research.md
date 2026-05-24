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
