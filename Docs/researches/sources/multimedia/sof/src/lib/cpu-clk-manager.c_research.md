# Research: sources/multimedia/sof/src/lib/cpu-clk-manager.c

Source group: `group-025908-39512e7b7ab7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/lib/CMakeLists.txt`
- **Purpose:** Build-time composition of `src/lib` sources based on Kconfig and environment (library mode vs Zephyr).
- **Important symbols/configuration:** `CONFIG_LIBRARY`, `CONFIG_HAVE_AGENT`, `CONFIG_AMS`, `CONFIG_KCPS_DYNAMIC_CLOCK_CONTROL`, `CONFIG_SOF_ZEPHYR_NO_SOF_CLOCK`; `common_files` (`notifier.c`, `dma.c`, `dai.c`, `objpool.c`).
- **Dependencies:** CMake helpers `add_local_sources()` and `is_zephyr()`.
- **Integration role:** Central switchboard deciding which runtime subsystems (agent/AMS/clock manager) are compiled into `sof`.
- **Risks:** Feature silently missing if config is off; in `CONFIG_LIBRARY` branch it returns early and bypasses later conditional additions.
- **Study notes:** Verify effective config matrix per platform; `clk.c` is Zephyr-only here unless explicitly disabled.

## `sources/multimedia/sof/src/lib/agent.c`
- **Purpose:** System Agent watchdog-like monitor that detects scheduling drift via cycle deltas and can warn/panic.
- **Important symbols/configuration:** `validate()`, `sa_init()`, `sa_exit()`; thresholds `warn_timeout` (~5%) and `panic_timeout` (~100%); `CONFIG_AGENT_PANIC_ON_DELAY`, `CONFIG_PERFORMANCE_COUNTERS`.
- **Dependencies:** low-latency scheduler (`schedule_task_init_ll`, `schedule_task`), cycle/time (`sof_cycle_get_64`, `k_us_to_cyc_ceil64`), panic path (`sof_panic`), tracing/perf counters.
- **Integration role:** Periodic health checker attached to global `struct sof` (`sof->sa`), used to detect firmware stalls/drift early.
- **Risks:** No alloc-null check after `rzalloc`; panic path can hard-stop system if thresholds are mis-tuned; warning logs may be noisy under heavy load.
- **Study notes:** Inspect `struct sa` definition and callers of `sa_init()` to confirm lifecycle and panic-count usage.

## `sources/multimedia/sof/src/lib/alloc.c`
- **Purpose:** Minimal allocator shim mapping SOF alloc APIs to libc/Zephyr primitives for this build target.
- **Important symbols/configuration:** `rmalloc/rzalloc/rballoc_align/rfree`, `sof_heap_alloc/sof_heap_free`; `CONFIG_DEBUG_MEMORY_USAGE_SCAN`.
- **Dependencies:** standard `malloc/calloc/free/aligned_alloc`.
- **Integration role:** Compatibility layer so higher SOF code can keep using SOF allocation API names.
- **Risks:** Flags/alignment semantics mostly ignored (`sof_heap_alloc` ignores alignment); PM/context/heap introspection functions are stubs.
- **Study notes:** This file appears host/simplified-port oriented; compare with platform-specific allocator backends for real behavior.

## `sources/multimedia/sof/src/lib/ams.c`
- **Purpose:** Async Message Service for inter-module and cross-core message routing with UUID→message-type mapping.
- **Important symbols/configuration:** `ams_get_message_type_id`, producer/consumer register/unregister APIs, `ams_send*`, `process_incoming_message`, `ams_init`; tables sized by `AMS_SERVICE_UUID_TABLE_SIZE` and `AMS_ROUTING_TABLE_SIZE`; `CONFIG_SMP`.
- **Dependencies:** coherent shared-memory helpers, IDC (`idc_send_msg`), scheduler tasking, core ID/topology, safe copy helpers.
- **Integration role:** Shared service (`arch_ams_get`) used by modules to publish/subscribe typed messages, including cross-core forwarding through slots.
- **Risks:** Table exhaustion returns `-EINVAL`; lock release/reacquire around callbacks requires callbacks not mutating routing table; slot bookkeeping (`slot_uses/slot_done`) correctness is critical under SMP.
- **Study notes:** Validate concurrency invariants for slot reuse and forwarding de-dup; confirm initialization order with `ams_ctx_get()` and primary-core shared context setup.

## `sources/multimedia/sof/src/lib/clk.c`
- **Purpose:** Common clock-frequency utilities (query/set/low-power mode/ticks-per-sample).
- **Important symbols/configuration:** `clock_get_freq`, `clock_set_freq`, `clock_low_power_mode`, `clock_ticks_per_sample`, `clock_get_nearest_freq_idx`; shared `clk_lock`.
- **Dependencies:** platform clock table (`clocks_get`, `struct clock_info`), optional platform `set_freq` and `low_power_mode` callbacks, spinlock.
- **Integration role:** Used by runtime components to convert performance intent into platform clock indices and timing calculations.
- **Risks:** No explicit bounds check on `clock` index in this file; `clock_set_freq` picks nearest higher-or-max frequency, not nearest absolute.
- **Study notes:** Check platform clock tables for ordering assumptions and whether all consumers hold compatible locking discipline.

