# Research: sources/virtualization-containers/qemu/include/qemu/target-info-impl.h

Source group: `group-036448-ffe6a9f7fa4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/qemu/iov.h`
- **Purpose:** Core helpers for scatter/gather (`struct iovec`) manipulation, partial slicing, copying, send/recv, and `QEMUIOVector` lifecycle.
- **Important symbols/config:** `iov_*` copy/memset/send APIs, discard + undo (`IOVDiscardUndo`), `QEMUIOVector` union layout trick, `QEMU_IOVEC_INIT_BUF`, static offset build assert.
- **Dependencies/integration:** Relies on `struct iovec`, socket I/O, `memcpy`, `assert`; used broadly in block/network/device paths where non-contiguous buffers are common.
- **Risks/study notes:** Offset/length must stay in-bounds; send/recv helpers require full region validity; embedded/external `QEMUIOVector` modes are subtle and easy to misuse.

### `sources/virtualization-containers/qemu/include/qemu/iova-tree.h`
- **Purpose:** Range tree for DMA IOVA/GPA mappings with overlap checks, lookup, remove, and allocation.
- **Important symbols/config:** `DMAMap`, `IOVA_ERR_*`, `gpa_tree_*`, `iova_tree_*`, iterator callback type.
- **Dependencies/integration:** Uses `hwaddr`, `IOMMUAccessFlags`, memory subsystem types; likely backing VFIO/IOMMU mapping bookkeeping.
- **Risks/study notes:** No built-in thread safety; returned `DMAMap *` is internal storage (read-only, lifetime-sensitive under mutation).

### `sources/virtualization-containers/qemu/include/qemu/jhash.h`
- **Purpose:** Jenkins hash mixing/finalization macros for 32-bit hash-table style hashing.
- **Important symbols/config:** `__jhash_mix`, `__jhash_final`, `JHASH_INITVAL`.
- **Dependencies/integration:** Depends on `rol32` from `qemu/bitops.h`; intended as low-level primitive for hash structures.
- **Risks/study notes:** Macro side effects/argument reuse hazards; caller must manage seed/use-site conventions consistently.

### `sources/virtualization-containers/qemu/include/qemu/job.h`
- **Purpose:** Full background job framework contract (state machine, coroutine execution, transactions, pause/resume/cancel/complete/finalize/dismiss).
- **Important symbols/config:** `Job`, `JobDriver`, `JobTxn`, `JobCreateFlags`, `job_mutex`, many `*_locked` vs unlocked APIs, notifier hooks, progress integration.
- **Dependencies/integration:** Couples QAPI job types, coroutines, AIO contexts, block graph lock annotations, monitor/QMP semantics.
- **Risks/study notes:** Locking/ownership rules are strict; many APIs may temporarily drop locks; callback phases (`prepare/commit/abort/clean`) define transactional correctness and are failure-prone.

### `sources/virtualization-containers/qemu/include/qemu/keyval.h`
- **Purpose:** Parse and merge key/value parameter strings into `QDict`.
- **Important symbols/config:** `keyval_parse_into`, `keyval_parse`, `keyval_merge`, implied key + help handling.
- **Dependencies/integration:** Built on QAPI/QDict + `Error **`; common frontend for CLI/QMP-like option parsing.
- **Risks/study notes:** Merge conflict/error semantics matter; callers must handle help-mode and ownership of returned dicts carefully.

### `sources/virtualization-containers/qemu/include/qemu/lockable.h`
- **Purpose:** “Polymorphic lock” abstraction in C via `_Generic`, enabling lock-guard macros across mutex/rec-mutex/co-mutex/spinlock.
- **Important symbols/config:** `QemuLockable`, `QEMU_MAKE_LOCKABLE`, `WITH_QEMU_LOCK_GUARD`, `QEMU_LOCK_GUARD`, auto-cleanup hooks.
- **Dependencies/integration:** Depends on thread/coroutine lock primitives and GLib autoptr cleanup; used to reduce lock boilerplate.
- **Risks/study notes:** Compound literal lifetime and pointer-type matching are subtle; wrong type passed to `_Generic` can fail at compile-time.

