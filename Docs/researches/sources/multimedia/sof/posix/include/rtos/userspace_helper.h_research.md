# Research: sources/multimedia/sof/posix/include/rtos/userspace_helper.h

Source group: `group-025699-180334a0d20e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/posix/include/rtos/alloc.h`
- **Purpose:** RTOS-facing allocation API contract for SOF, including generic/system/user/DMA/coherent/large-buffer flags.
- **Important symbols/config:** `SOF_MEM_FLAG_*`, `rmalloc*`, `rzalloc*`, `rballoc*`, `rfree`, heap helpers (`sof_heap_alloc/free`, `sof_sys_heap_get`), and compatibility stubs (`k_heap_init`, `l3_heap_save` no-op).
- **Dependencies:** `rtos/bit.h` for flag bits, `rtos/string.h`, trace headers, std types.
- **Integration role:** Central allocation abstraction used across components; allows platform/arch-specific allocator implementations under a stable API.
- **Risks:** Many features are declarative in this header; behavior depends on backend implementation. Flags like `NO_COPY`, `L3`, `LOW_POWER`, `USER_SHARED_BUFFER` can be misused if caller assumptions diverge from backend support.
- **Study notes:** Track where each `SOF_MEM_FLAG_*` is consumed; verify which are meaningful in POSIX builds vs hardware targets.

### `sources/multimedia/sof/posix/include/rtos/atomic.h`
- **Purpose:** Thin wrapper exposing architecture atomic primitives with SOF naming.
- **Important symbols/config:** `atomic_init/read/set/add/sub`.
- **Dependencies:** `arch/atomic.h`, `atomic_t`, `arch_atomic_*`.
- **Integration role:** Keeps call sites RTOS-portable while delegating memory ordering/atomic semantics to arch layer.
- **Risks:** Correctness entirely depends on `arch_atomic_*` semantics (return values, barriers, signed width).
- **Study notes:** Confirm whether `add/sub` return old or new value in target arch implementation.

### `sources/multimedia/sof/posix/include/rtos/bit.h`
- **Purpose:** Common bitfield helper macros.
- **Important symbols/config:** `BIT`, `MASK`, `SET_BIT(S)`, `GET_BIT(S)`.
- **Dependencies:** None external besides preprocessor mode (`ASSEMBLY`).
- **Integration role:** Used by protocol/register packing code (notably IDC message fields).
- **Risks:** Macro arguments are not side-effect-safe; shifting with invalid ranges can overflow/UB.
- **Study notes:** Audit callers for constant/range-safe inputs to `MASK` and friends.

### `sources/multimedia/sof/posix/include/rtos/cache.h`
- **Purpose:** Cache operation constants and arch cache include bridge.
- **Important symbols/config:** `CACHE_WRITEBACK_INV`, `CACHE_INVALIDATE`.
- **Dependencies:** `arch/lib/cache.h`.
- **Integration role:** Normalizes cache-op selector values for code paths doing coherency maintenance.
- **Risks:** Integer constants are minimal; semantic mismatch possible if arch layer expects different enum style.
- **Study notes:** Check arch cache APIs that consume these values.

### `sources/multimedia/sof/posix/include/rtos/clk.h`
- **Purpose:** Clock/frequency control interface plus conversion helpers contract.
- **Important symbols/config:** `clock_info`, `freq_table`, notify data, `clock_get/set_freq`, `clock_*_to_ticks`, `clk_lock`.
- **Dependencies:** `platform/lib/clk.h`, `rtos/sof.h`, `rtos/spinlock.h`.
- **Integration role:** Global clock management for timing/scheduling/power; exposes lock discipline for frequency changes.
- **Risks:** `set_freq` requires caller-held `clk_lock`; misuse can race conversions/timers. Function pointers permit platform variability but increase integration fragility.
- **Study notes:** Map who owns `clocks` in `struct sof` lifecycle and how notification masks are used.

### `sources/multimedia/sof/posix/include/rtos/idc.h`
- **Purpose:** Inter-core communication (IDC) message format, constants, payload structures, and API declarations.
- **Important symbols/config:** Message type packing (`IDC_TYPE`, `IDC_HEADER`, `IDC_EXTENSION`), specific commands (`IDC_MSG_*`), pipeline phase encoding, crash reason fields, `struct idc_msg/idc/idc_payload`.
- **Dependencies:** Arch/platform IDC headers, tasks, cache constants, trace.
- **Integration role:** Defines wire format and control APIs for multicore coordination (power, IPC processing, pipeline actions, async messaging).
- **Risks:** Heavy macro bit-packing; easy to encode/decode wrong fields. `IDC_MAX_PAYLOAD_SIZE` tied to `DCACHE_LINE_SIZE`; portability concerns if cache-line assumptions change.
- **Study notes:** Validate `iTS()` decode usage, and inspect platform `idc_cmd`/IRQ handlers for strict header-extension contracts.

