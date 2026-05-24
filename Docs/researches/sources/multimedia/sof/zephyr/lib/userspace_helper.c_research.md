# Research: sources/multimedia/sof/zephyr/lib/userspace_helper.c

Source group: `group-026236-6ec27823b934`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/zephyr/lib/alloc.c`

- **Purpose**: Central SOF allocator shim on Zephyr; routes `rmalloc/rballoc/rzalloc/rfree` across main heap, optional shared userspace heap, optional L3 heap, and optional virtual heap.
- **Important symbols/config**: `sof_heap`, `shared_buffer_heap`, `l3_heap`, `virtual_buffers_heap`; feature gates include `CONFIG_SOF_USERSPACE_USE_SHARED_HEAP`, `CONFIG_L3_HEAP`, `CONFIG_VIRTUAL_HEAP`, `CONFIG_SOF_ZEPHYR_HEAP_CACHED`, `CONFIG_MM_DRV`.
- **Key behaviors**:
  - Heap memory placement is platform-conditional (`CONFIG_IMX`, `CONFIG_ACE`, `CONFIG_SOC_FAMILY_MTK`, etc.).
  - Cached/uncached pointer conversion is explicit (`sys_cache_cached_ptr_get`, `sys_cache_uncached_ptr_get`).
  - `rfree()` detects source heap via address-range checks (`is_heap_pointer`, `is_virtual_heap_pointer`).
  - L3 path restricts alloc/free to primary core.
- **Dependencies**: Zephyr `k_heap/sys_heap`, SOF cache/trace/memory APIs, IMR/MMU helpers (`ace_imr_*`, `arch_mem_map`), virtual heap backend (`vmh_*`, `adsp_add_virtual_memory_region`).
- **Integration role**: Foundational memory API used by runtime, modules, and userspace helpers; also initializes heaps in `SYS_INIT(heap_init, PRE_KERNEL_1, ...)`.
- **Risks**:
  - Config-sensitive behavior can silently change allocation backend.
  - `rbrealloc_align()` explicitly does not free on `bytes==0` (TODO left).
  - Pointer-range detection errors would misroute frees.
  - L3 and virtual heap paths rely on platform MM setup correctness.
- **Study notes**: Trace call graph from `sof_heap_alloc()` callers; verify coherence assumptions when mixing cached/uncached and metadata alignment.

---

## `sources/multimedia/sof/zephyr/lib/clk.c`

- **Purpose**: Initializes SOF CPU clock descriptors and frequency switch callback for Zephyr clock-control backend.
- **Important symbols/config**: `platform_clocks_info[NUM_CLOCKS]`, `select_cpu_freq()`, `platform_clock_init()`, `NUM_CPU_FREQ`, `CPU_DEFAULT_IDX`, `CPU_LOWEST_FREQ_IDX`.
- **Dependencies**: Zephyr `clock_control_set_rate()` on `DT_NODELABEL(clkctl)`; SOF notifier/clock data structures.
- **Integration role**: Populates `sof->clocks` per core, wiring notifier IDs/masks so power/perf logic can request clock transitions.
- **Risks**:
  - Assumes first `CONFIG_CORE_COUNT` clock entries are CPU clocks.
  - Single `select_cpu_freq` implementation may be insufficient for non-uniform per-core/per-domain clock trees.
- **Study notes**: Confirm platform DTS exposes `clkctl`; check notifier consumers for expected `notification_mask` semantics.

---

## `sources/multimedia/sof/zephyr/lib/cpu.c`

- **Purpose**: Zephyr-backed CPU core bring-up/shutdown and PM transition hooks, including D3 entry/exit handling.
- **Important symbols/config**: `cpu_enable_core`, `cpu_disable_core`, `cpu_notify_state_entry/exit`; gated by `CONFIG_MULTICORE && CONFIG_SMP`, `CONFIG_ZEPHYR_NATIVE_DRIVERS`, `CONFIG_PM`, `CONFIG_ADSP_IMR_CONTEXT_SAVE`.
- **Key behaviors**:
  - Secondary cores started/resumed via `k_smp_cpu_start`/`k_smp_cpu_resume`.
  - D3 path can allocate IMR storage (`global_imr_ram_storage`) and suspend/resume DAIs by iterating IPC component list.
  - Mic privacy state synchronization is handled on resume when enabled.
- **Dependencies**: Zephyr SMP/PM APIs, SOF IPC/component/module abstractions, DAI APIs, mic privacy manager, ADSP TLB/MM driver APIs.
- **Integration role**: Connects SOF audio lifecycle with Zephyr PM state transitions; owns core-mask state and shutdown wait logic.
- **Risks**:
  - Complex suspend/resume sequencing around DAI and mic privacy can regress audio restore.
  - Timeout-based secondary-core disable may leave partially transitioned state.
  - Several TODO stubs (`cpu_power_down_core`, d0ix prep/restore) indicate incomplete coverage.
- **Study notes**: Validate PM state assumptions (`pm_state_next_get`) across first boot vs resume; audit race windows around IPC list iteration during transitions.

---

## `sources/multimedia/sof/zephyr/lib/dma.c`

- **Purpose**: Declares platform DMA controller inventory and initializes DMA lock state for SOF.
- **Important symbols/config**: Global `dma[]` table (DT/SoC-conditional entries), `lib_dma`, `dmac_init()`.
- **Dependencies**: Devicetree (`DT_NODELABEL(...)`, `DT_PROP(..., dma_channels)`), SOF DMA capability enums, Zephyr devices/spinlocks.
- **Integration role**: `sof->dma_info` source of truth for DMA selection by higher layers (host, SSP, DMIC, HDA, ALH, SAI, ACP).
- **Risks**:
  - Heavy compile-time variability; wrong DTS status/properties can silently remove needed engines.
  - Hardcoded channel counts on some SoCs may drift from hardware/DTS reality.
- **Study notes**: Cross-check each enabled SoC’s DTS nodes and `dma_channels`; ensure `period_count` choices match driver IRQ cadence expectations.

---

## `sources/multimedia/sof/zephyr/lib/fast-get.c`

- **Purpose**: Fast path for exposing constant DRAM data to modules/threads with refcounted SRAM/virtual copies plus userspace domain grants.
- **Important symbols/config**: `fast_get()`, `fast_put()`, `sof_fast_get_entry`, `FAST_GET_MAX_COPY_SIZE`, `CONFIG_USERSPACE`, `CONFIG_MM_DRV`.
- **Key behaviors**:
  - Small data may be copied into per-vregion interim memory.
  - Large data may be shared and tracked by DRAM pointer key.
  - Userspace access is granted/revoked via dynamic mem-domain partitions.
- **Dependencies**: SOF objpool, vregion allocator, heap allocators, Zephyr mem-domain APIs, cache maintenance.
- **Integration role**: Bridges module allocation context (`mod_alloc_ctx`) with safe, reusable data access across privilege boundaries.
- **Risks**:
  - Partition add/remove lifecycle depends on each thread calling `fast_put()`.
  - Entry matching by pointer/size assumptions can fail on misuse.
  - Lock scope includes allocation/copy paths; potential contention hotspot.
- **Study notes**: Verify caller discipline (balanced get/put, correct `mdom` on put); inspect objpool limits and failure behavior under load.

---

## `sources/multimedia/sof/zephyr/lib/pm_runtime.c`

- **Purpose**: SOF runtime power-management policy hooks and lock-based enable/disable for D0i3 transitions.
- **Important symbols/config**: `pm_policy_next_state()` (when `CONFIG_PM_POLICY_CUSTOM`), `pm_runtime_enable/disable/is_active`, `PM_STATE_RUNTIME_IDLE`, `PM_STATE_SOFT_OFF`.
- **Dependencies**: Zephyr PM policy/state APIs, SOF IPC state (`ipc_get()->task_mask`, host readiness check), SOF tracing.
- **Integration role**: Decides when runtime-idle is eligible and exposes simple SOF PM runtime API wrappers.
- **Risks**:
  - `pm_runtime_is_active(PM_RUNTIME_DSP)` returns lock state (management lock), not direct hardware power state.
  - Policy correctness depends on IPC/task readiness signals being comprehensive.
- **Study notes**: Confirm lock semantics expected by callers; test edge cases with secondary cores active and pending IPC work.

---

## `sources/multimedia/sof/zephyr/lib/regions_mm.c`

- **Purpose**: Virtual-memory heap (`vmh_*`) built on Zephyr MM driver + `sys_mem_blocks`, with optional contiguous allocation mode and page map/unmap management.
- **Important symbols/config**: `struct vmh_heap`, `vmh_init_heap`, `vmh_alloc/free`, `vmh_map_region/vmh_unmap_region`, `allocation_sizes` bitarrays, `CONFIG_MM_DRV`.
- **Key behaviors**:
  - Heap is split into allocator “bundles” by block size.
  - Separate bitarray tracks contiguous allocation extents for correct free sizing.
  - Mapping/unmapping attempts to avoid touching pages shared by neighboring allocations.
- **Dependencies**: `sys_mm_drv_*`, `sys_mem_blocks_*`, `sys_bitarray_*`, SOF allocators/cache APIs.
- **Integration role**: Backend for virtual heap mode used by main allocator and userspace sharing.
- **Risks**:
  - Complex metadata bookkeeping (dual bitarrays) is correctness-critical.
  - Failure cleanup is multi-stage and easy to regress.
  - Mapping-boundary logic is subtle for sub-page blocks and mixed allocation patterns.
- **Study notes**: Add/inspect stress tests for allocate/free interleavings across block classes; verify no stale mappings and no bitarray drift.

---

## `sources/multimedia/sof/zephyr/lib/userspace_helper.c`

- **Purpose**: Helper utilities for Zephyr userspace threads: module driver heap, stack allocation, memory-domain partition attachment, and device access grants.
- **Important symbols/config**: `module_driver_heap_init/remove`, `user_stack_allocate/free`, `user_memory_attach_common_partition`, `user_access_to_mailbox`, `user_grant_dai_access_all`, `user_grant_dma_access_all`; gated by `CONFIG_USERSPACE`, `CONFIG_SOF_USERSPACE_LL`.
- **Dependencies**: Zephyr app memory partitions/domains/threads, SOF mailbox/DMA/DAI discovery APIs, SOF allocators.
- **Integration role**: Centralizes privilege plumbing for user-mode modules and low-latency userspace execution.
- **Risks**:
  - Partition alignment assumptions rely on mailbox constants matching MMU page size (enforced with `BUILD_ASSERT`).
  - Missing grants can manifest as runtime permission faults hard to diagnose.
- **Study notes**: Trace where each helper is called during module/thread bring-up; verify symmetric teardown for heaps/stacks/domains.

---

## `sources/multimedia/sof/zephyr/lib/vpage.c`

- **Purpose**: Simple virtual page allocator over a dedicated virtual region, mapping/unmapping physical pages on demand.
- **Important symbols/config**: `vpage_alloc/free`, `vpage_ctx`, `valloc_elem`, `VPAGE_MAX_ALLOCS`, `vpage_init()` `SYS_INIT(POST_KERNEL,1)`.
- **Key behaviors**:
  - Uses `sys_mem_blocks_alloc_contiguous` for virtual page runs.
  - Tracks allocation metadata in `velems[]` to recover size at free time.
  - Creates region after virtual heap region using remaining L2 SRAM window.
- **Dependencies**: Zephyr MM driver (`sys_mm_drv_*`), ADSP virtual region setup (`adsp_add_virtual_memory_region`, `adsp_mm_get_unused_l2_start_aligned`), SOF alloc.
- **Integration role**: Lower-level allocator consumed by `vregion` for pipeline/module virtual regions.
- **Risks**:
  - Allocation metadata index handling is fragile; dense-element move logic must remain correct.
  - Hard failure paths call `k_panic()` during init.
  - Region-size math depends on platform SRAM layout constants.
- **Study notes**: Re-check `num_elems_in_use` indexing and swap-on-free edge cases; validate with randomized alloc/free tests.

---

## `sources/multimedia/sof/zephyr/lib/vregion.c`

- **Purpose**: Higher-level virtual region allocator combining an interim `k_heap` and a lifetime linear allocator inside pages from `vpage`.
- **Important symbols/config**: `vregion_create/get/put`, `vregion_alloc_align/free`, `vregion_alloc_coherent*`, `struct vregion`, `VREGION_MEM_TYPE_INTERIM/LIFETIME`.
- **Key behaviors**:
  - Region split into page-aligned interim/lifetime partitions.
  - Lifetime allocations are bump-pointer only (free is accounting-only).
  - Coherent alloc APIs invalidate cache and return uncached alias.
- **Dependencies**: `vpage_alloc/free`, Zephyr `k_heap`, SOF cache helpers, mutexes.
- **Integration role**: Per-pipeline/per-module contiguous virtual memory container with mixed lifetime policies.
- **Risks**:
  - Lifetime heap never reclaims space until region destruction.
  - Pointer-range based free classification can mis-handle corrupted pointers.
  - Coherent/non-coherent alias handling requires strict caller discipline.
- **Study notes**: Evaluate fragmentation/size planning at pipeline creation; inspect users of `use_count` to ensure proper `get/put` balancing.