### `sources/virtualization-containers/qemu/include/qemu/lockcnt.h`
- **Purpose:** Combined counter + lock primitive for coordination between fast-path entrants and exclusive sections.
- **Important symbols/config:** `QemuLockCnt`, `qemu_lockcnt_inc/dec`, `dec_and_lock`, `dec_if_lock`, combined `inc_and_unlock`.
- **Dependencies/integration:** Depends on `qemu/thread.h`; futex/no-futex behavior differs internally.
- **Risks/study notes:** Documented AB-BA deadlock scenarios when composing multiple lockcnts; usage order discipline is critical.

### `sources/virtualization-containers/qemu/include/qemu/log-for-trace.h`
- **Purpose:** Minimal logging interface needed by trace backend-generated code.
- **Important symbols/config:** `qemu_loglevel`, `LOG_TRACE`, `qemu_loglevel_mask`, `qemu_log`.
- **Dependencies/integration:** Included indirectly through `qemu/log.h`; prevents accidental backend-dependent include bugs.
- **Risks/study notes:** Not intended for direct `.c` inclusion; output fragment logging can race unless lock API is used.

### `sources/virtualization-containers/qemu/include/qemu/log.h`
- **Purpose:** Main logging API, category bitmask definitions, locking helpers, and configuration entry points.
- **Important symbols/config:** `CPU_LOG_*`, `LOG_*`, `qemu_log_mask*` macros, `qemu_set_log*`, `qemu_log_trylock*`.
- **Dependencies/integration:** Ties execution tracing, debug filters, QAPI errors, and even Rust write shim (`rust_fwrite`).
- **Risks/study notes:** Bitmask proliferation can fragment semantics; mixing `qemu_log()` with trylock-style partial output is discouraged.

### `sources/virtualization-containers/qemu/include/qemu/madvise.h`
- **Purpose:** Portable advice constants + wrapper for `madvise/posix_madvise` capability differences.
- **Important symbols/config:** `QEMU_MADV_*`, `QEMU_MADV_INVALID`, feature branches by `CONFIG_MADVISE` / `CONFIG_POSIX_MADVISE`.
- **Dependencies/integration:** Used by memory backend and RAM mapping code to apply host VM hints safely.
- **Risks/study notes:** Many advices may map to invalid/no-op; callers must test for `QEMU_MADV_INVALID`.

### `sources/virtualization-containers/qemu/include/qemu/main-loop.h`
- **Purpose:** Main event loop/BQL interface: init, wait, fd handlers, notifier handlers, BQL helpers, polling hooks.
- **Important symbols/config:** `main_loop_wait`, `qemu_notify_event`, `qemu_set_fd_handler`, `bql_lock/unlock`, `GLOBAL_STATE_CODE`, `MainLoop` QOM type.
- **Dependencies/integration:** Central glue for AIO, timers, bottom halves, object model, block-layer thread model.
- **Risks/study notes:** BQL and thread ownership rules are nuanced; misuse can deadlock or violate block-layer GS/IO API expectations.

### `sources/virtualization-containers/qemu/include/qemu/mem-reentrancy.h`
- **Purpose:** Tiny guard struct to track memory-I/O reentrancy state.
- **Important symbols/config:** `MemReentrancyGuard { bool engaged_in_io; }`.
- **Dependencies/integration:** Referenced by guarded BH creation and memory subsystem recursion protections.
- **Risks/study notes:** Boolean-only model is simple; nested/re-entrant edge cases depend on external protocol correctness.

### `sources/virtualization-containers/qemu/include/qemu/memalign.h`
- **Purpose:** Alignment-aware allocation API with matching free contract.
- **Important symbols/config:** `qemu_try_memalign`, `qemu_memalign`, `qemu_vfree`, `QEMU_AUTO_VFREE`.
- **Dependencies/integration:** Used where host/guest RAM alignment guarantees are required.
- **Risks/study notes:** Must always pair with `qemu_vfree`; mixing with `free()` can break on Windows and other hosts.

