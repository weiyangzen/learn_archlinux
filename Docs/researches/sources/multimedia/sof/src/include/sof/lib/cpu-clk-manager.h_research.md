# Research: sources/multimedia/sof/src/include/sof/lib/cpu-clk-manager.h

Source group: `group-025896-d3871f0327cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/sof/lib/agent.h`
- **Purpose:** Defines a simple system “agent” (`struct sa`) that monitors activity timing and can warn/panic on delay.
- **Important symbols/config:** `last_check`, `panic_timeout`, `warn_timeout`, `panic_cnt` (atomic refcount), `panic_on_delay`; `CONFIG_HAVE_AGENT` gates real API vs no-op stubs; `CONFIG_PERFORMANCE_COUNTERS` adds `perf_cnt_data`.
- **Dependencies:** `sof_get()` global context, RTOS atomics/tasks, optional perf counters.
- **Integration role:** Global health/scheduling guard service initialized with `sa_init()` and cleaned by `sa_exit()`.
- **Risks:** `sa_set_panic_on_delay()` comment says “enable panic only if no refs” while behavior is inverse to intuitive naming; misuse of refcount semantics can accidentally disable panic.
- **Study notes:** Verify callsites for balanced enable/disable pairs and confirm whether `panic_cnt==0` is intended “panic enabled” state.

### `sources/multimedia/sof/src/include/sof/lib/ams.h`
- **Purpose:** Core Async Message Service (AMS) interface for module-to-module async payload routing across cores.
- **Important symbols/config:** Message/slot constants (`AMS_*` sizes, invalid IDs, wildcards), `ams_message_payload`, routing/producer tables, UUID table, per-core slot bookkeeping (`slot_uses`, `slot_done`), `CONFIG_AMS` and `CONFIG_SMP` feature gating.
- **Dependencies:** RTOS tasking, coherent shared memory (`struct coherent`), topology module IDs, UUID utilities, global `sof_get()->ams_shared_ctx`.
- **Integration role:** Runtime registry + dispatcher for producers/consumers (`ams_register_*`, `ams_send`, `ams_send_mi`) with shared context for multicore processing.
- **Risks:** Fixed table sizes (16 routes/UUIDs) can saturate; dynamic `message_type_id` changes across runs; potential cache/coherency and race issues if shared context lock discipline is violated.
- **Study notes:** Trace implementations of registration conflict handling, slot ownership protocol, and cross-core callback execution context guarantees.

### `sources/multimedia/sof/src/include/sof/lib/ams_msg.h`
- **Purpose:** Defines AMS message UUID type and a predefined key-phrase-detected message UUID constant.
- **Important symbols/config:** `ams_uuid_t` (16-byte array), `AMS_KPD_MSG_UUID`.
- **Dependencies:** Requires standard integer types via includer context (header itself assumes `uint8_t` available).
- **Integration role:** Shared identifier source for producers/consumers agreeing on message schema.
- **Risks:** UUID constant-only header; no schema/version metadata for payload shape.
- **Study notes:** Locate where `AMS_KPD_MSG_UUID` is mapped to `message_type_id` and what payload contract accompanies it.

### `sources/multimedia/sof/src/include/sof/lib/cpu-clk-manager.h`
- **Purpose:** KCPS budgeting API to track per-core CPU cycle demand and adjust clocking.
- **Important symbols/config:** `struct kcps_budget_data` with `kcps_consumption[CONFIG_CORE_COUNT]` and spinlock; APIs `core_kcps_adjust`, `core_kcps_get`, `kcps_budget_init`.
- **Dependencies:** Core count config, spinlock, SOF runtime context.
- **Integration role:** Power/performance control surface used by modules to declare load deltas.
- **Risks:** Incorrect negative/positive delta balancing skews clock policy; lock contention possible on frequent adjustments.
- **Study notes:** Inspect clock-change backend and notifier interactions to understand latency and policy granularity.

