# Research: sources/multimedia/sof/zephyr/include/rtos/userspace_helper.h

Source group: `group-026232-963c1d05c7eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/zephyr/include/rtos/alloc.h`
- **Purpose:** SOF-on-Zephyr allocation API shim exposing aligned/regular/zeroed alloc, buffer alloc helpers, heap selection, and shared-heap queries.
- **Important symbols/config:** `SOF_MEM_FLAG_*` bitfield (starts at `BIT(2)` for legacy compatibility), `rmalloc*()/rzalloc()/rballoc*()/rfree()`, `sof_heap_alloc/free`, `sof_sys_heap_get` gated by `CONFIG_SOF_FULL_ZEPHYR_APPLICATION`, shared-buffer accessors gated by `CONFIG_SOF_USERSPACE_USE_SHARED_HEAP`.
- **Dependencies:** `rtos/bit.h`, `rtos/string.h`, `sof/lib/memory.h` (`PLATFORM_DCACHE_ALIGN`), trace headers, Zephyr `k_heap` type.
- **Integration role:** Central abstraction so legacy SOF code can allocate from Zephyr heaps while preserving SOF-specific memory classes (DMA/coherent/L3/user/kernel/shared).
- **Risks:** Flag misuse can select wrong memory region/cacheability; `sof_sys_heap_get()` can be `NULL` in unit-test path; debug stub `heap_trace_all()` suggests missing instrumentation in this layer.
- **Study notes:** Map each flag to actual heap/backend implementation in `.c` files; verify `NO_COPY` realloc semantics and large-buffer path behavior.

### `sources/multimedia/sof/zephyr/include/rtos/atomic.h`
- **Purpose:** Compatibility wrapper around Zephyr atomics for SOF code.
- **Important symbols/config:** `atomic_read(p)` casts `atomic_get()` to `long`; `atomic_init(p,v)` maps to `atomic_set`.
- **Dependencies:** `zephyr/sys/atomic.h`.
- **Integration role:** Shields SOF from Zephyr type migration (`atomic_t` int→long) and format-string fallout.
- **Risks:** Cast smooths compilation but can hide assumptions about width/printf specifiers.
- **Study notes:** Audit callers for `%d` vs `%ld` and signedness expectations.

### `sources/multimedia/sof/zephyr/include/rtos/bit.h`
- **Purpose:** Bit/mask utility macros used across SOF code.
- **Important symbols/config:** `MASK`, `SET_BIT`, `SET_BITS`, `GET_BIT`, `GET_BITS` using `1ULL`.
- **Dependencies:** `zephyr/sys/util.h` (plus local macro definitions).
- **Integration role:** Provides stable SOF-style bit ops while Zephyr BIT API alignment is pending.
- **Risks:** Macro arithmetic can be undefined for out-of-range shifts; no type safety.
- **Study notes:** Check call sites for `b_hi < b_lo` and 64-bit shift boundary cases.

### `sources/multimedia/sof/zephyr/include/rtos/cache.h`
- **Purpose:** Cache-maintenance wrappers and cache-line configuration validation.
- **Important symbols/config:** `DCACHE_LINE_SIZE` derivation from `CONFIG_DCACHE_LINE_SIZE*`; Xtensa Intel helper `SRAM_UNCACHED_ALIAS`/`is_cached`; wrappers for `sys_cache_*_range`.
- **Dependencies:** `zephyr/cache.h`, `zephyr/debug/sparse.h`, config macros (`CONFIG_XTENSA`, `CONFIG_INTEL`, `CONFIG_LIBRARY`, `CONFIG_ZEPHYR_POSIX`).
- **Integration role:** Normalizes cache ops for SOF modules and enforces build-time cache config sanity.
- **Risks:** Return values from Zephyr cache ops are ignored; fallback `DCACHE_LINE_SIZE=64` in library/posix may diverge from hardware reality.
- **Study notes:** Verify all platforms satisfy the compile-time branch and whether error handling is needed for cache op failures.