### `sources/virtualization-containers/qemu/include/qemu/memfd.h`
- **Purpose:** `memfd` constants portability + allocation helpers with seals/hugetlb support.
- **Important symbols/config:** Linux sealing flags, `qemu_memfd_create/alloc/free/check`.
- **Dependencies/integration:** Used by RAM backends and shared-memory objects; integrates with `Error **`.
- **Risks/study notes:** Feature availability is host/config-dependent; sealing semantics must match caller mutability assumptions.

### `sources/virtualization-containers/qemu/include/qemu/mmap-alloc.h`
- **Purpose:** Abstraction for RAM `mmap`/`munmap`, file-system-type probing, and map flag normalization.
- **Important symbols/config:** `qemu_ram_mmap`, `qemu_ram_munmap`, `QEMU_MAP_*`, `QemuFsType`.
- **Dependencies/integration:** Connects RAM allocation to host VM flags (`MAP_SYNC`, `NORESERVE`, shared/private, readonly).
- **Risks/study notes:** Flag combinations may silently fallback (e.g., sync mapping); alignment and guard-page assumptions must match RAM consumers.

### `sources/virtualization-containers/qemu/include/qemu/module.h`
- **Purpose:** Module initialization/loading infrastructure for built-in and DSO modules.
- **Important symbols/config:** `module_init` and typed wrappers (`block_init`, `type_init`, etc.), `module_load*`, modinfo annotation macros.
- **Dependencies/integration:** Integrates constructor registration, runtime module loader, generated modinfo DB, QOM/module deps.
- **Risks/study notes:** DSO stamp/version checks and dependency resolution are critical for runtime load reliability.

### `sources/virtualization-containers/qemu/include/qemu/mprotect.h`
- **Purpose:** Wrapper prototypes for page permission transitions.
- **Important symbols/config:** `qemu_mprotect_rw/rwx/none`.
- **Dependencies/integration:** Used in TCG/JIT and memory protection-sensitive paths.
- **Risks/study notes:** RWX transitions are security-sensitive and host-policy constrained (W^X/JIT restrictions).

### `sources/virtualization-containers/qemu/include/qemu/notify.h`
- **Purpose:** Generic notifier list framework (void-return and error-return variants).
- **Important symbols/config:** `Notifier`, `NotifierList`, `NotifierWithReturn`, add/remove/notify APIs.
- **Dependencies/integration:** Used throughout QEMU for decoupled lifecycle/event hooks.
- **Risks/study notes:** No explicit synchronization in API; notifier ordering and mutation-during-notify behavior need caller discipline.

### `sources/virtualization-containers/qemu/include/qemu/nvdimm-utils.h`
- **Purpose:** NVDIMM helper API to enumerate devices.
- **Important symbols/config:** `nvdimm_get_device_list()`.
- **Dependencies/integration:** Uses GLib `GSList`; likely consumed by NVDIMM management/reporting code.
- **Risks/study notes:** Minimal contract in header; ownership/lifetime of list elements must be checked in implementation.

### `sources/virtualization-containers/qemu/include/qemu/option.h`
- **Purpose:** Core command-line/options object model (`QemuOpts`) and typed getters/setters/parsers.
- **Important symbols/config:** `QemuOptType`, `QemuOptDesc`, `QemuOptsList`, parse/validate/iterate/convert-to-from-`QDict` APIs.
- **Dependencies/integration:** Foundation for CLI parsing across subsystems (devices, block, net, plugins, throttling).
- **Risks/study notes:** Mixed legacy/new parsing paths can be tricky; `permit_abbrev` and help-option behavior can impact UX and compatibility.

### `sources/virtualization-containers/qemu/include/qemu/option_int.h`
- **Purpose:** Internal structure layout for `QemuOpt` and `QemuOpts`.
- **Important symbols/config:** Concrete fields for parsed/raw values, source location, queues.
- **Dependencies/integration:** Complements public `option.h`; used by parser internals and validation.
- **Risks/study notes:** Internal header implies ABI not stable; callers should avoid depending on layout outside option internals.

