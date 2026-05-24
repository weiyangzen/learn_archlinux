# Research: sources/gaming/wine/dlls/wined3d/wined3d_private.h

Source group: `group-019739-43edde4963c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/wined3d/wined3d_private.h`

- **Purpose**: Master internal header for WineD3D. It defines core enums, flags, structs, inline helpers, and cross-module function contracts for state management, shader parsing/compilation, resources, contexts, adapters/devices, command stream, views, swapchains, formats, and fixed-function emulation.
- **Important symbols/configuration**:
  - Global limits and masks: `MAX_*`, `WINED3D_MAX_*`, `WINED3D_LOCATION_*`, `WINED3D_FORMAT_ATTR_*`, `WINED3D_FORMAT_CAP_*`.
  - Core runtime config: `struct wined3d_settings`, `struct wined3d_d3d_info`, `struct wined3d_d3d_limits`, shader/backend selection enums.
  - State machine IDs/macros: `STATE_*`, `STATE_IS_*`, dirty bitmaps in `struct wined3d_context`.
  - Shader IR/parsing surface: instruction enum `WINED3D_SHADER_INSTRUCTION_HANDLER`, register/resource enums, `wined3d_shader_reg_maps`, compile arg structs (`ps_compile_args`, `vs_compile_args`, etc.).
  - Resource model: base `struct wined3d_resource`, specializations (`texture`, `buffer`, `views`), location tracking and migration helpers.
  - Threading/CS controls: `struct wined3d_cs`, queue sizes/timeouts, `wined3d_resource_wait_idle()`, map locks.
- **Dependencies**:
  - Heavy dependence on Wine/Windows internals (`windef`, `winternl`, `d3dkmthk`, etc.).
  - Uses `vkd3d_shader.h` for shader source interop.
  - Uses Wine containers/utilities (`wine/list.h`, `wine/rbtree.h`) across many data structures.
- **Integration role**:
  - Serves as the internal “contract layer” between backend-specific implementations (GLSL/Vulkan/no3d) and shared D3D state/resource logic.
  - Centralizes type/flag definitions so compiler, state tracker, and command submission remain consistent.
- **Risks**:
  - Very high coupling: small changes ripple across many subsystems.
  - Bitfields/packing (`#pragma pack`, many packed flags) are sensitive to compiler/ABI assumptions.
  - Concurrency complexity (CS thread vs client thread, BO map locks, queue wrap logic) is easy to regress.
  - Location/state tracking is error-prone; incorrect invalidation/validation can cause stale data or hazards.
- **Study notes**:
  - Read by subsystem slices: `state/context` -> `resource/texture/buffer` -> `shader frontend/backend`.
  - Track invariants around `STATE_*` IDs and dirty bitmaps.
  - Pay special attention to lifecycle helpers and bind-count/reference helpers to understand hazard prevention.

### FILE: `sources/gaming/wine/dlls/wined3d/wined3d_vk.h`

- **Purpose**: Vulkan backend internal header. It maps WineD3D abstractions onto Vulkan objects, function pointers, extension capability flags, pipeline/render-pass caches, resource wrappers, and Vulkan-specific context/device operations.
- **Important symbols/configuration**:
  - Dynamic proc tables: `VK_INSTANCE_FUNCS()`, `VK_DEVICE_FUNCS()`, and `struct vulkan_ops`.
  - Extension/capability surface: `enum wined3d_vk_extension`, `struct wined3d_vk_info` (`supported[]`, dynamic-state booleans, limits).
  - Vulkan wrappers for core objects: `*_vk` structs for buffers/images/textures/views/query pools/context/device/swapchain.
  - Lifetime tracking: `command_buffer_id`, retired object system (`wined3d_retired_object_vk`), completed/submitted command buffer lists.
  - Pipeline/render-pass cache keys: `wined3d_render_pass_key_vk`, `wined3d_pipeline_layout_key_vk`, `wined3d_graphics_pipeline_key_vk`.
  - Barrier/layout plumbing: helpers like `wined3d_texture_vk_barrier()`, `wined3d_resource_vk_barrier()`, image barrier APIs.
- **Dependencies**:
  - Includes `wine/vulkan.h` with `VK_NO_PROTOTYPES` (manual function loading required).
  - Depends directly on `wined3d_private.h` types and core resource/state infrastructure.
- **Integration role**:
  - Implements backend side of adapter/device/context/resource ops declared in the private core header.
  - Acts as translation layer from D3D-style bind/state/resource model to Vulkan descriptors, pipeline state, and synchronization.
- **Risks**:
  - Extension gating and function-pointer loading errors can fail at runtime in subtle ways.
  - Synchronization/layout transitions are complex; missing or wrong barriers can cause corruption or validation failures.
  - Command-buffer-ID-based retirement is correctness-critical; mistakes can produce use-after-free or leaks.
  - Descriptor pool reuse/fragmentation and cache key correctness can affect stability and performance.
- **Study notes**:
  - Follow object lifetime path: creation -> reference tagging (`*_reference_*`) -> retirement -> destruction.
  - Correlate barrier helpers with bind-mask transitions to understand hazard model.
  - Review pipeline/render-pass key structs to see what state changes trigger pipeline rebuilds.