### `sources/multimedia/sof/posix/include/rtos/init.h`
- **Purpose:** Module init macro shim for POSIX/XTOS path.
- **Important symbols/config:** `SOF_MODULE_INIT(name, init)` expands empty.
- **Dependencies:** None.
- **Integration role:** Lets shared code compile even when module auto-init mechanism is absent.
- **Risks:** Silent no-op can hide expected registration side effects in this build flavor.
- **Study notes:** Check whether modules relying on init hooks have alternate explicit init path in POSIX environment.

### `sources/multimedia/sof/posix/include/rtos/interrupt.h`
- **Purpose:** Interrupt framework API, including direct IRQ and cascading IRQ controller model.
- **Important symbols/config:** `irq_desc`, `irq_cascade_desc`, `interrupt_register/enable/disable`, cascade registration/query APIs, local/global IRQ lock macros.
- **Dependencies:** Platform + arch interrupt headers, `sof_get()`, list/spinlock/trace, config macros (`CONFIG_CORE_COUNT`, `PLATFORM_IRQ_CHILDREN`, Zephyr conditionals).
- **Integration role:** Core abstraction for IRQ routing, especially multiplexed/cascaded controllers.
- **Risks:** Complex per-core enable counters and child lists can desynchronize if register/unregister paths are unbalanced. Different behavior in `CONFIG_LIBRARY` (IRQ disable macros effectively no-op style wrappers).
- **Study notes:** Trace cascade parent-child ownership and verify lock coverage around enable counts/list updates.

### `sources/multimedia/sof/posix/include/rtos/kernel.h`
- **Purpose:** Minimal Zephyr-like kernel type/time API compatibility for XTOS builds.
- **Important symbols/config:** `k_timeout_t`, `Z_TIMEOUT_*`, `k_sleep/k_msleep/k_usleep`, `thread_is_userspace(false)`, placeholder `struct k_heap`.
- **Dependencies:** `rtos/wait.h`, clock conversion functions/macros.
- **Integration role:** Allows code written against Zephyr-ish timing APIs to compile/run in this RTOS layer.
- **Risks:** `thread_is_userspace` always false; userspace-sensitive logic may never trigger in this build.
- **Study notes:** Confirm timeout unit conversions rely on `PLATFORM_DEFAULT_CLOCK` consistency.

### `sources/multimedia/sof/posix/include/rtos/mutex.h`
- **Purpose:** Simple mutex shim built on spinlock; plus no-op `sys_mutex` compatibility.
- **Important symbols/config:** `struct k_mutex`, `k_mutex_init/lock/unlock`, `K_FOREVER`, `sys_mutex_*`.
- **Dependencies:** `rtos/kernel.h`, `rtos/spinlock.h`.
- **Integration role:** Provides minimal locking API expected by shared code.
- **Risks:** `k_mutex_lock` ignores `timeout`; semantics are closer to raw spinlock than sleeping mutex. Potential misuse in contexts expecting blocking/fair mutex behavior.
- **Study notes:** Audit callers for assumptions about recursion, timeout, or ownership checks (none present).

### `sources/multimedia/sof/posix/include/rtos/panic.h`
- **Purpose:** Panic/assert interface with file+line capture and noreturn annotations.
- **Important symbols/config:** `SOF_NORETURN`, `dump_panicinfo`, `panic_dump`, `__panic`, `sof_panic`, `assert`.
- **Dependencies:** `ipc/trace.h`, `arch/debug/panic.h`, required `RELATIVE_FILE` compile definition.
- **Integration role:** Standardizes fatal error handling and runtime assertions across codebase.
- **Risks:** Build-time hard requirement for `RELATIVE_FILE`; missing target definitions break compilation. `assert` always active unless overridden.
- **Study notes:** Check toolchain-specific `SOF_NORETURN` effects and panic info structure population paths.

### `sources/multimedia/sof/posix/include/rtos/sof.h`
- **Purpose:** Defines global firmware context `struct sof` and accessor `sof_get()`.
- **Important symbols/config:** Pointers to IPC, timers, clocks, scheduler domains, memory map, notifier data, DMA/DAI info, cascade root, component drivers, probe data; cache-line alignment constraints.
- **Dependencies:** `sof/common.h`, `sof/lib/memory.h`, `rtos/spinlock.h`; many forward declarations.
- **Integration role:** Central dependency injection/state hub shared by most subsystems.
- **Risks:** Global mutable pointer graph increases coupling and lifetime-order hazards; SMP/cache alignment concerns explicitly acknowledged.
- **Study notes:** Map initialization order and ownership for each pointer field to understand boot and teardown sequencing.

### `sources/multimedia/sof/posix/include/rtos/spinlock.h`
- **Purpose:** POSIX stub spinlock API.
- **Important symbols/config:** Empty `struct k_spinlock`, `k_spin_lock` returns `0`, `k_spin_unlock` no-op, tracing/debug lock macros no-op.
- **Dependencies:** `stdint.h`.
- **Integration role:** Compile-time compatibility layer where true spinlock behavior may not be needed/emulated.
- **Risks:** No actual mutual exclusion; code that depends on lock-based synchronization may only be logically validated, not concurrency-validated.
- **Study notes:** Treat POSIX test results carefully for race-related behavior.

