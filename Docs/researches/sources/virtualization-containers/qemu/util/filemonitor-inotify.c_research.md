# Research: sources/virtualization-containers/qemu/util/filemonitor-inotify.c

Source group: `group-037014-e5b7f60a0b22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/util/fdmon-io_uring.c`
- **Purpose:** `io_uring`-based FD monitoring backend for `AioContext`, handling poll add/remove and timeouts with batched SQ/CQ processing.
- **Important symbols/config:** `FDMON_IO_URING_*` flags, `fdmon_io_uring_ops`, `fill_sq_ring()`, `process_cq_ring()`, `fdmon_io_uring_wait()`, ring size `FDMON_IO_URING_ENTRIES=128`.
- **Dependencies:** liburing APIs, GLib source fd integration, QEMU atomics/RCU lists, deferred callbacks, tracing.
- **Integration role:** Alternative `FDMonOps` backend selected by setup; bridges kernel CQEs into QEMU ready handlers and custom `CqeHandler` callbacks.
- **Risks/study notes:** Complex delete lifecycle (ADD/REMOVE async races) uses sticky flags and delayed free list insertion; correctness depends on single-threaded SQ/CQ mutation discipline and flag atomicity.

### `sources/virtualization-containers/qemu/util/fdmon-poll.c`
- **Purpose:** Baseline `poll/ppoll` FD monitor backend (with GLib fallback behavior).
- **Important symbols/config:** TLS arrays `pollfds/nodes`, `fdmon_poll_wait()`, runtime epoll upgrade path via `fdmon_epoll_try_upgrade()`, `fdmon_poll_ops`.
- **Dependencies:** `qemu_poll_ns`, GLib `GSource` poll registration APIs, RCU traversal of `aio_handlers`.
- **Integration role:** Default/compat backend and downgrade target; feeds ready handlers from poll revents.
- **Risks/study notes:** Thread-local reusable buffers avoid allocations but require `npfd` invariants; careful with source-destroy window (`g_source_is_destroyed`) to avoid GLib assertions.

### `sources/virtualization-containers/qemu/util/fifo8.c`
- **Purpose:** Generic byte FIFO as circular buffer, with push/pop/peek and bulk operations.
- **Important symbols/config:** `Fifo8` fields (`data/capacity/head/num`), `fifo8_peekpop_bufptr()`, `vmstate_fifo8` migration schema.
- **Dependencies:** GLib allocators, VMState serialization macros.
- **Integration role:** Reusable utility for device/model buffering plus migration state persistence.
- **Risks/study notes:** API is assert-heavy (capacity/underflow assumptions); wraparound logic is central and worth testing for boundary lengths.

### `sources/virtualization-containers/qemu/util/filemonitor-inotify.c`
- **Purpose:** Linux file monitoring implementation using `inotify`.
- **Important symbols/config:** `QFileMonitor`, per-dir `QFileMonitorDir`, watch IDs `(inotify_id<<32)|next_file_id`, event mapping to `QFILE_MONITOR_EVENT_*`.
- **Dependencies:** inotify syscalls, GLib hash tables/arrays/idle callbacks, QEMU fd handlers and mutexes.
- **Integration role:** Enables host file change notifications for block/system features when `CONFIG_INOTIFY1` is enabled.
- **Risks/study notes:** Callbacks run under monitor lock; long user callbacks can block event processing. Rename events are normalized to create/delete (semantic simplification).

### `sources/virtualization-containers/qemu/util/filemonitor-stub.c`
- **Purpose:** Non-Linux/no-inotify stub implementation.
- **Important symbols/config:** All public APIs return unavailable errors or no-op.
- **Dependencies:** QAPI `Error`.
- **Integration role:** Build-time portability fallback preserving API shape.
- **Risks/study notes:** Callers must handle `qemu_file_monitor_new()/add_watch()` failures cleanly on unsupported hosts.

### `sources/virtualization-containers/qemu/util/getauxval.c`
- **Purpose:** Portable `qemu_getauxval()` wrapper/fallback for auxiliary vector access.
- **Important symbols/config:** `CONFIG_GETAUXVAL`, Linux `/proc/self/auxv` parser fallback, `CONFIG_ELF_AUX_INFO`, final `ENOSYS` fallback.
- **Dependencies:** libc `getauxval`/`elf_aux_info`, file I/O on Linux fallback path.
- **Integration role:** Central auxv retrieval abstraction for host capability logic.
- **Risks/study notes:** Linux fallback caches parsed auxv in static pointer and uses expanding reads; on missing keys sets `errno=ENOENT`.

