# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d/vkd3d_private.h

Source group: `group-020262-318c8f66eb16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d/vkd3d_private.h`

- **Purpose**: Central internal header for `vkd3d`’s D3D12-over-Vulkan implementation. It defines core constants, internal object layouts, inline helpers, and cross-module function prototypes used across device, resource, descriptor, pipeline, queue, and synchronization code.
- **Important symbols/configuration**: 
  - Compile-time knobs/macros: `VK_NO_PROTOTYPES`, `VK_CALL(f)`, descriptor magic tags (`VKD3D_DESCRIPTOR_MAGIC_*`), hard limits (`VKD3D_MAX_*`).
  - Capability model: `struct vkd3d_vulkan_info` with extension/feature booleans and limits.
  - Core runtime objects: `vkd3d_instance`, `d3d12_device`, `d3d12_resource`, `d3d12_descriptor_heap`, `d3d12_root_signature`, `d3d12_pipeline_state`, `d3d12_command_list`, `d3d12_command_queue`, `d3d12_fence`.
  - Descriptor/view internals: `vkd3d_desc_header`, `vkd3d_view`, `d3d12_desc`, atomic ref helpers (`vkd3d_view_incref`, `d3d12_desc_get_object_ref`).
  - Utility conversions/helpers: format mapping (`vkd3d_format`), resource dimension helpers, Vulkan proc loading APIs.
- **Dependencies**: Heavy dependency on Vulkan types/proc pointers, D3D12 COM interfaces/types, Wine utilities (`list`, `rbtree`), and internal headers (`vkd3d_common`, `vkd3d_memory`, `vkd3d_shader`, etc.).
- **Integration role**: Acts as the private ABI between many `.c` units in `libs/vkd3d`; nearly every subsystem reads/writes the structures declared here. `vulkan_procs.h` is included via macro expansion to generate instance/device proc tables.
- **Risks**:
  - Concurrency complexity: descriptor writes/refcount races are explicitly handled; easy regression area.
  - Memory/object lifetime hazards: many manual refcounts (`refcount`, `internal_refcount`) and cached/recycled descriptor/view objects.
  - Feature-gating risk: behavior changes with extension availability (`KHR_push_descriptor`, timeline semaphores, mutable descriptors).
  - Struct coupling risk: large shared structs increase blast radius of field/layout changes.
- **Study notes**:
  - Trace object lifecycle first: `d3d12_device_create` → heaps/resources/views → command list/queue submission → fence signaling.
  - Focus on descriptor path and synchronization path; those are most subtle.
  - Keep `vkd3d_vulkan_info` and `vk_descriptor_heap_layouts` in mind as key policy/control surfaces.

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d/vkd3d_shaders.h`

- **Purpose**: Embeds HLSL compute shader source strings used for UAV clear operations across buffer/texture dimensional variants and numeric types.
- **Important symbols/configuration**:
  - Shader string constants: `cs_uav_clear_*_{float,uint}_code` for buffer, 1D, 1D array, 2D, 2D array, 3D.
  - Shared push/constant layout pattern: `clear_value`, `dst_offset`, `dst_extent` (`u_info` struct).
  - Thread group sizes vary by target: `128x1x1` (buffer), `64x1x1` (1D), `8x8x1` (2D/3D families).
- **Dependencies**: Consumed by shader compilation/pipeline setup code referenced from UAV clear state (`vkd3d_uav_clear_state` in `vkd3d_private.h`).
- **Integration role**: Provides source payloads used to build specialized clear pipelines (`pipelines_float` / `pipelines_uint`) for typed UAV clears.
- **Risks**:
  - Any mismatch between host-side dispatch dimensions/descriptor binding and these shader expectations can produce silent incorrect clears.
  - Separate float/uint variants imply type-selection correctness is critical.
- **Study notes**:
  - Verify how `dst_extent` and dispatch counts are computed in call sites.
  - Confirm binding conventions and root signature/pipeline layout alignment with these minimal shaders.

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d/vulkan_procs.h`

- **Purpose**: Macro-driven canonical list of Vulkan instance/device function pointers (core + selected extensions), used to generate proc tables in different structs.
- **Important symbols/configuration**:
  - Macro hooks: `VK_INSTANCE_PFN`, `VK_INSTANCE_EXT_PFN`, `VK_DEVICE_PFN`, `VK_DEVICE_EXT_PFN`.
  - Coverage includes core commands needed by D3D12 emulation (resource creation, command recording, submission, sync).
  - Extension proc groups include `KHR_draw_indirect_count`, `KHR_get_memory_requirements2`, `KHR_push_descriptor`, `KHR_timeline_semaphore`, plus selected `EXT_*`.
- **Dependencies**: Included by `vkd3d_private.h` with different macro definitions to materialize fields in `vkd3d_vk_instance_procs` and `vkd3d_vk_device_procs`; loaded by `vkd3d_load_vk_*_procs`.
- **Integration role**: Single source of truth for dynamically loaded Vulkan entry points when building with `VK_NO_PROTOTYPES`.
- **Risks**:
  - Missing proc entries or extension mismatch can break runtime feature paths.
  - Comments indicate ordering constraints (`vkDestroyInstance`, `vkDestroyDevice` “load first”), suggesting initialization fragility if loader logic diverges.
- **Study notes**:
  - When adding a Vulkan feature, update this list and corresponding `vkd3d_vulkan_info` capability checks together.
  - Cross-check call sites for extension-guarded usage before assuming availability.