### `sources/virtualization-containers/qemu/include/qemu/osdep.h`
- **Purpose:** Master portability shim: host includes, compatibility macros, utility APIs, shared assertions/alignment/math helpers.
- **Important symbols/config:** platform feature gating, `qemu_*` OS wrappers, alignment/rounding macros, coroutine annotations, large error-code fallback constants.
- **Dependencies/integration:** Included nearly everywhere; centralizes host abstraction for POSIX/Windows/FreeBSD/Apple/etc.
- **Risks/study notes:** Very high coupling; macro behavior differences (assert policy, MIN/MAX variants, platform fallbacks) can create subtle cross-platform bugs.

### `sources/virtualization-containers/qemu/include/qemu/path.h`
- **Purpose:** Prefix/path resolution helpers.
- **Important symbols/config:** `init_paths`, `path`.
- **Dependencies/integration:** Used for locating runtime assets/modules/data directories.
- **Risks/study notes:** Global path state initialization order likely matters.

### `sources/virtualization-containers/qemu/include/qemu/pcap.h`
- **Purpose:** PCAP file-format struct definitions/constants.
- **Important symbols/config:** `PCAP_MAGIC`, version fields, `pcap_hdr`, `pcaprec_hdr`.
- **Dependencies/integration:** Used by packet capture/tracing code.
- **Risks/study notes:** Packedness/endianness handling is external; header alone does not enforce byte-order conversion.

### `sources/virtualization-containers/qemu/include/qemu/plugin-event.h`
- **Purpose:** Enum of plugin subscription events.
- **Important symbols/config:** `enum qemu_plugin_event` with lifecycle, TB translation, syscall, interrupt/exception, etc.
- **Dependencies/integration:** Consumed by plugin core and per-CPU event mask logic.
- **Risks/study notes:** Event ID stability matters for plugin compatibility.

### `sources/virtualization-containers/qemu/include/qemu/plugin-memory.h`
- **Purpose:** Plugin-visible helper to resolve memory access into hardware address context.
- **Important symbols/config:** `qemu_plugin_hwaddr`, `tlb_plugin_lookup`.
- **Dependencies/integration:** Ties plugin callbacks to TLB/MMU translation state (`CPUState`, `MemoryRegion`, `hwaddr`).
- **Risks/study notes:** API is context-sensitive (“directly after memory op”); misuse outside instrumented access can fail.

### `sources/virtualization-containers/qemu/include/qemu/plugin.h`
- **Purpose:** Internal plugin framework contracts for parsing/loading plugins and dispatching dynamic callbacks.
- **Important symbols/config:** `QemuPluginList`, callback union/types, dynamic callback structs, TB/insn context structs, per-CPU plugin state/event mask.
- **Dependencies/integration:** Bridges CLI options, TCG instrumentation, CPU execution hooks, syscall/memory callbacks.
- **Risks/study notes:** `#ifdef CONFIG_PLUGIN` dual-mode stubs change behavior significantly; callback signatures/flags must match instrumentation context exactly.

### `sources/virtualization-containers/qemu/include/qemu/pmem.h`
- **Purpose:** Optional libpmem integration wrapper.
- **Important symbols/config:** Includes `<libpmem.h>` when enabled; otherwise stub functions assert-unreachable.
- **Dependencies/integration:** Used when persistent memory backend requires durable copy/flush operations.
- **Risks/study notes:** Stub path intentionally crashes if reached; build/runtime configuration mismatch is fatal.

### `sources/virtualization-containers/qemu/include/qemu/processor.h`
- **Purpose:** Architecture-specific `cpu_relax()` primitive for spin loops.
- **Important symbols/config:** x86 `rep; nop`, aarch64 `yield`, ppc64 HMT hint, fallback `barrier()`.
- **Dependencies/integration:** Used by lock-free/spinlock code (`thread.h` etc.).
- **Risks/study notes:** Incorrect relax semantics can hurt performance/fairness under contention.

