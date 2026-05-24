## CHUNK: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/dispatch_object.cpp` (bytes 0-262144)

### Purpose
Generated chassis/dispatch implementation for Vulkan Validation Layers. It forwards Vulkan calls to `instance_dispatch_table` / `device_dispatch_table`, while optionally translating wrapped layer handles to raw driver handles and wiring validation objects.

### Important Symbols / Configuration
- `DispatchInstance::InitValidationObjects()` and `DispatchDevice::InitValidationObjects()`
  - Define validation object creation order (thread safety, stateless, legacy, object tracking, state/core/best-practices/GPUAV/sync/gpu_dump).
  - Order is explicitly documented as behavior-critical.
- `HandleWrapper::UnwrapPnextChainHandles(const void* pNext)`
  - Large `sType` switch over many `vku::safe_*` structs.
  - Recursively unwraps handles in nested `pNext` chains and array members.
- `DISPATCH_MAX_STACK_ALLOCATIONS` (`32`)
  - Used with `small_vector` for temporary converted argument buffers.
- `wrap_handles` gate
  - Fast path: direct dispatch when false.
  - Wrapped path: deep-copy with `vku::safe_*`, `Unwrap`, then dispatch; on creation success, `WrapNew`; on destroy, `Erase`.
- `NotDispatchableHandle(VkObjectType)`
  - Decides whether `SetPrivateData`/`GetPrivateData` object handle needs unwrap.
- Platform/feature compile gates:
  - `VK_USE_PLATFORM_*`, `VK_ENABLE_BETA_EXTENSIONS` control emitted entrypoints.

### Dependencies
- Core includes:
  - `chassis/dispatch_object.h`, `utils/cast_utils.h`, `vk_safe_struct.hpp`, `custom_containers.h`.
- Validation modules instantiated here:
  - `thread_tracker`, `stateless`, `legacy`, `object_tracker`, `state_tracker`, `core_checks`, `best_practices`, `gpuav`, `sync`, `gpu_dump`.
- Strong reliance on generated `vku::safe_*` wrappers and layer handle map helpers (`Unwrap`, `WrapNew`, `Erase`).

### Integration Role
This file is the generated call boundary between application-visible Vulkan handles and the lower driver dispatch, while also coordinating validation subsystem composition. It is central to correctness for handle wrapping across core + extension APIs (including swapchain/video/etc.).

### Risks / Gotchas
- Generated file: direct edits will be lost; changes must go through generator (`dispatch_object_generator.py` and related metadata).
- Unwrap coverage risk: missing/new `pNext` struct cases can leave wrapped handles unconverted.
- Duplication risk: many core/KHR alias wrappers must stay behaviorally aligned.
- Lifetime mapping risk: mismatch of `WrapNew`/`Erase`/`Unwrap` can cause stale handles or leaks.
- Performance risk: heavy per-call copying/unwrapping for large arrays and deep chains (mitigated somewhat by `small_vector`).

### Study Notes
- Treat this as pattern-driven generated glue, not hand-authored business logic.
- For audits, focus on:
  1. Validation object initialization order and settings gates.
  2. `UnwrapPnextChainHandles` completeness for new Vulkan structs/extensions.
  3. Create/destroy symmetry for wrapped non-dispatchable objects.
- This chunk ends mid-function (`CmdPipelineBarrier2KHR`), so remaining API wrappers continue in later chunks.