### `sources/multimedia/sof/zephyr/include/rtos/clk.h`
- **Purpose:** SOF clock-control API and metadata for dynamic frequency handling.
- **Important symbols/config:** Enabled unless `CONFIG_SOF_ZEPHYR_NO_SOF_CLOCK`; structs `clock_notify_data`, `freq_table`, `clock_info`; APIs `clock_get_freq/set_freq/low_power_mode`, `clock_ticks_per_sample`; global `clk_lock`.
- **Dependencies:** Zephyr kernel/spinlock, platform clock header, SOF global context (`sof_get()->clocks`).
- **Integration role:** Bridge between platform clock drivers and SOF runtime scheduling/timing.
- **Risks:** Locking contract is manual for `set_freq`; disabled entire interface under config may require caller guards.
- **Study notes:** Trace who owns `clock_info` table population and notification plumbing (`notification_id/mask`).

### `sources/multimedia/sof/zephyr/include/rtos/idc.h`
- **Purpose:** Inter-core communication (IDC) protocol definitions, message encoding, payload structs, and API surface.
- **Important symbols/config:** Message type/header/extension macros; concrete IDC messages (`POWER_UP`, `IPC`, `PPL_STATE`, crash notifications, etc.); `IDC_MAX_PAYLOAD_SIZE` tied to `DCACHE_LINE_SIZE`; core structs `idc_payload`, `idc_msg`, `idc`.
- **Dependencies:** `rtos/task.h`, `rtos/cache.h`, tracing, telemetry (`CONFIG_SOF_TELEMETRY_IO_PERFORMANCE_MEASUREMENTS`), `SOF_TEXT_START`.
- **Integration role:** Defines cross-core control plane for pipeline state transitions, component lifecycle, power events, and async messaging.
- **Risks:** Bitfield/macro protocol is brittle to mismatch across sender/receiver; payload size fixed by cache line assumptions; Xtensa-specific/legacy hooks still present.
- **Study notes:** Review implementation for synchronization (`busy_bit_mask`, IRQ flow), status/error propagation, and ABI compatibility with ROM wake protocol version.

### `sources/multimedia/sof/zephyr/include/rtos/init.h`
- **Purpose:** Macro adapter to register SOF module init functions through Zephyr SYS_INIT.
- **Important symbols/config:** `SOF_MODULE_INIT(name, init)` emits `zephyr_<name>_init` and registers at `APPLICATION` level with `CONFIG_APPLICATION_INIT_PRIORITY`.
- **Dependencies:** `zephyr/init.h`.
- **Integration role:** Uniform boot-time registration path for SOF modules in Zephyr.
- **Risks:** Init order sensitivity due to shared global priority level.
- **Study notes:** Check collisions/ordering between modules needing earlier subsystems.

### `sources/multimedia/sof/zephyr/include/rtos/interrupt.h`
- **Purpose:** Interrupt abstraction layer with Zephyr path and legacy fallback include for certain AMD/non-native-driver builds.
- **Important symbols/config:** Conditional include of xtos interrupt header; Zephyr wrappers `interrupt_register/unregister/enable/disable`; local IRQ lock macros `irq_local_disable/enable`; dependency on `CONFIG_DYNAMIC_INTERRUPTS`.
- **Dependencies:** Zephyr device/kernel IRQ APIs, SOF trace.
- **Integration role:** Lets SOF code use stable interrupt API while platform migration to native drivers is incomplete.
- **Risks:** No real unregister in Zephyr path (only `irq_disable`); if dynamic IRQs off, register fails with `-EOPNOTSUPP`; TODO markers indicate transitional behavior.
- **Study notes:** Audit callers expecting true disconnect semantics or per-CPU masking guarantees.

### `sources/multimedia/sof/zephyr/include/rtos/kernel.h`
- **Purpose:** Small kernel helper wrapper.
- **Important symbols/config:** `thread_is_userspace(struct k_thread*)` checks `thread->base.user_options & K_USER`.
- **Dependencies:** `zephyr/kernel.h`.
- **Integration role:** Centralized userspace-thread check for SOF code.
- **Risks:** Depends on Zephyr internal thread layout fields remaining stable.
- **Study notes:** Prefer upstream-stable Zephyr helpers if available in newer versions.