## `sources/multimedia/sof/src/lib/cpu-clk-manager.c`
- **Purpose:** Dynamic CPU clock manager driven by per-core KCPS budget aggregation.
- **Important symbols/configuration:** `core_kcps_adjust`, `core_kcps_get`, `kcps_budget_init`, `request_freq_change`, `max_core_consumption`; `CLK_MAX_CPU_HZ`, `CONFIG_CORE_COUNT`.
- **Dependencies:** clock API (`clock_get_freq`, `clock_set_freq`, `clocks_get`), spinlock protection over shared `kcps_data`.
- **Integration role:** Converts workload deltas into a global max budget and applies frequency updates on all cores.
- **Risks:** `request_freq_change` loop/indexing relies on freq table shape; potential out-of-range behavior if requested freq exceeds all entries; negative deltas could underflow consumption if not validated by callers.
- **Study notes:** Audit `struct clock_info.freqs` ordering and clamp logic in `request_freq_change()`.

## `sources/multimedia/sof/src/lib/dai.c`
- **Purpose:** DAI discovery/lifecycle and DAI grouping utilities, with separate paths for Zephyr native drivers vs legacy SOF drivers.
- **Important symbols/configuration:** group APIs (`dai_group_get/put`), `dai_get/dai_put`; `CONFIG_ZEPHYR_NATIVE_DRIVERS` and many `CONFIG_DAI_*` DT-driven lists.
- **Dependencies:** Zephyr device model (`DEVICE_DT_GET`, `dai_config_get`, `dai_probe/remove`) or legacy SOF DAI registry/probe/remove; per-core state and locks.
- **Integration role:** Entry point for IPC/topology flows to acquire and release DAI endpoints and set DMA capability metadata.
- **Risks:** Per-core static `groups[]` can grow without explicit teardown; mapping from SOF DAI type to Zephyr type can fail for unsupported types; mixed ownership rules differ significantly between Zephyr and legacy paths.
- **Study notes:** Track callers in IPC handlers/platform files to confirm consistent `DAI_CREAT` usage and release symmetry.

## `sources/multimedia/sof/src/lib/dma.c`
- **Purpose:** DMA controller selection/refcounting and buffer helper utilities (SG allocation, DMA-stream copy helpers with channel-remap handling).
- **Important symbols/configuration:** `sof_dma_get/put` (Zephyr) or `dma_get/put` (legacy), `dma_sg_alloc/free`, `dma_buffer_copy_from/to`, `stream_copy_from_no_consume`; `CONFIG_ZEPHYR_NATIVE_DRIVERS`, `CONFIG_INTEL_ADSP_MIC_PRIVACY`.
- **Dependencies:** DMA registry (`dma_info_get`), locks/atomics, cache ops, audio stream/buffer/component APIs, optional mic privacy manager.
- **Integration role:** Shared infrastructure for gateways/copier/audio paths to obtain DMA engines and move/process audio safely.
- **Risks:** Controller choice is heuristic (least users), not channel-availability aware beyond simple checks; copy helpers rely on delicate frame/sample math around Host DMA alignment constraints; callback `process` must honor sizes.
- **Study notes:** Verify gateway-specific assumptions in remap workaround comments and inspect `dma_probe_legacy`/driver-specific channel allocation behavior.

## `sources/multimedia/sof/src/lib/lib.c`
- **Purpose:** Basic libc-like primitives for builds without external libc, plus secure wrappers and string helpers.
- **Important symbols/configuration:** custom `memcpy/memset/memcmp` under `!CONFIG_LIBRARY && !__ZEPHYR__ && !CC_USE_LIBC`; always-available `memcpy_s`, `memset_s`, `rstrlen`, `rstrcmp`; vector aliases `__vec_memcpy/__vec_memset`.
- **Dependencies:** architecture hooks `arch_memcpy`, `arch_memcpy_s`, `arch_memset_s`.
- **Integration role:** Provides foundational memory/string routines across firmware where standard libc is unavailable or unsuitable.
- **Risks:** Conditional compilation can change which implementation is active; custom `memset` optimization assumptions may be architecture-sensitive.
- **Study notes:** Confirm ABI expectations for compiler-builtins and whether any platform overrides these symbols.

## `sources/multimedia/sof/src/lib/notifier.c`
- **Purpose:** Intra-core and inter-core event notification framework with callback registration and optional aggregation.
- **Important symbols/configuration:** `notifier_register/unregister/unregister_all`, `notifier_event`, `notifier_notify_remote`, `init_system_notify`; `NOTIFIER_FLAG_AGGREGATE`, `NOTIFIER_ID_*`.
- **Dependencies:** per-core shared `notify_data_shared`, list management, spinlocks, IDC messaging, cache writeback/invalidate.
- **Integration role:** Decouples event producers/consumers (e.g., frequency/power/system events) and forwards payloads across cores.
- **Risks:** Remote payload must live in heap/shared-safe lifetime (explicitly noted); callbacks execute during notify iteration and can affect timing/reentrancy; aggregate mode coalesces registrations by incrementing counter on first node only.
- **Study notes:** Review notify ID taxonomy and producer/consumer ownership rules for `caller`/`receiver` filtering semantics.

## `sources/multimedia/sof/src/lib/objpool.c`
- **Purpose:** Power-of-two growing object pool allocator with bitmap slot tracking, optional heap or vregion backing.
- **Important symbols/configuration:** `objpool_alloc/free/prune/iterate`, internal `objpool_add`; `OBJPOOL_BITS` limit from `uint32_t mask`; `head->flags`, `head->heap`, `head->vreg`.
- **Dependencies:** SOF heap APIs, vregion allocation APIs, list and bit helpers (`BIT`, `MASK`, `ffs`).
- **Integration role:** Efficient fixed-size object reuse for hot paths that benefit from low-fragmentation allocations.
- **Risks:** Max 32 objects per subpool due to mask width; strict size/flags consistency per head; no internal locking (caller must provide synchronization if shared).
- **Study notes:** Check users for thread-safety expectations and whether `objpool_prune()` is called on teardown paths to avoid leaks.