### `sources/virtualization-containers/qemu/util/guest-random.c`
- **Purpose:** Guest-visible random byte generation with deterministic and replay-aware modes.
- **Important symbols/config:** TLS `thread_rand`, global `deterministic`, `qemu_guest_getrandom()`, seed split (`part1/part2`), `qemu_guest_random_seed_main()`.
- **Dependencies:** GLib `GRand`, crypto random backend, replay core.
- **Integration role:** Provides consistent entropy behavior across normal, record, and replay executions.
- **Risks/study notes:** Deterministic mode is explicit and thread-seeding-sensitive; replay mode overrides source and must stay byte-for-byte stable.

### `sources/virtualization-containers/qemu/util/hbitmap.c`
- **Purpose:** Hierarchical bitmap with fast sparse iteration, range set/reset, serialization, merge, hashing.
- **Important symbols/config:** `HBitmap` multi-level `levels[]`, iterators (`hbitmap_iter_*`), `granularity`, `meta` bitmap propagation, sentinel bit in level 0.
- **Dependencies:** bit ops/count intrinsics, endian conversion helpers, crypto hash.
- **Integration role:** Core dirty-tracking primitive for block/migration workflows.
- **Risks/study notes:** Many alignment/size invariants via asserts; granularity affects semantics deeply; truncate/deserialize paths must preserve count and upper-level consistency.

### `sources/virtualization-containers/qemu/util/hexdump.c`
- **Purpose:** Hex/ascii dump helpers for buffers and line formatting.
- **Important symbols/config:** `qemu_hexdump_line()`, `qemu_hexdump()`, `qemu_hexdump_to_buffer()`.
- **Dependencies:** GLib `GString`, overflow helpers (`umul64_overflow`, `uadd64_overflow`).
- **Integration role:** Diagnostic output utility used across subsystems.
- **Risks/study notes:** Buffer-size assertions in `qemu_hexdump_to_buffer()` enforce caller correctness.

### `sources/virtualization-containers/qemu/util/host-utils.c`
- **Purpose:** Host arithmetic helpers (wide multiply/divide/shift), especially when native 128 support is absent.
- **Important symbols/config:** `mulu64/muls64`, `divu128/divs128`, `urshift/ulshift`, `divu256/divs256`.
- **Dependencies:** `int128` helper API, bit-scan and low-level division primitives.
- **Integration role:** Shared math backend for emulation/TCG and utility code.
- **Risks/study notes:** Division paths rely on normalization and sign-fixup correctness; edge cases around zero divisors and shift masking are critical.

### `sources/virtualization-containers/qemu/util/id.c`
- **Purpose:** ID validation and internal auto-ID generation.
- **Important symbols/config:** `id_wellformed()`, `id_generate()`, subsystem prefixes (`qdev/block/chr/net`), reserved special char `#`.
- **Dependencies:** QEMU ctype helpers, GLib random/string formatting.
- **Integration role:** Provides consistent identifier rules and autogenerated internal IDs.
- **Risks/study notes:** Generated IDs intentionally fail `id_wellformed()` (prefixed with `#`); callers should not assume user-visible format.

### `sources/virtualization-containers/qemu/util/int128.c`
- **Purpose:** Software 128-bit div/rem for toolchains without native `__int128`.
- **Important symbols/config:** `divrem128()` core; exported `int128_divu/remu/divs/rems`; alternate direct path for `CONFIG_TCG_INTERPRETER`.
- **Dependencies:** `host-utils` 128/64 division helpers, `Int128` primitives.
- **Integration role:** Fills arithmetic gaps for portability in TCG/util code.
- **Risks/study notes:** Preconditions (nonzero divisor, valid quotient pointer) are assumed internally; signed wrappers depend on correct sign conversion.

### `sources/virtualization-containers/qemu/util/interval-tree.c`
- **Purpose:** Augmented red-black interval tree (Linux-derived) plus internal RB implementation.
- **Important symbols/config:** RB color/parent packing, `interval_tree_insert/remove/iter_first/iter_next`, `subtree_last` augmentation callbacks.
- **Dependencies:** QEMU atomics; lockless-read safety patterns (`qatomic_set/read`).
- **Integration role:** Efficient overlap queries for range-lock/range-tracking style users.
- **Risks/study notes:** Lockless lookup guarantees are limited (may miss nodes during rotation but should not loop/crash); writer ordering constraints are essential.