### `sources/multimedia/sof/zephyr/include/rtos/mutex.h`
- **Purpose:** Mutex include shim for SOF code.
- **Important symbols/config:** Exposes Zephyr `k_mutex_*` and `sys_mutex` via includes only.
- **Dependencies:** `zephyr/kernel.h`, `zephyr/sys/mutex.h`.
- **Integration role:** Compatibility header to keep SOF include paths consistent.
- **Risks:** None in-header; behavioral differences live in Zephyr mutex semantics.
- **Study notes:** Track whether both kernel/user contexts rely on `k_mutex` vs `sys_mutex`.

### `sources/multimedia/sof/zephyr/include/rtos/panic.h`
- **Purpose:** Panic/assert adaptation for Zephyr builds.
- **Important symbols/config:** Build guard `__ZEPHYR__`; `sof_panic(x)` mapped to `k_panic()`; `assert(x)` mapped to `__ASSERT_NO_MSG(x)`.
- **Dependencies:** `rtos/kernel.h`.
- **Integration role:** Ensures SOF panic/assert calls route to Zephyr fault handling.
- **Risks:** `sof_panic(x)` ignores argument; assert output omits expression text by default.
- **Study notes:** Determine if diagnostics need richer assert macro (`__ASSERT(x,#x)` comment hints this).

### `sources/multimedia/sof/zephyr/include/rtos/sof.h`
- **Purpose:** Defines top-level global SOF runtime context struct for Zephyr integration.
- **Important symbols/config:** `struct sof` with subsystem pointers (IPC, clock, sched domains, MM, PM, DAI/DMA info, trace, probes, etc.); conditional members for AMS/library manager/native-driver split; cache-line alignment using `PLATFORM_DCACHE_ALIGN`; accessor `sof_get()`.
- **Dependencies:** `sof/common.h`, `sof/lib/memory.h`, `rtos/spinlock.h`, many forward-declared subsystem types.
- **Integration role:** Shared cross-subsystem anchor object used throughout firmware.
- **Risks:** Highly coupled global state; alignment assumptions critical for SMP/cache behavior; conditional fields can fragment ABI expectations across configs.
- **Study notes:** Trace lifecycle/init of `sof_get()` and ownership of each pointer member.

### `sources/multimedia/sof/zephyr/include/rtos/spinlock.h`
- **Purpose:** Spinlock wrapper with missing-init helper for SOF compatibility.
- **Important symbols/config:** `k_spinlock_init()` sets `lock->locked=0` under `CONFIG_SMP`; no-op otherwise.
- **Dependencies:** `zephyr/kernel.h`, `zephyr/spinlock.h`, atomics.
- **Integration role:** Fills API gap where SOF expects explicit spinlock init.
- **Risks:** Access to internal `k_spinlock` field may be version-fragile.
- **Study notes:** Verify upstream Zephyr now provides official init path and migrate if possible.

### `sources/multimedia/sof/zephyr/include/rtos/string.h`
- **Purpose:** String/memory utility adaptation layer, including safe `_s` variants absent in libc.
- **Important symbols/config:** Declares `__vec_memcpy/__vec_memset`; macros/wrappers `bzero`, `rstrlen`, `rstrcmp`; inline `memcpy_s` and `memset_s` with argument/overflow/overlap checks; Xtensa `memw` barrier in `memset_s`.
- **Dependencies:** libc `string.h`, stdint/stddef, errno; `CONFIG_XTENSA`.
- **Integration role:** Keeps SOF API surface stable while using Zephyr libc and adding safety helpers.
- **Risks:** `memset_s` optimization barrier only for Xtensa path; custom overlap logic must stay correct; return-code contract differs from plain libc behavior.
- **Study notes:** Validate with unit tests for overlap/overflow corner cases and non-Xtensa dead-store behavior.

### `sources/multimedia/sof/zephyr/include/rtos/string_macro.h`
- **Purpose:** Thin include bridge for toolchain stringification/utility macros.
- **Important symbols/config:** Pulls `zephyr/toolchain/common.h`.
- **Dependencies:** Zephyr toolchain common header.
- **Integration role:** Keeps SOF include tree portable without direct Zephyr include rewrites in callers.
- **Risks:** Minimal; mostly indirection.
- **Study notes:** Identify which SOF macros rely on this transitively.

