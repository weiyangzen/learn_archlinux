## `sources/gaming/vkd3d-proton/libs/vkd3d/command.c` (Chunk `00001/00005`, bytes `0-262144`)

**Purpose**
Implements a large part of VKD3D’s D3D12 command execution layer on top of Vulkan: queue creation/use, fence/timeline synchronization, command allocator/list lifecycle, render-pass/clear/discard behavior, query handling, and early resource-state-to-Vulkan barrier mapping.

**Important symbols and configuration**
- `MAX_BATCHED_IMAGE_BARRIERS` and `d3d12_command_list_barrier_batch`: batched barrier emission to avoid flushes and preserve transition coalescing.
- Queue/timeline core:
  - `vkd3d_queue_create()`, `vkd3d_queue_drain()`, `vkd3d_queue_add_wait()`
  - `vkd3d_create_timeline_semaphore()`
  - NVIDIA-specific slow timeline workaround path (`d3d12_device_has_slow_cpu_timeline_semaphores()` and fence-proxy submissions).
- Fence systems:
  - Non-shared `d3d12_fence_*` (virtual value, pending updates, wait tickets, event signaling).
  - Shared `d3d12_shared_fence_*` (timeline semaphore export/import style behavior and worker thread for waits).
  - Worker thread loop: `vkd3d_fence_worker_main()` + enqueue path `vkd3d_enqueue_timeline_semaphore()`.
- Command allocator/list core:
  - Command buffer allocation/recycling/reset (`d3d12_command_allocator_allocate_*`, `*_reset_command_pool`, `*_free_command_buffer`).
  - Multi-iteration command list splitting (`d3d12_command_list_begin_new_sequence`, fallback queue handling).
- Rendering and clears:
  - Attachment clear via inline and render-pass paths (`d3d12_command_list_load_attachment`, `*_clear_attachment_inline`).
  - Deferred clear/discard queues and flush rules.
  - Depth/stencil layout promotion/decay tracking (`d3d12_command_list_promote/notify/decay_*dsv*`).
- Query handling:
  - Active query lifecycle begin/end/reset.
  - Virtual query gather path using compute (`d3d12_command_list_gather_pending_queries`).
- Debug/instrumentation hooks:
  - Debug utils labels/regions (`DEBUG_UTILS`, `APP_DEBUG_MARKER_ONLY`).
  - Breadcrumb/timeline trace/profiler hooks (`BREADCRUMBS`, `FAULT`, profiling guards).

**Dependencies**
- Vulkan synchronization and rendering APIs (timeline semaphores, `vkQueueSubmit2`, `vkCmdPipelineBarrier2`, dynamic rendering, query APIs, debug utils, descriptor buffer/push-data extensions).
- POSIX threading primitives (`pthread_mutex`, `pthread_cond`, worker threads).
- Internal VKD3D subsystems from included headers:
  - descriptor debug QA, timestamp profiler, swapchain factory, D3DKMT integration, optional RenderDoc glue.

**Integration role**
This file is a central execution bridge between D3D12 semantics and Vulkan execution primitives:
- Converts D3D12 queue/fence/wait semantics to timeline semaphores + fence worker logic.
- Owns command allocator/list object behavior and VkCommandBuffer lifetime/reuse policy.
- Enforces correctness/perf through driver-specific workarounds, render-pass transition logic, and explicit hazard handling (WAW, deferred clears/discards, DSV layout state).

**Risks and sharp edges**
- High concurrency complexity: multiple mutex/cond domains (`queue->mutex`, `queue->fence_mutex`, `fence->mutex`, worker mutexes), race-prone if invariants break.
- Driver-conditional behavior (notably NVIDIA timeline workaround, tiler suspend/resume logic) can diverge by platform.
- Subtle DSV promotion/decay tracking and separate depth/stencil layout handling are correctness-sensitive.
- Deferred clear/discard fusion and alias-aware `UNDEFINED` transitions can cause hard-to-debug corruption if overlap checks are wrong.
- Command pool recycling and “buggy app” tolerance paths intentionally bend strict API expectations, increasing maintenance burden.

**Study notes**
- Next chunk should be checked for completion of `vk_access_and_stage_flags_from_d3d12_resource_state()` (cut mid-switch) and downstream barrier translation logic.
- Track the full lifecycle of `pending_updates`, `wait_tickets`, and `submission_timeline_count` across queue submit paths to validate ordering assumptions.
- Verify where `d3d12_command_list_track_resource_usage()` and `d3d12_command_queue_add_submission()` are defined/consumed for full integration understanding.

