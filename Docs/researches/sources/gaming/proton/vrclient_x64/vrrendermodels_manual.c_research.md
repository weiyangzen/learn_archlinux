# Research: sources/gaming/proton/vrclient_x64/vrrendermodels_manual.c

Source group: `group-018223-6b75a4cee908`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/vrclient_x64/vrcompositor_manual.c`

- Purpose: Manual shims for `IVRCompositor` versions (005–029) that translate Windows D3D11/D3D12 textures into Vulkan-compatible payloads before `VRCLIENT_CALL`, then restore/cleanup state after submit/handoff/skybox calls.
- Important symbols/configuration: `struct submit_state`, `struct set_skybox_override_state`, `load_compositor_texture_dxvk`, `load_compositor_texture_d3d12`, `free_*`, `transition_image_layout`, `compositor_data_set_d3d12_device`, `lock_queue`/`unlock_queue`, `need_lock_for_wait_get_poses`, `compositor_data.{dxvk_device,d3d12_device*,explicit_timing_mode,d3d11_explicit_handoff,handoff_called}`.
- Dependencies: DXVK interop (`IDXGIVkInteropSurface/Device`), vkd3d-proton interop (`ID3D12DXVKInteropDevice*`), Vulkan function pointers loaded from `winevulkan.dll`, OpenVR ABI-versioned param structs/macros from `vrclient_private.h`.
- Integration role: Central compatibility bridge for compositor calls; handles texture type conversion, Vulkan image layout transitions, queue locking semantics, and explicit timing mode behavior differences across OpenVR versions.
- Risks: Heavy versioned duplication increases drift risk; visible copy/paste hazards (e.g., `IVRCompositor_029_PostPresentHandoff` calls `post_present_handoff_init(..., 28)`). Limited failure checks for Vulkan/DLL proc loading. Global `compositor_data` lifecycle/concurrency is complex. Some diagnostic/release calls look typo-prone (depth/motion handling paths).
- Study notes: Trace `vrclient_translate_texture_dxvk/d3d12` and `VK_PROCS` definitions in `vrclient_private.h`; verify ownership rules around `compositor_data` and queue lock ordering; audit all version wrappers for parameter mismatches.

### `sources/gaming/proton/vrclient_x64/vroverlay_manual.c`

- Purpose: Manual `IVROverlay::SetOverlayTexture` wrappers across versions; converts D3D11 textures via DXVK interop to Vulkan-compatible texture data around the runtime call.
- Important symbols/configuration: `struct set_overlay_texture_state`, `load_overlay_texture_dxvk`, `free_unix_overlay_texture_dxvk`, versioned `winIVROverlay_*_SetOverlayTexture`.
- Dependencies: D3D11 + DXVK interop headers, Vulkan layout enums, `VRCLIENT_CALL`/OpenVR versioned param structs.
- Integration role: Lightweight overlay-path counterpart to compositor conversion, ensuring temporary image layout transition to `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL` and submission queue lock during call.
- Risks: Versions 001–005 are explicitly unimplemented and return `VROverlayError_InvalidHandle`. Only DirectX(D3D11) conversion path is handled here; other texture types pass through unchanged. Error handling is mostly warn-and-continue.
- Study notes: Compare with compositor conversion for parity gaps (D3D12/Vulkan explicit handling); verify whether older unimplemented overlay versions are still reachable in target runtimes.

### `sources/gaming/proton/vrclient_x64/vrrendermodels_manual.c`

- Purpose: Manual `IVRRenderModels` helpers for D3D11 texture loading and object lifetime management across interface versions 002/004/005/006.
- Important symbols/configuration: `load_into_texture_d3d11`, `ivrrendermodels_load_texture_d3d11_async`, `ivrrendermodels_load_into_texture_d3d11_async`, `LoadTextureD3D11_Async`, `LoadIntoTextureD3D11_Async`, `FreeTextureD3D11`, heap-backed wrapper structs `render_model` / `render_model_texture_map`.
- Dependencies: D3D11 device/context APIs, versioned OpenVR texture-map structs (`_090`, `_1237`), `VRCLIENT_CALL`, Win32 heap APIs.
- Integration role: Adapts OpenVR CPU-side texture maps into GPU D3D11 textures, and normalizes ABI differences between interface versions while preserving runtime-owned free paths.
- Risks: Strict format assumptions (`DXGI_FORMAT_R8G8B8A8_UNORM_SRGB`, no mipmap/alternate map-format support) may reject valid runtimes/assets. Wrappers rely on correct external call sequencing for allocated wrapper memory. Minimal validation beyond QI/type checks.
- Study notes: Confirm struct layout/ownership contracts in `vrclient_private.h`; inspect whether non-sRGB or mip-enabled render model textures exist in modern runtimes.

### `sources/gaming/proton/vrclient_x64/vrsystem_manual.c`

- Purpose: Manual `IVRSystem` hooks for `GetOutputDevice` and `GetDXGIOutputInfo`; especially a Vulkan-instance/LUID fixup path when callers request DirectX-style output device info.
- Important symbols/configuration: `fixup_get_output_device_pre`, `fixup_get_output_device_post`, `g_instance_extensions`, `winevulkanW`, versioned `GetOutputDevice` wrappers (017/019/020/021/022/023/026), many `GetDXGIOutputInfo` stubs.
- Dependencies: `winevulkan.dll` dynamic proc lookup, Vulkan instance/device property APIs (`vkCreateInstance`, `vkGetPhysicalDeviceProperties2`, `VkPhysicalDeviceIDProperties`), texture-type constants from OpenVR bridge headers.
- Integration role: Converts DirectX/DXGI texture-type requests into temporary Vulkan probing so runtime can return a physical device, then maps that to an 8-byte LUID-style value expected by Windows-side consumers.
- Risks: `GetDXGIOutputInfo` is stubbed to zeros across versions (functional limitation). Limited null/error checks around DLL/proc resolution and allocations. `IVRSystem_026_GetOutputDevice` uses `_023` param/call symbols, which is likely intentional ABI reuse but worth verification.
- Study notes: Validate `g_instance_extensions` source and lifecycle; confirm expected LUID byte-order/size assumptions; cross-check whether zeroed DXGI output info impacts headset/GPU selection logic in practice.