### `sources/virtualization-containers/qemu/include/qemu/progress_meter.h`
- **Purpose:** Thread-safe progress accounting primitive (`current/total`).
- **Important symbols/config:** `ProgressMeter`, init/destroy/snapshot/work/remaining APIs.
- **Dependencies/integration:** Embedded in job framework and other long-running operations.
- **Risks/study notes:** Accuracy depends on caller’s progress model; lock granularity is simple but adds contention under high-frequency updates.

### `sources/virtualization-containers/qemu/include/qemu/qdist.h`
- **Purpose:** Numeric distribution collector and pretty-printer with optional binning/formatting.
- **Important symbols/config:** `qdist_entry`, `qdist`, `QDIST_PR_*` flags, stats/query/print APIs.
- **Dependencies/integration:** Utility for profiling/statistics reporting (also used by `qht` stats).
- **Risks/study notes:** Stores raw sample keys until print-time binning, which may be memory-heavy for highly unique inputs.

### `sources/virtualization-containers/qemu/include/qemu/qemu-print.h`
- **Purpose:** Unified printing helpers for stream vs monitor contexts.
- **Important symbols/config:** `qemu_printf`, `qemu_fprintf`, `va_list` variants.
- **Dependencies/integration:** Central output abstraction for tools/monitor-aware commands.
- **Risks/study notes:** Caller still responsible for format correctness and destination semantics.

### `sources/virtualization-containers/qemu/include/qemu/qemu-progress.h`
- **Purpose:** Lightweight user-facing progress display API.
- **Important symbols/config:** `qemu_progress_init/end/print`.
- **Dependencies/integration:** Separate from `ProgressMeter`; likely UI/CLI progress output layer.
- **Risks/study notes:** Header exposes little policy; update cadence and thread-safety expectations must be verified in implementation.

### `sources/virtualization-containers/qemu/include/qemu/qht.h`
- **Purpose:** Concurrent hash table API optimized for RCU readers and serialized writers.
- **Important symbols/config:** `struct qht`, mode flags, insert/lookup/remove/reset/resize/iterate, `qht_stats`.
- **Dependencies/integration:** Depends on `seqlock`, `thread`, `qdist`; suited to high-read concurrency internal indexes.
- **Risks/study notes:** RCU lifetime rules are strict (removed objects must survive grace period); hash/compare consistency is mandatory.

### `sources/virtualization-containers/qemu/include/qemu/qsp.h`
- **Purpose:** Synchronization profiler control/reporting API.
- **Important symbols/config:** `qsp_report`, enable/disable/reset, sort criteria enum.
- **Dependencies/integration:** Included via `thread.h`; hooks lock operations for profiling.
- **Risks/study notes:** Profiling overhead and lock-path indirection may impact timing-sensitive workloads.

### `sources/virtualization-containers/qemu/include/qemu/qtree.h`
- **Purpose:** `QTree` compatibility layer: either imported GTree implementation or direct GLib wrappers.
- **Important symbols/config:** `q_tree_*` APIs, `HAVE_GLIB_WITH_SLICE_ALLOCATOR` switch.
- **Dependencies/integration:** Avoids GLib slice allocator issues around fork on older GLib versions.
- **Risks/study notes:** Dual implementation path increases testing matrix; TODO indicates eventual removal when minimum GLib increases.

### `sources/virtualization-containers/qemu/include/qemu/queue.h`
- **Purpose:** Core intrusive container macros (QLIST/QSLIST/QSIMPLEQ/QTAILQ + raw variants).
- **Important symbols/config:** extensive insert/remove/iterate macros, atomic variants for some SLIST ops.
- **Dependencies/integration:** Ubiquitous foundational infrastructure for object lists/queues.
- **Risks/study notes:** Macro-heavy API is powerful but unsafe on type mistakes; mutation while iterating requires SAFE variants.

### `sources/virtualization-containers/qemu/include/qemu/range.h`
- **Purpose:** 64-bit interval helpers with empty-range encoding and overlap/contain/union operations.
- **Important symbols/config:** `Range`, `range_empty`, init/set/extend/compare/inverse helpers.
- **Dependencies/integration:** Uses bitops and GLib list APIs for range list operations.
- **Risks/study notes:** Empty/non-empty invariant is nontrivial; some helper behavior is undefined for wrapping ranges.