### `sources/multimedia/sof/src/include/sof/lib/dai-legacy.h`
- **Purpose:** Full legacy SOF DAI abstraction: driver ops, runtime data, grouping, DMA config helpers, tracing wrappers.
- **Important symbols/config:** `struct dai_ops`, `struct dai_driver`, `struct dai_data`, `struct dai_group`, many inline wrappers (`dai_set_config`, `dai_trigger`, etc.), flags (`DAI_CREAT`, `DAI_FLAGS_IRQ_CB`), info selectors (`DAI_INFO_*`).
- **Dependencies:** Platform DAI defs, DMA, IPC topology/config, audio conversion, trace infra, memory/IO access.
- **Integration role:** Central interface between audio components and hardware DAI drivers in non-Zephyr/legacy path.
- **Risks:** Many optional callbacks but wrappers sometimes assume non-NULL ops (e.g., `set_config`, `trigger`); concurrency around `sref`/group trigger coordination is sensitive.
- **Study notes:** Compare driver implementations for required vs optional ops and confirm null-safety expectations per op.

### `sources/multimedia/sof/src/include/sof/lib/dai-zephyr.h`
- **Purpose:** Zephyr-oriented DAI abstraction aligned to Zephyr device/driver model.
- **Important symbols/config:** Simplified `struct dai` (has `const struct device *dev`), Zephyr-facing `dai_data`, group APIs, device enumeration APIs (`dai_get_device`, `dai_get_device_list`).
- **Dependencies:** Zephyr `device.h` and `drivers/dai.h`, SOF DMA/audio/IPC types, optional telemetry config.
- **Integration role:** Compatibility layer for SOF pipeline/runtime logic when DAI control is delegated to Zephyr drivers.
- **Risks:** Stubbed register accessors (`dai_write/read/update_bits`) are no-ops; code relying on MMIO-style behavior may silently fail if not fully ported.
- **Study notes:** Audit users of register helpers and verify all real hardware control paths use Zephyr DAI APIs.

### `sources/multimedia/sof/src/include/sof/lib/fast-get.h`
- **Purpose:** Conditional fast path API to map/copy DRAM-backed data into faster executable/access memory and release it.
- **Important symbols/config:** `fast_get`, `fast_put`; complex compile-time gating on `CONFIG_COLD_STORE_EXECUTE_DRAM`, `CONFIG_LLEXT_TYPE_*`, `LL_EXTENSION_BUILD`, `CONFIG_SOF_FULL_ZEPHYR_APPLICATION`.
- **Dependencies:** Allocation context (`mod_alloc_ctx`) and memory-domain handling (`k_mem_domain`).
- **Integration role:** Performance helper for DRAM execution/storage scenarios; otherwise degrades to pass-through/no-op behavior.
- **Risks:** Behavior differs drastically by build flags; callers may assume copied lifetime semantics when stub path just returns original pointer.
- **Study notes:** Confirm each target build profile’s macro evaluation and whether callers correctly pair `fast_get`/`fast_put`.

### `sources/multimedia/sof/src/include/sof/lib/mailbox.h`
- **Purpose:** Mailbox access helpers for DSP-host communication regions with cache maintenance.
- **Important symbols/config:** Region base/size macros (`MAILBOX_*`), read/write helpers for dspbox/hostbox/stream; `CONFIG_LIBRARY` alters hostbox write path; `CONFIG_IPC_MAJOR_4` forbids stream mailbox use.
- **Dependencies:** Platform mailbox layout, cache ops (`dcache_writeback/invalidate`), safe memcpy (`memcpy_s`), panic/assert infra.
- **Integration role:** Low-level transport buffer accessor used by IPC/control/status paths.
- **Risks:** Offset/size misuse can trigger asserts; IPC4 path hard-asserts on `mailbox_stream_write`; correctness depends on strict cache coherency discipline.
- **Study notes:** Verify all IPC4 code avoids stream mailbox and check bounds handling in callers before helper invocation.