### `sources/virtualization-containers/qemu/util/iov.c`
- **Purpose:** I/O vector manipulation, copying, slicing, send/recv, compare, cloning, trimming.
- **Important symbols/config:** `iov_*` primitives, `qemu_iovec_*` API, `iov_send_recv_with_flags()`, overlap-preserving `qemu_iovec_clone()`, undoable discards.
- **Dependencies:** sockets/syscalls, GLib allocators, hexdump utility, zero-check helper.
- **Integration role:** Core scatter-gather utility for networking/block/coroutine I/O paths.
- **Risks/study notes:** Pointer arithmetic on `iov_base` requires careful bounds assumptions; partial send/recv loops and `EAGAIN` behavior matter for nonblocking correctness.

### `sources/virtualization-containers/qemu/util/iova-tree.c`
- **Purpose:** Interval-like map allocator/lookup over IOVA (and GPA variant) using `GTree`.
- **Important symbols/config:** overlap comparator returning 0 on intersection, `iova_tree_alloc_map()` hole search, error codes `IOVA_ERR_*`.
- **Dependencies:** GLib `GTree`, `DMAMap`/IOMMU permission types.
- **Integration role:** Manages DMA mapping address-space allocations and overlap checks.
- **Risks/study notes:** Comparator semantics are non-total by design (overlap-equality); allocation search is linear over tree traversal order and has TODO for better node APIs.

### `sources/virtualization-containers/qemu/util/keyval.c`
- **Purpose:** Parser for `KEY=VALUE,...` syntax into nested `QDict/QList` structures with help-option support.
- **Important symbols/config:** `keyval_parse_one()`, `keyval_listify()`, `keyval_merge()`, implied-key sugar, escaped comma syntax `,,`.
- **Dependencies:** QAPI/QObject (`QDict`, `QList`, `QString`), name parser (`parse_qapi_name`), error APIs.
- **Integration role:** Front-end option parsing bridge from CLI-style strings to typed visitors.
- **Risks/study notes:** Mixed object/list key usage and sparse list indexes are hard errors; scalars are strings only, so downstream conversion behavior is important.

### `sources/virtualization-containers/qemu/util/lockcnt.c`
- **Purpose:** Combined refcount+lock primitive with futex fast/slow paths, plus mutex fallback.
- **Important symbols/config:** Futex state bits (`FREE/LOCKED/WAITING`) + count in upper bits; APIs `inc/dec/dec_and_lock/lock/unlock`.
- **Dependencies:** atomics, futex helpers (`HAVE_FUTEX`) or `QemuMutex`.
- **Integration role:** Synchronization primitive used where lock elision around nonzero counts is desired.
- **Risks/study notes:** Futex path is subtle; wake propagation after inherited wait state is critical to avoid lost wakeups/starvation.

### `sources/virtualization-containers/qemu/util/log.c`
- **Purpose:** Global/per-thread logging subsystem, log mask parsing, debug address filters.
- **Important symbols/config:** `qemu_set_log_*`, `qemu_log_trylock*`, `LOG_PER_THREAD`, RCU-protected `global_file`, `qemu_str_to_log_mask()`, `qemu_set_dfilter_ranges()`.
- **Dependencies:** GLib, RCU, thread cleanup notifiers, trace control.
- **Integration role:** Central runtime logging control for emulation/debug/trace output.
- **Risks/study notes:** Per-thread log filename template rules (`%d`) are strict/immutable after activation; global file switch uses RCU deferred close to avoid UAF.

### `sources/virtualization-containers/qemu/util/main-loop.c`
- **Purpose:** Main event loop bootstrap and wait cycle integrating AIO, GLib, timers, and signal handling.
- **Important symbols/config:** `qemu_init_main_loop()`, `main_loop_wait()`, `os_host_main_loop_wait()` (POSIX/Windows variants), signalfd path, notifier hooks.
- **Dependencies:** AioContext, GLib main context, timers/icount/replay, BQL/replay mutex, platform signal/select/poll APIs.
- **Integration role:** Core system loop driving fd events, BHs, timers, and I/O handler context.
- **Risks/study notes:** Lock/unlock ordering around poll (`bql_unlock`, replay mutex) is correctness-critical; signal delivery differs by platform and signalfd availability.

