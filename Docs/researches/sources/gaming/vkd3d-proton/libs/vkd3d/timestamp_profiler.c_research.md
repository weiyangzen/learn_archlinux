# Research: sources/gaming/vkd3d-proton/libs/vkd3d/timestamp_profiler.c

Source group: `group-018330-b3cc93bc91c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/libs/vkd3d/swapchain.c`

**Purpose**
- Implements `IDXGIVkSwapChain2` and `IDXGIVkSwapChainFactory` on top of Vulkan WSI for vkd3d-proton.
- Bridges DXGI-like Present/latency/HDR/color-space behavior to Vulkan swapchain creation, blit, present wait, and timing APIs.
- Owns lifecycle for user backbuffers, Vulkan swapchain images/views/semaphores/fences, wait thread, and frame pacing logic.

**Important symbols and configuration**
- Core object: `struct dxgi_vk_swap_chain` with major sub-states: `present`, `user`, `timing`, `frame_rate_limit`, `wait_thread`, `properties`.
- COM entrypoints: `dxgi_vk_swap_chain_*` methods in `dxgi_vk_swap_chain_vtbl`; factory via `dxgi_vk_swap_chain_factory_*`.
- Present path: `dxgi_vk_swap_chain_Present()` queues callback `dxgi_vk_swap_chain_present_callback()` which drives acquire/blit/present asynchronously.
- Swapchain recreation and mode logic: `dxgi_vk_swap_chain_recreate_swapchain_in_present_task()`, present-mode selection helpers, format/color-space helpers.
- Timing/pacing: `dxgi_vk_swap_chain_update_wait_timing_capabilities()`, `dxgi_vk_swap_chain_setup_present_timing_request()`, wait worker thread, CPU limiter `dxgi_vk_swap_chain_delay_next_frame()`.
- Low-latency support: NV (`VK_NV_low_latency2`) via `dxgi_vk_swap_chain_set_latency_sleep_mode`, `dxgi_vk_swap_chain_set_latency_marker`, `dxgi_vk_swap_chain_latency_sleep`; AMD anti-lag via `dxgi_vk_swap_chain_anti_lag_state_update`.
- Environment variables used in this file:
- `VKD3D_SWAPCHAIN_PRESENT_MODE`
- `VKD3D_SWAPCHAIN_IMAGES`
- `VKD3D_SWAPCHAIN_LATENCY_FRAMES`
- `VKD3D_SWAPCHAIN_DEBUG_LATENCY`
- `VKD3D_FRAME_RATE`

**Dependencies**
- Vulkan WSI and sync primitives (`vkCreateSwapchainKHR`, `vkAcquireNextImageKHR`, `vkQueuePresentKHR`, timeline semaphores, fences, query APIs for present timing/wait2).
- DXGI/D3D12-side vkd3d types (`d3d12_command_queue`, `d3d12_resource`, `IDXGIVkSurfaceFactory`, `vkd3d_meta_get_swapchain_pipeline`).
- Platform-specific sync/sleep paths (`DuplicateHandle`/`NtDelayExecution` on Win32, `dup`/`nanosleep` on non-Windows).
- Concurrency primitives: pthread mutex/cond, spinlocks, atomics.

**Integration role**
- Sits between app-facing DXGI Present semantics and Vulkan queue submission/present operations.
- Coordinates with queue timeline tracing and, when enabled, profiling: `vkd3d_timestamp_profiler_mark_frame_boundary()` is called in present callback.
- Feeds frame statistics and latency wait handles back to app behavior (`GetLastPresentCount`, `GetFrameStatistics`, frame-latency event).