### `sources/virtualization-containers/qemu/include/qemu/ratelimit.h`
- **Purpose:** Simple rate-limiter over time slices, computing delay for next dispatch.
- **Important symbols/config:** `RateLimit`, `ratelimit_calculate_delay`, `ratelimit_set_speed`.
- **Dependencies/integration:** Uses realtime clock + mutex guard (`QEMU_LOCK_GUARD`); useful for log/event/network throttling.
- **Risks/study notes:** Floating-point slice extension math and realtime clock behavior can affect precision under heavy burst patterns.

### `sources/virtualization-containers/qemu/include/qemu/rcu.h`
- **Purpose:** Userspace RCU API for QEMU: read-side critical sections, grace-period sync, deferred free callbacks.
- **Important symbols/config:** `rcu_read_lock/unlock`, `synchronize_rcu`, `call_rcu`, thread registration, force-RCU notifiers.
- **Dependencies/integration:** Integrates atomics, membarrier abstraction, TLS, notifier/event infrastructure.
- **Risks/study notes:** Every participating thread must register/unregister correctly; callback field-offsetof constraints in macros are strict.

### `sources/virtualization-containers/qemu/include/qemu/rcu_queue.h`
- **Purpose:** RCU-aware queue/list macros built atop `queue.h` + atomic RCU accessors.
- **Important symbols/config:** `*_RCU` variants for QLIST/QSIMPLEQ/QTAILQ/QSLIST operations.
- **Dependencies/integration:** Complements `rcu.h` for concurrent read-mostly container access.
- **Risks/study notes:** Correct use requires RCU read-side critical sections and proper grace-period reclamation externally.

### `sources/virtualization-containers/qemu/include/qemu/readline.h`
- **Purpose:** Internal readline state machine API (editing, history, completions, prompt handling).
- **Important symbols/config:** `ReadLineState`, callback typedefs, constants (`READLINE_*` limits), start/restart/handle-byte APIs.
- **Dependencies/integration:** Used by monitor/interactive consoles.
- **Risks/study notes:** Fixed-size buffers and completion/history caps must be respected to avoid truncation/UX surprises.

### `sources/virtualization-containers/qemu/include/qemu/reserved-region.h`
- **Purpose:** Helper for inserting prioritized reserved memory regions into sorted lists.
- **Important symbols/config:** `resv_region_list_insert`.
- **Dependencies/integration:** Depends on `system/memory.h` `ReservedRegion` type; likely used in memory map composition.
- **Risks/study notes:** Overlap resolution policy (“new region wins”) can mask previous reservations if caller ordering is wrong.

### `sources/virtualization-containers/qemu/include/qemu/s390x_pci_mmio.h`
- **Purpose:** s390x-specific MMIO accessors for PCI I/O widths.
- **Important symbols/config:** `s390x_pci_mmio_read/write_{8,16,32,64}` gated by `__s390x__`.
- **Dependencies/integration:** Architecture-specific low-level device access path.
- **Risks/study notes:** Availability only on s390x; portability callers need guards or abstraction.

### `sources/virtualization-containers/qemu/include/qemu/selfmap.h`
- **Purpose:** Parse current process memory map (`/proc/self/maps`) into interval-tree nodes.
- **Important symbols/config:** `MapInfo`, `read_self_maps`, `free_self_maps`.
- **Dependencies/integration:** Uses interval tree + POSIX inode/dev info; supports introspection/debug/safety checks.
- **Risks/study notes:** Linux `/proc` dependency; returned `path`/node lifetime managed by tree-free API.

### `sources/virtualization-containers/qemu/include/qemu/seqlock.h`
- **Purpose:** Seqlock primitive for lockless readers with writer serialization.
- **Important symbols/config:** `QemuSeqLock`, `seqlock_write_*`, `seqlock_read_begin/retry`, lockable-integrated lock/unlock wrappers.
- **Dependencies/integration:** Uses atomics, memory barriers, and polymorphic lock abstraction.
- **Risks/study notes:** Readers must retry on sequence change; writer-side external locking is required for writer-writer exclusion.

