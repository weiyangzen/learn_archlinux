## `sources/gaming/vkd3d-proton/libs/vkd3d/command.c` (CHUNK `fa3699bcb195-00005-of-00005`)

### Purpose in this chunk
Implements late-stage command-queue infrastructure for vkd3d, focused on:
- Sparse resource binding accumulation + flush to Vulkan (`vkQueueBindSparse`).
- Submission-thread orchestration (`WAIT`, `SIGNAL`, `EXECUTE`, `BIND_SPARSE`, `DRAIN`, callbacks).
- Queue creation/interop helpers (`acquire/release/lock` Vulkan queue).
- `ID3D12CommandSignature` lifecycle and ExecuteIndirect state-template setup using Vulkan DGC (`VK_EXT_device_generated_commands`).
- Initial image layout transition helper.

### Important symbols and configuration
- Sparse binding path:
  - `d3d12_command_queue_bind_sparse()`
  - `d3d12_command_queue_flush_bind_sparse()`
  - Tracks per-resource sparse hazard masks and tile ownership (`tile_mask`, `tracked_count`, `total_tiles`).
  - Splits image binds into regular image tiles vs packed-mip opaque region (`first_packed_tile`, `image_bind_count`, `opaque_bind_count`).
- Submission system:
  - `d3d12_command_queue_add_submission[_locked]()`
  - `d3d12_command_queue_submission_worker_main()`
  - Serialization helpers: `d3d12_command_queue_acquire_serialized()` / `..._release_serialized()`.
  - Submission enum handling includes queue drain and callback variants.
- Queue/Vulkan interop:
  - `vkd3d_acquire_vk_queue()`, `vkd3d_release_vk_queue()`, `vkd3d_lock_vk_queue()`, `vkd3d_unlock_vk_queue()`.
  - Uses timeline semaphore counter increments to preserve ordering for external Vulkan users.
- Command signature/DGC:
  - COM-style methods + cleanup (`d3d12_command_signature_*`).
  - `d3d12_command_signature_init_state_template_dgc()` builds:
    - `VkIndirectCommandsLayoutTokenEXT[]`
    - patch command stream (`struct vkd3d_patch_command`)
    - optional preprocess allocations/pipelines.
  - Validates argument structure (exactly one action arg, last element, stride checks, root-signature compatibility).
- Initial transition:
  - `vk_image_memory_barrier_for_initial_transition()` sets `oldLayout` from zero-init vs undefined and computes `newLayout` from D3D12 state.

### Key dependencies
- Vulkan sync/submission APIs:
  - `vkQueueBindSparse`, `vkQueueSubmit2`, timeline semaphore structs, sparse bind structs.
- Vulkan DGC extension:
  - `vkCreateIndirectCommandsLayoutEXT`, `vkGetGeneratedCommandsMemoryRequirementsEXT`, DGC token types.
- Internal vkd3d systems:
  - queue timeline tracing, fence worker enqueue/callback, allocator scratch pools, root-signature metadata, meta execute-indirect pipeline cache.
- POSIX threading:
  - `pthread_mutex`, `pthread_cond`, worker thread loop.

### Integration role
This chunk is the bridge between high-level D3D12 queue/signature semantics and concrete Vulkan execution:
- Ensures sparse binds are batched and ordered with regular submissions.
- Centralizes queue-thread behavior so fence waits/signals/execute/callbacks share one serialized control plane.
- Enables advanced ExecuteIndirect translation via DGC when available.
- Exposes safe queue interop primitives for external Vulkan access.

### Risks / edge cases visible here
- Memory-pressure paths: many `malloc/reserve` branches bail to cleanup; correctness depends on cleanup consistency.
- Sparse synchronization complexity:
  - Separate sparse queue fallback when graphics queue lacks `VK_QUEUE_SPARSE_BINDING_BIT`.
  - Ordering relies on timeline semaphore value protocol; regression risk if counters/wait insertion change.
- DGC feature gating:
  - Multiple `E_NOTIMPL`/`FIXME` branches (token count limits, push-UBO root signatures, ray tracing indirect templates).
  - Behavior may silently degrade by disabling state template.
- Submission-thread sensitivity:
  - `memmove` queue pop is O(n), potentially hot under many small submissions.
  - Any missed fence/refcount handling in submission variants can leak or misorder work.

### Study notes
- Cross-check earlier chunks for:
  - `d3d12_command_queue_flush_waiters()` semantics and `VKD3D_WAIT_SEMAPHORES_*` flags.
  - Definition/layout of `command_queue->sparse.*` tracked resource records.
- For ExecuteIndirect understanding, follow call chain from signature creation to command-list execution path using `state_template.dgc`.
- Verify how `patch_commands` token stream is consumed (likely compute/meta patch pass before DGC execution).