### `sources/multimedia/sof/posix/include/rtos/string.h`
- **Purpose:** String/memory utility declarations and `rmemcpy` abstraction.
- **Important symbols/config:** `cmemcpy`, `memcmp`, `rstrlen`, `rstrcmp`, `rmemcpy` macro selecting `arch_memcpy` if available.
- **Dependencies:** `arch/string.h`, `stddef.h`.
- **Integration role:** Keeps memory-copy operations portable and allows arch-optimized paths.
- **Risks:** Declares `memcmp`; potential symbol/ABI clashes if libc also linked unexpectedly.
- **Study notes:** Verify which builds define `arch_memcpy` and whether `cmemcpy` handles overlap expectations (it should not, as memcpy-like).

### `sources/multimedia/sof/posix/include/rtos/string_macro.h`
- **Purpose:** Preprocessor utility macros for stringify and token concatenation.
- **Important symbols/config:** `STRINGIFY`, `_CONCAT`.
- **Dependencies:** None.
- **Integration role:** Small meta-programming helpers used in compile-time naming/macros.
- **Risks:** Generic macro names can collide in broad include scopes.
- **Study notes:** Prefer namespace-safe wrappers in new code if exposed widely.

### `sources/multimedia/sof/posix/include/rtos/symbol.h`
- **Purpose:** Export symbol shim.
- **Important symbols/config:** `EXPORT_SYMBOL(x)` no-op.
- **Dependencies:** None.
- **Integration role:** Source compatibility with environments that use explicit symbol export mechanisms.
- **Risks:** No actual export control in this target; behavior differs from kernel/module environments.
- **Study notes:** Ensure dynamic linking/module loading expectations are disabled or handled elsewhere.

### `sources/multimedia/sof/posix/include/rtos/task.h`
- **Purpose:** Scheduler task model: states, priorities, callbacks, and main task entry declarations.
- **Important symbols/config:** `enum task_state`, `struct task_ops`, `struct task`, predefined priorities/deadlines, helpers `task_is_active/run/complete/get_deadline`.
- **Dependencies:** Arch task header, panic/assert, list, kernel types, perf counters.
- **Integration role:** Shared contract for LL/EDF scheduling and task lifecycle management.
- **Risks:** Helper functions assert mandatory ops pointers; invalid task init causes panic. State transitions are externally managed; potential for inconsistent state handling.
- **Study notes:** Review scheduler implementation for legal transition matrix and handling of `SOF_TASK_STATE_RESCHEDULE`.

### `sources/multimedia/sof/posix/include/rtos/timer.h`
- **Purpose:** Timer abstraction for registration, control, time conversion, and timestamp retrieval.
- **Important symbols/config:** `timer_register/enable/...`, `timer_get/cpu_timer_get`, `platform_timer_*`, cycle conversion helpers (`k_*_to_cyc_*`, `k_cyc_to_*`), safe getter fallback.
- **Dependencies:** Arch timer driver, clocks, CPU ID, global `sof` context, platform headers.
- **Integration role:** Backbone for scheduling timebases, profiling timestamps, and stream position timing.
- **Risks:** Mixed direct arch calls and platform wrappers can diverge semantically; `platform_safe_get_time` fallback magic value (`50`) may mask missing timer initialization.
- **Study notes:** Identify which components require atomic timer reads and where fallback path can appear in logs/telemetry.

### `sources/multimedia/sof/posix/include/rtos/userspace_helper.h`
- **Purpose:** Userspace/module-heap helper API with mostly stubbed POSIX behavior.
- **Important symbols/config:** `APP_TASK_BSS/DATA` markers, `module_driver_heap_init/remove` (init returns `NULL` under `CONFIG_USERSPACE`).
- **Dependencies:** `rtos/alloc.h`, std integer/size types.
- **Integration role:** Compatibility hooks for isolated module allocation domain when userspace support is enabled.
- **Risks:** Stubbed init returning `NULL` can break callers if not null-checked; may hide incomplete userspace isolation support in this target.
- **Study notes:** Check all call sites for graceful fallback when private heap is unavailable.

### `sources/multimedia/sof/posix/include/rtos/wait.h`
- **Purpose:** Wait/sleep/delay API and polling helper; real implementation gated by `CONFIG_LIBRARY`.
- **Important symbols/config:** `wait_for_interrupt`, `wait_delay*`, `poll_for_register_delay`, library-mode no-op inlines.
- **Dependencies:** In non-library mode: arch wait, interrupts, timer, spinlock, trace.
- **Integration role:** Provides timing waits and interrupt-yield points for low-level flows.
- **Risks:** In `CONFIG_LIBRARY`, delay calls are no-ops, which can invalidate timing-sensitive tests and hide race/timeout bugs.
- **Study notes:** Distinguish behavioral expectations between library and firmware-like builds before interpreting test outcomes.