### `sources/virtualization-containers/qemu/include/qemu/sockets.h`
- **Purpose:** Cross-platform socket helpers and address parsing/conversion APIs.
- **Important symbols/config:** `qemu_socket*`, `qemu_send_full`, `socket_parse/listen/connect`, UNIX/INET helpers, QAPI `SocketAddress` conversions.
- **Dependencies/integration:** Bridges low-level fd/socket operations with QAPI socket objects and monitor-configured endpoints.
- **Risks/study notes:** Some helpers are blocking-only (`qemu_send_full`); legacy IPv4-only APIs remain and should be avoided for new code.

### `sources/virtualization-containers/qemu/include/qemu/sys_membarrier.h`
- **Purpose:** Process-global memory barrier abstraction with optional Linux `membarrier` optimization.
- **Important symbols/config:** `smp_mb_global_init`, `smp_mb_global`, `smp_mb_placeholder`.
- **Dependencies/integration:** Used by synchronization primitives (notably RCU) to trade fast-side barriers for slow-side global barrier when supported.
- **Risks/study notes:** Behavior changes by `CONFIG_MEMBARRIER`; correctness depends on pairing assumptions across fast/slow paths.

### `sources/virtualization-containers/qemu/include/qemu/systemd.h`
- **Purpose:** systemd socket activation detection helper.
- **Important symbols/config:** `FIRST_SOCKET_ACTIVATION_FD`, `check_socket_activation`.
- **Dependencies/integration:** Startup/network service integration for pre-opened listener FDs.
- **Risks/study notes:** Relies on environment variable protocol; caller must validate and consume expected FD range safely.

### `sources/virtualization-containers/qemu/include/qemu/target-info-impl.h`
- **Purpose:** Canonical runtime `TargetInfo` structure definition for target identity/capabilities.
- **Important symbols/config:** fields for name/arch/endianness/page bits/cpu type/machine interface, `target_info()`.
- **Dependencies/integration:** Tied to QAPI enums (`SysEmuTarget`, `EndianMode`) and machine/type discovery.
- **Risks/study notes:** Runtime metadata must stay consistent with compile-time target constants.

### `sources/virtualization-containers/qemu/include/qemu/target-info-init.h`
- **Purpose:** Registration/initialization macros for `TargetInfo` (direct function for user-only, QOM type for system mode).
- **Important symbols/config:** `DEFINE_TARGET_INFO_TYPE`, `target_info_init(ti_var)` macro variants.
- **Dependencies/integration:** Uses module init and QOM type registration for per-target exposure.
- **Risks/study notes:** Macro path depends on `COMPILING_PER_TARGET` and `CONFIG_USER_ONLY`; wrong mode assumptions can break target discovery.

### `sources/virtualization-containers/qemu/include/qemu/target-info-qapi.h`
- **Purpose:** QAPI-typed getters for target architecture and endianness.
- **Important symbols/config:** `target_arch()`, `target_endian_mode()`.
- **Dependencies/integration:** Thin API layer over `TargetInfo` for QAPI-friendly consumers.
- **Risks/study notes:** Narrow API surface; other target attributes require native API/header path.

### `sources/virtualization-containers/qemu/include/qemu/target-info-qom.h`
- **Purpose:** QOM wrapper types for exposing target info in object model.
- **Important symbols/config:** `TYPE_TARGET_INFO`, `TargetInfoQom`, `TargetInfoQomClass`, `target_info_qom_set_target`.
- **Dependencies/integration:** Connects static target metadata with QOM class data.
- **Risks/study notes:** Class-data wiring must be correct for multi-target binaries.

### `sources/virtualization-containers/qemu/include/qemu/target-info.h`
- **Purpose:** Native convenience getters for target properties and arch-family predicates.
- **Important symbols/config:** `target_name`, `target_long_bits`, `target_*` arch checks (`arm`, `ppc`, `s390x`, etc.).
- **Dependencies/integration:** Common code helper for target-conditional behavior.
- **Risks/study notes:** Header warns most common code should avoid target-endianness checks unless truly necessary.