### `sources/multimedia/sof/zephyr/include/rtos/symbol.h`
- **Purpose:** Symbol-export/include shim for loadable extension support.
- **Important symbols/config:** Includes `zephyr/llext/symbol.h`.
- **Dependencies:** Zephyr LLEXT subsystem.
- **Integration role:** Gives SOF a stable symbol header path for extension/library mechanisms.
- **Risks:** Tight coupling to Zephyr LLEXT availability/configuration.
- **Study notes:** Cross-check with `CONFIG_LIBRARY_MANAGER` and extension loading flow.

### `sources/multimedia/sof/zephyr/include/rtos/task.h`
- **Purpose:** Core task abstraction used by SOF schedulers (LL/EDF-style semantics).
- **Important symbols/config:** Priority/deadline constants; `enum task_state`; `task_ops`; `struct task` (state, ops, list node, Zephyr delayed work, perf counters); helpers `task_is_active`, `task_run`, `task_complete`, `task_get_deadline`; APIs `task_main_start`, `start_complete`.
- **Dependencies:** panic/assert, lists, Zephyr kernel (`k_work_delayable`), performance counter headers.
- **Integration role:** Unifies task metadata and execution callbacks between SOF scheduler logic and Zephyr work primitives.
- **Risks:** Mixed scheduler semantics can cause state-machine bugs; callback pointers asserted at runtime; concurrency rules not expressed in header.
- **Study notes:** Inspect scheduler implementation for state transitions and how `z_delayed_work` maps to SOF deadlines.

### `sources/multimedia/sof/zephyr/include/rtos/timer.h`
- **Purpose:** Timer/cycle abstraction and timestamp API declarations.
- **Important symbols/config:** `sof_cycle_get_64()` chooses hardware 64-bit counter or uptime tick conversion based on `CONFIG_TIMER_HAS_64BIT_CYCLE_COUNTER`; cycle rate macro function; no-op `platform_timer_stop`.
- **Dependencies:** Zephyr kernel timing APIs, SOF CPU/platform/context headers.
- **Integration role:** Provides timebase used by scheduling/profiling and stream timestamping (`platform_host_timestamp`, `platform_dai_timestamp`, `platform_dai_wallclock`).
- **Risks:** Fallback path precision/monotonicity depends on tick conversion; stop macro being empty may hide unsupported operation.
- **Study notes:** Verify timestamp functions’ implementation against DSP/DAI latency accounting requirements.

### `sources/multimedia/sof/zephyr/include/rtos/userspace_helper.h`
- **Purpose:** Userspace support layer for memory partitions, module heaps, stack allocation, and permission grants.
- **Important symbols/config:** Behavior split by `CONFIG_USERSPACE`; partition annotations `APP_TASK_BSS/DATA`, optional sysuser partition under `CONFIG_SOF_USERSPACE_LL`; `USER_MOD_HEAP_SIZE` alignment formula; APIs for heap init/remove, partition attach, stack alloc/free, mailbox/DAI/DMA access grants; cacheability-derived partition attrs via `sys_cache_is_ptr_cached`.
- **Dependencies:** Zephyr kernel, cache, app memory domains, MMU/cache attributes.
- **Integration role:** Bridges SOF module runtime with Zephyr userspace isolation and memory-domain management.
- **Risks:** Heavy config branching can produce silent no-op stubs; incorrect partition attributes/access grants can cause security or fault issues.
- **Study notes:** Map all call paths under both userspace and non-userspace builds; verify stack allocation ownership/lifetime rules.

### `sources/multimedia/sof/zephyr/include/rtos/wait.h`
- **Purpose:** Delay/wait helpers and register polling declaration.
- **Important symbols/config:** `wait_delay_us`, `wait_delay`, `wait_delay_ms` map to `k_busy_wait`; `poll_for_register_delay` declaration; Xtensa-specific `wait_for_interrupt` inline asm (`waiti 0`) marked temporary.
- **Dependencies:** Zephyr timing/time units, `rtos/timer.h`.
- **Integration role:** Provides SOF-compatible busy-wait interface during driver transition to native Zephyr patterns.
- **Risks:** Busy-wait can waste CPU/power; Xtensa-only interrupt wait helper is architecture-specific and slated for removal.
- **Study notes:** Locate callers to replace polling/busy-wait with event-driven waits where possible.

