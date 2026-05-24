# Research: sources/gaming/proton/wineopenxr/openxr_private.h

Source group: `group-018294-3774fd523589`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/wineopenxr/openxr_loader.c`

- **Purpose**: Main Wine OpenXR loader shim that wraps OpenXR handles, forwards most calls through `UNIX_CALL(...)`, and bridges Windows-facing D3D11/D3D12 apps to host Vulkan/OpenXR.
- **Important symbols/config**:
  - Global runtime state: `g_instance_extensions`, `g_device_extensions`, `g_physdev_vid/pid`, `api_version`.
  - Session typing: `SESSION_TYPE_VULKAN/OPENGL/D3D11/D3D12`.
  - Host callback plumbing: `g_vk_create_instance_callback`, `g_vk_create_device_callback`.
  - Registry/env wiring: `Software\Wine\VR` keys, `__wine_set_unix_env(WINE_VULKAN_DEVICE_VARIABLE, ...)`.
  - Handle wrappers: `wine_XrInstance`, `wine_XrSession`, `wine_XrSwapchain` use pointer-cast handles.
- **Dependencies**: Wine Unix thunk layer, OpenXR runtime API, Vulkan API, DXVK interop (`IDXGIVkInteropDevice2`), vkd3d-proton interop (`ID3D12DXVKInteropDevice*`, `ID3D12DeviceExt1`), Win32 registry/synchronization APIs.
- **Integration role**:
  - Negotiates loader/runtime interface (`xrNegotiateLoaderRuntimeInterface`).
  - Translates and forwards graphics bindings and swapchain formats between DXGI and Vulkan.
  - Rewrites composition layers and event session handles from host handles back to wrapped Wine handles.
  - Injects Vulkan create callbacks so OpenXR Vulkan creation can be coordinated with winevulkan.
- **Risks / notable issues**:
  - `xrCreateSession()` adds to `session_list`, but `xrDestroySession()` does not remove entry before `free` (stale pointer/UAF risk in `xrPollEvent` remapping path).
  - `xrDestroySession()` appears to leak per-session arrays (`composition_layers`, `composition_layer_ptrs`, `projection_views`, `view_infos`).
  - D3D11 error cleanup in `xrEnumerateSwapchainImages()` likely uses wrong index in release loop (`our_d3d11[i]` inside `j` loop).
  - `get_vulkan_extensions()` can block waiting on registry state and may loop with repeated timeout logs.
  - Several allocation/error paths are fragile (possible leaks on partial failures).
- **Study notes**:
  - Read this file as four subsystems: loader init/negotiation, session creation path by graphics API, swapchain image virtualization, frame/layer conversion.
  - The D3D12 acquire/release path uses pre-recorded Vulkan layout transitions plus queue locking; this is critical for correctness.

## `sources/gaming/proton/wineopenxr/openxr_loader.h`

- **Purpose**: Shared public/internal loader definitions for OpenXR wrapper side: types, constants, wrapper structs, and thunk helpers.
- **Important symbols/config**:
  - Extension indirection constants: `WINE_VULKAN_DEVICE_EXTENSION_NAME`, `WINE_VULKAN_DEVICE_VARIABLE`.
  - Wrapper structs: `wine_XrInstance`, `wine_XrSession`, `wine_XrSwapchain`.
  - Conversion helpers: `wine_instance_from_handle`, `wine_session_from_handle`, `wine_swapchain_from_handle`.
  - Callback/context structs: `vk_create_callback_context`, `init_openxr_params`, `is_available_instance_function_openxr_params`.
  - `UNIX_CALL` macro mapping to `WINE_UNIX_CALL(unix_..., ...)`.
- **Dependencies**: Wine core headers (`wine/list.h`, `wine/unixlib.h`, `wine/vulkan.h`), D3D11/12 + DXGI headers, OpenXR loader thunk headers.
- **Integration role**: Defines ABI contract between Windows-side loader code and Unix thunk/host side, including how dispatchable handles are represented and how interop devices are tracked.
- **Risks**:
  - Pointer-cast handle model assumes consistent process-local pointer semantics.
  - Global constants for extension override make behavior centralized but brittle if host/runtime expectations change.
- **Study notes**:
  - This header is the map of runtime object ownership: instance owns interop devices/queues; session owns composition conversion buffers; swapchain owns translated image resources and D3D12 transition bookkeeping.

## `sources/gaming/proton/wineopenxr/openxr_private.h`

- **Purpose**: Host/private OpenXR thunk-side utilities and dispatch plumbing.
- **Important symbols/config**:
  - `WINE_XR_HOST` compile-time role marker.
  - `conversion_context` with small inline buffer + overflow heap list.
  - Allocation helpers: `init_conversion_context`, `conversion_context_alloc`, `free_conversion_context`.
  - Dispatch table functions: `register_dispatchable_handle`, `unregister_dispatchable_handle`, `get_dispatch_table`.
  - Copy macros: `MEMDUP`, `MEMDUP_VOID`.
- **Dependencies**: `openxr_loader.h`, `openxr_thunks.h`, Wine list utilities, pthread/bool.
- **Integration role**: Supports marshalling/unmarshalling complex OpenXR structs for Unix thunk calls while tracking dispatchable handle -> function table bindings.
- **Risks**:
  - `conversion_context` is not thread-safe by itself.
  - Macro-based duplication assumes source validity and correct `count/size`; misuse can overflow logical expectations even if allocator returns memory.
- **Study notes**:
  - Treat `conversion_context` as per-call scratch arena; lifetime must end with `free_conversion_context`.
  - Dispatch table externs are central to host function routing for wrapped OpenXR objects.