### `sources/virtualization-containers/qemu/include/qemu/thread-context.h`
- **Purpose:** QOM object managing a dedicated thread context and command synchronization primitives.
- **Important symbols/config:** `ThreadContext` fields (`thread`, semaphores, mutex, command slots, affinity bitmap), `thread_context_create_thread`.
- **Dependencies/integration:** Uses QEMU threading primitives and machine QAPI typing.
- **Risks/study notes:** Internal command protocol fields imply strict sequencing; misuse can deadlock context thread.

### `sources/virtualization-containers/qemu/include/qemu/thread-posix.h`
- **Purpose:** POSIX backing struct layouts for QEMU thread primitives.
- **Important symbols/config:** `QemuMutex`, `QemuRecMutex`, `QemuCond`, `QemuSemaphore`, `QemuThread`.
- **Dependencies/integration:** Included by portable `thread.h` on non-Windows.
- **Risks/study notes:** Debug fields (`CONFIG_DEBUG_MUTEX`) and initialization flags require consistent lifecycle handling in implementations.

### `sources/virtualization-containers/qemu/include/qemu/thread-win32.h`
- **Purpose:** Windows backing struct layouts for QEMU thread primitives.
- **Important symbols/config:** SRW/CRITICAL_SECTION/CONDITION_VARIABLE/HANDLE-backed types, `qemu_thread_get_handle`.
- **Dependencies/integration:** Included by `thread.h` on Windows.
- **Risks/study notes:** Joinable-thread handle validity caveat is explicit; API parity with POSIX is partial by necessity.

### `sources/virtualization-containers/qemu/include/qemu/thread.h`
- **Purpose:** Cross-platform threading/sync API plus spinlocks, events, semaphores, thread lifecycle, and profiler hook indirection.
- **Important symbols/config:** `qemu_mutex_*`, `qemu_cond_*`, `qemu_thread_*`, `QemuEvent`, function-pointer indirection for QSP, spinlock inline implementation.
- **Dependencies/integration:** Central concurrency substrate used by nearly all subsystems.
- **Risks/study notes:** Mixed macro/function indirection and recursive inline wrappers are nontrivial; lock API semantics (including BQL integration elsewhere) must be followed carefully.

### `sources/virtualization-containers/qemu/include/qemu/throttle-options.h`
- **Purpose:** Canonical throttle option key strings and reusable `QemuOptDesc` macro block.
- **Important symbols/config:** `QEMU_OPT_*` throttle keys, `THROTTLE_OPT_PREFIX`, `THROTTLE_OPTS`.
- **Dependencies/integration:** Plugs into option parser lists to expose CLI/QMP throttle parameters.
- **Risks/study notes:** Macro-generated descriptor list is convenient but brittle if duplicated/edited inconsistently across call sites.

### `sources/virtualization-containers/qemu/include/qemu/throttle.h`
- **Purpose:** Leaky-bucket I/O throttling framework for read/write ops and bytes.
- **Important symbols/config:** `LeakyBucket`, `ThrottleConfig`, `ThrottleState`, `ThrottleTimers`, scheduling/accounting/config conversion APIs.
- **Dependencies/integration:** Uses timers, AIO context, QAPI `ThrottleLimits`; core of block I/O rate limiting.
- **Risks/study notes:** Multiple coupled buckets (total/read/write, ops/bps) and burst semantics are complex; validation (`throttle_is_valid`) is essential.

### `sources/virtualization-containers/qemu/include/qemu/timed-average.h`
- **Purpose:** Rolling timed-average/min/max/sum tracker using two overlapping windows.
- **Important symbols/config:** `TimedAverageWindow`, `TimedAverage`, init/account/query APIs.
- **Dependencies/integration:** Depends on QEMU clock types; useful for smoothed metrics in throttling/perf reporting.
- **Risks/study notes:** Two-window approximation behavior depends on period choice and update cadence; sparse updates can skew interpretation.