### `sources/virtualization-containers/qemu/util/memalign.c`
- **Purpose:** Portable aligned allocation wrappers with unified zero-size behavior.
- **Important symbols/config:** `qemu_try_memalign()`, `qemu_memalign()` (abort on failure), `qemu_vfree()`.
- **Dependencies:** platform alloc APIs (`posix_memalign`, `_aligned_malloc`, etc.), power-of-two checks.
- **Integration role:** Shared allocator for alignment-sensitive buffers.
- **Risks/study notes:** `qemu_memalign()` is fatal-on-failure; callers needing recovery must use `qemu_try_memalign()`.

### `sources/virtualization-containers/qemu/util/memfd.c`
- **Purpose:** memfd creation/allocation utilities with seals/hugetlb support and fallback shared-memory allocation.
- **Important symbols/config:** `qemu_memfd_create()`, `qemu_memfd_alloc/free`, capability checks `qemu_memfd_alloc_check()` and `qemu_memfd_check()`.
- **Dependencies:** Linux `memfd_create`, `fcntl` seals, `mmap`, tmpfile fallback, host-utils bit ops.
- **Integration role:** Backend for shared-memory objects where anonymous fd-backed mappings are preferred.
- **Risks/study notes:** Sealing/hugetlb constraints validated; fallback path may lose sealing guarantees (best-effort semantics).

### `sources/virtualization-containers/qemu/util/meson.build`
- **Purpose:** Build wiring for `util/` sources by OS/features (`have_block`, `CONFIG_INOTIFY1`, `linux_io_uring`, etc.).
- **Important symbols/config:** Conditional inclusion of `fdmon-*`, `filemonitor-*`, `main-loop.c`, `hbitmap/iov/iova-tree`, platform thread/oslib variants.
- **Dependencies:** Meson feature variables and host config data.
- **Integration role:** Defines which utility backends compile for a given target matrix.
- **Risks/study notes:** Feature gating directly controls runtime behavior availability (e.g., stub vs inotify, poll vs io_uring).

### `sources/virtualization-containers/qemu/util/mmap-alloc.c`
- **Purpose:** Host RAM mapping helper with alignment, guard page, hugepage/page-size awareness, and map flag handling.
- **Important symbols/config:** `qemu_ram_mmap/munmap`, `qemu_fd_getfs/getpagesize`, `QEMU_MAP_*` flags, `MAP_SYNC` compatibility fallback.
- **Dependencies:** `mmap/munmap`, `fstatfs`, Linux overcommit settings, host page-size helpers.
- **Integration role:** Underpins file/anonymous RAM backing setup in memory backends.
- **Risks/study notes:** `MAP_NORESERVE` may be ineffective/forbidden depending on kernel overcommit mode; mapping behavior differs by filesystem and arch (notably ppc64).

### `sources/virtualization-containers/qemu/util/module.c`
- **Purpose:** Module init registry and dynamic module loading infrastructure.
- **Important symbols/config:** `register_module_init()`, `module_call_init()`, DSO loader `module_load_dso()`, dependency/arch filtering via `QemuModinfo`.
- **Dependencies:** GLib `GModule` when `CONFIG_MODULES`, config path relocation, optional upgrade/version logic.
- **Integration role:** Enables optional component loading and deferred init hooks.
- **Risks/study notes:** Loaded-module dedup + dependency recursion handled explicitly; per-build stamp check prevents ABI-mismatched module loading.

### `sources/virtualization-containers/qemu/util/notify.c`
- **Purpose:** Lightweight notifier list primitives (with and without return status).
- **Important symbols/config:** add/remove/init/notify APIs for `NotifierList` and `NotifierWithReturnList`.
- **Dependencies:** QEMU intrusive list macros.
- **Integration role:** Generic callback fanout utility used across subsystems.
- **Risks/study notes:** Uses `FOREACH_SAFE`, so removal during notification is supported; ordering is insertion-head based.

### `sources/virtualization-containers/qemu/util/nvdimm-utils.c`
- **Purpose:** Collect machine-tree NVDIMM devices into a list.
- **Important symbols/config:** recursive `nvdimm_device_list()`, public `nvdimm_get_device_list()`.
- **Dependencies:** QOM object tree traversal, dynamic cast to `TYPE_NVDIMM`.
- **Integration role:** Utility query helper for NVDIMM-related management flows.
- **Risks/study notes:** Returns heap list ownership to caller; caller must free list container to avoid leaks.