### `sources/multimedia/sof/src/include/sof/lib/notifier.h`
- **Purpose:** Event notification bus for intra/inter-core subsystem callbacks.
- **Important symbols/config:** `enum notify_id` event taxonomy, target core masks, registration flags (`NOTIFIER_FLAG_AGGREGATE`), APIs for register/unregister/dispatch.
- **Dependencies:** Lists, spinlocks, CPU/core helpers, shared SOF notify data (`sof_get()->notify_data`).
- **Integration role:** Cross-cutting mechanism linking clock, DMA, DAI trigger, privacy state, and scheduler events.
- **Risks:** Callback lifecycle bugs (stale receiver pointers) and wildcard unregister misuse can remove unexpected listeners; cross-core cache/data-size handling is easy to get wrong.
- **Study notes:** Review callback storage struct and aggregation semantics to understand ordering/reentrancy guarantees.

### `sources/multimedia/sof/src/include/sof/lib/perf_cnt.h`
- **Purpose:** Macro-based lightweight performance counters for timing deltas, peak detection, and periodic averaging.
- **Important symbols/config:** `struct perf_cnt_data`; macros `perf_cnt_init/stamp/average`, `perf_tic/toc`; `CONFIG_PERFORMANCE_COUNTERS` gates active logic; Zephyr timing fallback logic.
- **Dependencies:** Timer/cycle APIs, trace macros, bit/mask macros from surrounding includes.
- **Integration role:** Instrumentation utility embedded in tasks/components (including agent/task monitoring usage).
- **Risks:** Macro side effects and uint32 wraparound behavior can surprise; in disabled config macros become no-ops, potentially hiding expected diagnostics.
- **Study notes:** Check how often stamp/average windows are invoked and whether trace cost perturbs real-time paths.

### `sources/multimedia/sof/src/include/sof/lib/uuid.h`
- **Purpose:** UUID declaration/registration framework for SOF components and drivers, with build-specific storage/linking behavior.
- **Important symbols/config:** `struct sof_uuid`, `struct sof_uuid_entry`, `SOF_DEFINE_UUID`, `SOF_DEFINE_REG_UUID`, `SOF_UUID`, `SOF_RT_UUID`, `UUID_SIZE`, `UUID_NAME_MAX_LEN`.
- **Dependencies:** `uuid-registry.h`; Zephyr iterable sections vs XTOS `.static_uuids` linker section handling.
- **Integration role:** Stable identity for tracing, tooling (`ldc`/SMEX), and component metadata matching.
- **Risks:** Documented endianness bug in struct layout when compared to byte-array external UUID formats; packed/alias behavior can be compiler/linker sensitive.
- **Study notes:** Prioritize any code comparing `struct sof_uuid` to raw bytes; confirm normalization/byte-order handling.

### `sources/multimedia/sof/src/include/sof/lib/vregion.h`
- **Purpose:** Virtual region allocator API with lifetime and interim partitions plus reference-counted ownership.
- **Important symbols/config:** `enum vregion_mem_type`, create/get/put, alloc/free variants (normal/coherent/aligned), info/mem_info; `CONFIG_SOF_VREGIONS` real impl vs fallback stubs.
- **Dependencies:** In fallback mode uses `rmalloc/rfree`; otherwise opaque implementation behind `struct vregion`.
- **Integration role:** Memory management abstraction for pipeline/config allocations with different lifetimes.
- **Risks:** In non-vregion builds, alloc APIs return `NULL` (except object shell), so callers must tolerate unavailable allocator; potential refcount misuse with `vregion_put`.
- **Study notes:** Inspect callsites for graceful fallback behavior and whether interim allocations are always explicitly freed.

### `sources/multimedia/sof/src/include/sof/lib/watchdog.h`
- **Purpose:** LL scheduler watchdog control API per core (enable/disable/feed/init + secondary-core timeout handling).
- **Important symbols/config:** Functions gated by `IS_ENABLED(CONFIG_LL_WATCHDOG)` with no-op stubs when disabled.
- **Dependencies:** SOF common config/macros, IDC path for secondary-core timeout notification.
- **Integration role:** Runtime safety net for low-latency task threads to detect hangs/starvation.
- **Risks:** If feed cadence mismatches scheduler tick behavior, false timeouts or missed detection can occur; no-op stubs can hide missing integration in watchdog-off builds.
- **Study notes:** Correlate watchdog timeout values with LL scheduler period and cross-core notification latency.