**Risks and edge cases**
- High concurrency complexity across main thread, submit callback thread, and wait thread; correctness relies on careful lock/atomic ordering.
- Swapchain recreation races are mitigated, but many failure paths fallback to “render-to-nothing”; behavior is robust but may hide recurring platform issues.
- Large feature matrix (present_wait1/wait2, present_timing, maintenance1, NV low latency, AMD anti-lag) can lead to subtle platform/driver-specific regressions.
- Frame pacing heuristics are intentionally heuristic; comments acknowledge imperfect cases (fractional timing, VRR uncertainty, driver quirks).
- Some API surfaces are stubs (`SetPresentRegion`, `SetGammaControl`) and may surprise callers expecting full DXGI parity.

**Study notes**
- Read flow in order: `Present()` -> request ring write -> callback -> `present_iteration()` -> wait worker signaling.
- Track which timeline each semaphore/fence represents: `vk_complete_semaphore` (present completion timeline), `vk_internal_blit_semaphore` (internal blit ordering), acquire/release semaphores per swapchain image.
- Pay attention to “present ID vs present count” distinction; wait thread correlates IDs to counts for timing/statistics.
- Timing code is easiest to reason about with three states: capability detection, target-time construction, feedback/correlation from past presentation polling.

---

## `sources/gaming/vkd3d-proton/libs/vkd3d/timestamp_profiler.c`

**Purpose**
- Optional asynchronous GPU timestamp/pipeline-statistics profiler for vkd3d workloads.
- Collects per-PSO execution totals (time and invocation counters) and periodically flushes CSV output.

**Important symbols and configuration**
- Core object: `struct vkd3d_timestamp_profiler`.
- Work unit: `struct vkd3d_timestamp_profiler_submitted_work` carrying timestamp index, PSO index, pipeline type, dispatch count.
- Aggregation bucket: `struct vkd3d_timestamp_profiler_pso_state` with hashes + counters (`total_ticks`, invocations, dispatch count).
- Init gate and output path controlled by env var:
- `VKD3D_TIMESTAMP_PROFILE`
- Thread model:
- Producer side records begin/end timestamps and pipeline-stat queries per command list (`mark_pre_command`, `flush_active_state`, `submit_command_list`).
- Consumer thread (`vkd3d_timestamp_profiler_thread`) polls query results, accumulates stats, recycles indices, and flushes every ~5s.
- CSV header includes internal swapchain frame count row (`INTERNAL,SWAPCHAIN,...`) using `frame_count`.

**Dependencies**
- Vulkan query pools:
- `VK_QUERY_TYPE_TIMESTAMP`
- `VK_QUERY_TYPE_PIPELINE_STATISTICS` for compute, graphics, mesh (if supported)
- D3D12 internal structures (`d3d12_command_list`, `d3d12_pipeline_state`, pipeline cache compatibility hashes).
- pthreads + atomics for producer/consumer synchronization and index refcounting.

**Integration role**
- Hooks into command-list lifecycle to mark and submit profiling work.
- Integrates with swapchain/present path via `vkd3d_timestamp_profiler_mark_frame_boundary()` to count frames for output correlation.
- Produces stable, append-safe output via temp-file write + rename.

**Risks and edge cases**
- Very large pre-allocation (`NUM_IN_FLIGHT_TIMESTAMPS = 256*1024`) implies significant memory/query-pool footprint.
- Resolve thread busy-waits with 10ms sleep loops when queries are not ready; may add latency/noise in heavily loaded scenarios.
- Current compile-time behavior effectively profiles compute only (`#if 1` early return for non-compute in `mark_pre_command`), so graphics timing may be intentionally incomplete.
- Synchronization correctness depends on timestamp index refcounts and ring-progress conditions; mistakes here would leak indices or stall submissions.

**Study notes**
- Follow one timestamp index lifecycle: allocate -> begin query/timestamp -> end query/timestamp -> enqueue work -> async resolve/reset -> decref -> return to vacant pool.
- Distinguish two locking domains: `alloc_lock` for index pool, `pso_lock` for statistical aggregation metadata.
- Output semantics are cumulative between flushes and reset afterward, so CSV rows represent interval snapshots, not lifetime totals.

