# Research: sources/multimedia/sof/zephyr/include/sof/lib/pm_runtime.h

Source group: `group-026234-3096cde98513`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/zephyr/include/sof/lib/cpu.h`
- Purpose: Zephyr-side CPU/core abstraction for SOF, especially primary-core identity and multicore helpers.
- Important symbols/config: `PLATFORM_PRIMARY_CORE_ID` (`0`), `CONFIG_MULTICORE && CONFIG_SMP` fast-path, `CONFIG_PM` hooks (`cpu_notify_state_entry/exit`).
- Dependencies: `zephyr/arch/arch_inlines.h` (`arch_proc_id()`), optional `zephyr/pm/pm.h`.
- Integration role: Keeps higher SOF code portable by providing one API that becomes real multicore control on SMP targets and no-op/single-core constants otherwise.
- Risks: Single-core stubs always return success/true (`cpu_is_me`, `cpu_enable_core`, etc.), which can mask logic bugs in code that expects real enforcement.
- Study notes: Check implementation units for `cpu_enable_core`, `cpu_power_down_core`, and restore/prepare flows to understand power-state sequencing.

## `sources/multimedia/sof/zephyr/include/sof/lib/dai.h`
- Purpose: Small compatibility switch selecting DAI backend header.
- Important symbols/config: `CONFIG_ZEPHYR_NATIVE_DRIVERS` selects `dai-zephyr.h`; else `dai-legacy.h`.
- Dependencies: whichever backend header is selected.
- Integration role: Central include point so call sites stay stable while migration from legacy to native drivers proceeds.
- Risks: Build-time behavior drift between legacy/native backends can be subtle.
- Study notes: Compare API/semantic differences in `dai-zephyr.h` vs `dai-legacy.h` when debugging DAI behavior changes.

## `sources/multimedia/sof/zephyr/include/sof/lib/dma-legacy.h`
- Purpose: Legacy SOF DMA API wrapper and helper utilities for non-native-driver path.
- Important symbols/config: compatibility aliases (`DMA_DIR_* -> SOF_DMA_DIR_*`), `struct dma_ops` vtable, `dma_*_legacy()` inlines, register helpers (`dma_reg_*`, `dma_chan_reg_*`), copier APIs (`dma_copy_from_host/to_host*`).
- Dependencies: types from `dma.h` (`struct dma`, `dma_chan_data`, `dma_sg_config`, `dma_copy`), MMIO helpers from `io.h`.
- Integration role: Adapts platform DMA implementations via function pointers while exposing old SOF call patterns during Zephyr transition.
- Risks: Many wrappers assume non-null `dma->ops` after initial checks; incomplete ops tables can crash at runtime. Macro access to `plat_data` can hide invalid base/chan math.
- Study notes: Validate platform `dma_ops` completeness and channel lifecycle ordering (`get -> config -> start -> stop -> put`) when tracing transfer bugs.

## `sources/multimedia/sof/zephyr/include/sof/lib/dma.h`
- Purpose: Core SOF DMA type/flag definitions and cross-path glue for legacy and Zephyr-native DMA.
- Important symbols/config: direction/cap/dev bitmasks (`SOF_DMA_DIR_*`, `SOF_DMA_CAP_*`, `SOF_DMA_DEV_*`), `struct dma_sg_config`, `struct dma_plat_data`, `struct dma(_chan_data)`, conditional include of `sof_dma.h` vs `dma-legacy.h`, scheduler gating via `CONFIG_SCHEDULE_DMA_*`.
- Dependencies: RTOS primitives (`atomic`, `spinlock`, alloc), Zephyr DMA/device headers, SOF memory/IO.
- Integration role: Shared contract used by IPC/host/audio paths and DMA resource description; key bridge layer while APIs migrate.
- Risks: Namespace overlap with Zephyr `dma.h` is explicitly acknowledged; confusion between SOF and Zephyr symbols is a real maintenance hazard.
- Study notes: Follow `dmac_init()` and `dma_info_get()` users to understand runtime DMA inventory and how capabilities map to pipeline/device routing.

## `sources/multimedia/sof/zephyr/include/sof/lib/io.h`
- Purpose: MMIO accessor abstraction for Zephyr SOF builds.
- Important symbols/config: `CONFIG_LIBRARY` switches all accessors to no-op/zero stubs; otherwise inline wrappers over `sys_read*/sys_write*`; includes 64-bit read fallback for non-`CONFIG_64BIT`.
- Dependencies: `zephyr/arch/cpu.h` for system MMIO helpers.
- Integration role: Single MMIO touchpoint used by subsystems like DMA register helpers.
- Risks: `CONFIG_LIBRARY` mode can silently suppress hardware interactions, suitable for specific build contexts but dangerous if assumed functional.
- Study notes: Confirm which build targets set `CONFIG_LIBRARY`; it materially changes runtime behavior.

## `sources/multimedia/sof/zephyr/include/sof/lib/memory.h`
- Purpose: Memory-layer glue plus optional debug instrumentation for cold/hot path discipline.
- Important symbols/config: includes `platform/lib/memory.h`; defines `__cold`, `__cold_rodata` fallbacks; `CONFIG_COLD_STORE_EXECUTE_DEBUG` enables `assert_can_be_cold()` and debug hooks.
- Dependencies: optional `rtos/panic.h`, `k_is_user_context()`, optional Zephyr LL scheduler probe (`ll_sch_is_current`).
- Integration role: Keeps common attributes/debug APIs available in Zephyr port with minimal call-site changes.
- Risks: Debug assertions only active with config flag; without it, misuse of cold paths in low-latency contexts is unchecked.
- Study notes: Track where `assert_can_be_cold()` is used to identify latency-sensitive code boundaries.

## `sources/multimedia/sof/zephyr/include/sof/lib/mm_heap.h`
- Purpose: Placeholder compatibility header.
- Important symbols/config: none; explicitly “no-op on Zephyr”.
- Dependencies: none.
- Integration role: Preserves include compatibility for code expecting `mm_heap.h`.
- Risks: Assumptions about heap APIs existing here are invalid on Zephyr.
- Study notes: Real heap logic for this port is elsewhere (e.g., region/vmh APIs).

## `sources/multimedia/sof/zephyr/include/sof/lib/pm_runtime.h`
- Purpose: Deprecated SOF PM-runtime compatibility interface mapped for Zephyr builds.
- Important symbols/config: `enum pm_runtime_context` currently only `PM_RUNTIME_DSP`; async prototypes (`pm_runtime_get/put/enable/disable/is_active`); sync/init helpers mostly empty inlines; optional residency stubs under `CONFIG_DSP_RESIDENCY_COUNTERS`.
- Dependencies: `rtos/sof.h`, `stdint.h`, `bool` usage via included headers.
- Integration role: Allows legacy SOF call sites to compile while encouraging migration to native Zephyr PM APIs.
- Risks: Multiple no-op inline functions can create false confidence that PM transitions are being performed.
- Study notes: Identify actual implementations of non-inline prototypes to determine effective PM behavior per platform.

## `sources/multimedia/sof/zephyr/include/sof/lib/regions_mm.h`
- Purpose: Virtual-memory-heap (VMH) region and allocator interface for Zephyr ADSP memory management.
- Important symbols/config: region attributes (`VIRTUAL_REGION_*_ATTR`), allocator sizing constants (`MAX_MEMORY_ALLOCATORS_COUNT`, `DEFAULT_CONFIG_ALOCATORS_COUNT`), `vmh_heap_config`/bundle descriptors, allocation/free APIs, optional stats via `CONFIG_SYS_MEM_BLOCKS_RUNTIME_STATS`.
- Dependencies: ADSP memory headers, IPC topology (capability defs), Zephyr system MM and mem_blocks, SOF list/alloc.
- Integration role: Defines configurable block-bundle heap setup and VM-region-backed allocation APIs likely used by management/runtime memory subsystems.
- Risks: API explicitly not re-entry safe; concurrent heap operations can corrupt state. Config must respect page-alignment constraints to avoid overlap.
- Study notes: Validate heap config generation (`vmh_get_default_heap_config`) against real region sizes and page size (`CONFIG_MM_DRV_PAGE_SIZE`).

## `sources/multimedia/sof/zephyr/include/sof/lib/sof_dma.h`
- Purpose: SOF-specific Zephyr syscall-facing DMA wrapper API, avoiding filename conflict with autogenerated `syscalls/dma.h`.
- Important symbols/config: syscall declarations for controller/channel lifecycle (`sof_dma_get/put`, request/release channel, config/start/stop/status/reload/suspend/resume); `z_impl_*` inline implementations delegate to Zephyr DMA API on `dma->z_dev`; `CONFIG_SOF_USERSPACE_INTERFACE_DMA` controls use of autogenerated syscall wrappers vs manual inline passthrough.
- Dependencies: Zephyr syscall mechanism, Zephyr DMA driver API, `struct sof_dma` (from `dma.h` include chain).
- Integration role: Bridge between SOF abstractions and Zephyr DMA runtime with optional userspace exposure.
- Risks: Conditional syscall plumbing adds two call paths; mismatch in config or generated headers can break userspace builds. `sof_dma_reload` hardcodes source/dest params to zero in wrapper.
- Study notes: Check where `z_impl_sof_dma_get/put` are defined and how DMAC selection policy is implemented.

## `sources/multimedia/sof/zephyr/include/sof/lib/vpage.h`
- Purpose: Public API for virtual page allocation/free.
- Important symbols/config: `vpage_alloc(unsigned int pages)`, `vpage_free(void *ptr)`, C++ guards.
- Dependencies: `zephyr/kernel.h`, `stdint.h`.
- Integration role: Lightweight allocator interface for contiguous virtual page mappings, likely used by subsystems needing dynamic mapped regions.
- Risks: Contract is intentionally minimal; caller responsibilities (alignment/lifetime/thread-safety) are not documented here.
- Study notes: Locate implementation to confirm page size assumptions (“usually 4kB”) and failure/fragmentation behavior.

