# Research: sources/multimedia/sof/posix/include/sof/lib/pm_runtime.h

Source group: `group-025701-e727aafb8476`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/posix/include/sof/lib/agent.h`
- **Purpose:** Defines a simple system “agent” (`struct sa`) that tracks activity timing and delay handling, with optional performance counters.
- **Important symbols/config:** `struct sa`, `sa_init()`, `sa_exit()`, `sa_set_panic_on_delay()`, `CONFIG_HAVE_AGENT`, `CONFIG_PERFORMANCE_COUNTERS`.
- **Dependencies:** `rtos/atomic.h`, tasking (`rtos/task.h`), global SOF context via `sof_get()` from `rtos/sof.h`, optional `perf_cnt_data`.
- **Integration role:** Global watchdog-like utility reachable through `sof_get()->sa`; intended to participate in runtime health/latency checks.
- **Risks:** `panic_cnt` refcount can underflow if calls are unbalanced; `panic_on_delay = !atomic_read(...)` makes behavior sensitive to exact call discipline and easy to misuse.
- **Study notes:** Verify call sites of `sa_set_panic_on_delay()` to confirm intended refcount polarity and whether non-negative refcount is enforced.

## `sources/multimedia/sof/posix/include/sof/lib/cpu.h`
- **Purpose:** Cross-platform CPU/core control wrapper with fast-path behavior in single-core builds.
- **Important symbols/config:** `cpu_get_id()`, `cpu_is_primary()`, `cpu_is_me()`, `cpu_enable_core()`, `CONFIG_CORE_COUNT`, `PLATFORM_PRIMARY_CORE_ID`, `__ZEPHYR__`.
- **Dependencies:** `platform/lib/cpu.h` and `arch/lib/cpu.h` backends.
- **Integration role:** Common entrypoints used by scheduler/IPC/power code to avoid direct arch/platform calls.
- **Risks:** Behavior changes significantly by build flags (`CONFIG_CORE_COUNT`, `__ZEPHYR__`), so assumptions in callers may break across targets.
- **Study notes:** Track which compilation units include this in Zephyr vs non-Zephyr paths; non-Zephyr-only guard is important.

## `sources/multimedia/sof/posix/include/sof/lib/dai.h`
- **Purpose:** Selects DAI driver API flavor (Zephyr-native vs legacy) and provides IPC gateway command shim.
- **Important symbols/config:** `CONFIG_ZEPHYR_NATIVE_DRIVERS`, include switch between `dai-zephyr.h` and `dai-legacy.h`, `ipcgtw_process_cmd()`.
- **Dependencies:** DAI backend headers and `ipc4_ipcgtw_cmd` type declaration.
- **Integration role:** Thin compatibility layer so upper layers include one DAI header regardless of backend.
- **Risks:** `ipcgtw_process_cmd()` is a stub returning `0`, which can silently acknowledge unimplemented behavior in this POSIX header context.
- **Study notes:** Confirm whether real IPC gateway handling is provided elsewhere for non-POSIX or platform builds.

## `sources/multimedia/sof/posix/include/sof/lib/dma.h`
- **Purpose:** Main DMA abstraction API: capabilities, channel/controller data structures, ops vtable, SG setup, copy helpers, and MMIO helpers.
- **Important symbols/config:** Direction/capability/device bitmasks (`DMA_DIR_*`, `DMA_CAP_*`, `DMA_DEV_*`), `struct dma_ops`, `struct dma`, `struct dma_chan_data`, `struct dma_sg_config`, `dma_get()/dma_put()`, `dma_*_legacy()` wrappers.
- **Dependencies:** Platform DMA defs (`platform/lib/dma.h`), low-level IO (`sof/lib/io.h`), synchronization (`atomic`, `k_spinlock`), allocator/cache/SOF core, optional Zephyr device/DMA APIs.
- **Integration role:** Core contract between audio components and hardware DMA engines; mediates allocation, config, transfer lifecycle, interrupts, and SG-based buffer movement.
- **Risks:** Many wrappers assume valid `channel->dma->ops` and specific callbacks; null/missing ops can crash if not guarded. 32-bit address fields (`uint32_t src/dest/base`) can be fragile on host-like 64-bit environments. SG size accumulation can overflow `uint32_t` on extreme configs.
- **Study notes:** Map each platform driver’s `dma_ops` completeness; verify which callbacks are optional in practice. Check lifecycle pairing (`channel_get`/`channel_put`, `start`/`stop`) in component code.

## `sources/multimedia/sof/posix/include/sof/lib/io.h`
- **Purpose:** Inline register access primitives (8/16/32/64-bit) with optional library-mode stubs.
- **Important symbols/config:** `CONFIG_LIBRARY` switches to no-op/zero-return behavior; otherwise direct volatile pointer dereference helpers (`io_reg_read/write/update_bits*`).
- **Dependencies:** Only `<stdint.h>`.
- **Integration role:** Foundation for MMIO access used by DMA/shim/other hardware-facing code.
- **Risks:** Non-library path casts `uint32_t` addresses to pointers, which is architecture-sensitive; no explicit memory barriers beyond `volatile`; library-mode stubs can hide missing hardware behavior in tests.
- **Study notes:** For host simulation, confirm whether `CONFIG_LIBRARY` is always enabled to avoid invalid pointer dereferences.

## `sources/multimedia/sof/posix/include/sof/lib/mailbox.h`
- **Purpose:** Mailbox read/write helpers for DSP/host/stream regions with cache coherency handling.
- **Important symbols/config:** `mailbox_get_*_base/size` macros, `mailbox_dspbox_write/read`, `mailbox_hostbox_write/read`, `mailbox_stream_write`, `CONFIG_LIBRARY`.
- **Dependencies:** Kernel/platform mailbox constants, cache ops, `memcpy_s`, panic/assert infrastructure.
- **Integration role:** Standardized IPC/shared-memory data movement between firmware and host.
- **Risks:** Relies on caller-provided valid offsets/sizes; assertions catch `memcpy_s` failures but may panic at runtime. In `CONFIG_LIBRARY`, `mailbox_hostbox_write` macro references `ipc->comp_data`, creating hidden caller-scope dependency.
- **Study notes:** Audit all mailbox offset calculations and ensure cache maintenance matches ownership transitions.

## `sources/multimedia/sof/posix/include/sof/lib/memory.h`
- **Purpose:** Minimal portability shim for memory-related attributes and hot/cold path markers in POSIX build.
- **Important symbols/config:** `__cold`, `__cold_rodata`, `assert_can_be_cold()`, `dbg_path_hot_confirm()`.
- **Dependencies:** `platform/lib/memory.h`.
- **Integration role:** Keeps source-compatible annotations available even if toolchain/platform doesn’t define them.
- **Risks:** Macros are effectively no-ops here, so performance/layout intent from attributes is not enforced.
- **Study notes:** Useful to distinguish semantic annotation vs functional behavior; this header is compatibility-focused.

## `sources/multimedia/sof/posix/include/sof/lib/mm_heap.h`
- **Purpose:** Heap allocator metadata/types and APIs for SOF memory zones (system/runtime/shared/buffer).
- **Important symbols/config:** `struct block_hdr`, `struct block_map`, `struct mm_heap`, `struct mm`, `init_heap()`, `free_heap()`, `heap_trace*()`, `memmap_get()`, `CONFIG_CORE_COUNT`, `CONFIG_LIBRARY`, `CONFIG_DEBUG_MEMORY_USAGE_SCAN`.
- **Dependencies:** Alloc/cache/spinlock/SOF core/platform memory constants.
- **Integration role:** Central memory map and allocation accounting used across components and cores.
- **Risks:** Heavy config-dependent layout (multi-core/shared zones); pointer/integer representation differs with `CONFIG_LIBRARY`; allocator correctness depends on spinlock discipline.
- **Study notes:** Follow how `sof_get()->memory_map` is initialized and how each heap zone is assigned to subsystem/component classes.

## `sources/multimedia/sof/posix/include/sof/lib/perf_cnt.h`
- **Purpose:** Macro-based lightweight performance timestamping, peak detection, and windowed averaging.
- **Important symbols/config:** `struct perf_cnt_data`, `perf_cnt_init/stamp/average/clear`, `perf_tic/perf_toc`, `CONFIG_PERFORMANCE_COUNTERS`, Zephyr timing fallback via `CONFIG_TIMING_FUNCTIONS`.
- **Dependencies:** Timer APIs (`rtos/timer.h`) plus trace/log macros from including context.
- **Integration role:** Instrumentation utility for tasks/components without introducing heavyweight profiling infrastructure.
- **Risks:** Macro side effects and type assumptions; 64-bit timers are truncated to 32-bit deltas; correctness depends on wrap-handling and call frequency.
- **Study notes:** Identify active call sites and verify chosen trace macros (`perf_trace_null`, `perf_trace_simple`) to avoid log noise/perf overhead.

## `sources/multimedia/sof/posix/include/sof/lib/pm_runtime.h`
- **Purpose:** Runtime PM interface for clocks/power domains/DSP resource states, with optional residency counters.
- **Important symbols/config:** `enum pm_runtime_context`, `pm_runtime_get/put(_sync)`, `pm_runtime_enable/disable`, `pm_runtime_is_active`, `struct pm_runtime_data`, `CONFIG_DSP_RESIDENCY_COUNTERS`.
- **Dependencies:** Platform PM backend (`platform/lib/pm_runtime.h`), SOF global context, spinlock, trace types.
- **Integration role:** Uniform PM contract used by DMA/DAI/clock users to reference-count and transition power resources.
- **Risks:** Async/sync API mix can cause ordering bugs; unbalanced get/put can leak power states; behavior may vary substantially by platform backend.
- **Study notes:** Trace resource lifecycle around stream start/stop and suspend/resume paths; verify residency counters are initialized before reporting.

## `sources/multimedia/sof/posix/include/sof/lib/shim.h`
- **Purpose:** Pure forwarding header to platform shim definitions.
- **Important symbols/config:** Only `#include <platform/lib/shim.h>`.
- **Dependencies:** Platform shim header.
- **Integration role:** Keeps include paths stable for common code while delegating implementation details to platform layer.
- **Risks:** No local abstraction/guards; any platform shim API drift propagates directly.
- **Study notes:** Use this as an include indirection marker; real behavior lives entirely in platform-specific shim headers.

