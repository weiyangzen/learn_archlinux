# Research: sources/virtualization-containers/qemu/include/qemu/co-shared-resource.h

Source group: `group-036447-1a5ba1d160f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/qemu/accel.h`
- Purpose: Public interface for QEMU accelerator backends (TCG/KVM/HVF/etc.) and lifecycle hooks.
- Important symbols/configuration: `AccelState`, `AccelClass`, QOM type macros (`TYPE_ACCEL`, `ACCEL_*`), init hooks (`accel_init_machine`, `accel_setup_post`), CPU hooks (`accel_cpu_instance_init`, `accel_cpu_common_realize/unrealize`), debug stepping capability query.
- Dependencies: QOM (`qom/object.h`), machine/CPU types via forward declarations, hwaddr types.
- Integration role: Central abstraction layer between machine/CPU core logic and selected accelerator implementation.
- Risks: Call-order sensitivity (pre/post setup hooks), accelerator-specific CPU realize behavior, backend mismatch when resolving `current_accel`.
- Study notes: Trace implementations of each hook in accel backends and where `current_accel()` is set during startup.

## `sources/virtualization-containers/qemu/include/qemu/aio-wait.h`
- Purpose: Synchronous wait helper on top of asynchronous `AioContext` polling.
- Important symbols/configuration: `AioWait`, global `global_aio_wait`, `AIO_WAIT_WHILE_INTERNAL`, `aio_wait_kick`, `aio_wait_bh_oneshot`, `in_aio_context_home_thread`.
- Dependencies: `qemu/aio.h`, main loop APIs, atomics and memory barriers.
- Integration role: Bridges blocking-style control flow in main loop with IOThread-executed async work.
- Risks: Deadlock if used between IOThreads; missed wakeups if `aio_wait_kick()` contract violated; lock/thread ownership assumptions must hold.
- Study notes: Understand memory-order pairing (`smp_mb__after_rmw` with `aio_wait_kick`) and legal caller-thread matrix.

## `sources/virtualization-containers/qemu/include/qemu/aio.h`
- Purpose: Core asynchronous event-loop API (`AioContext`) for fd monitoring, BHs, timers, coroutines, thread pool, optional io_uring.
- Important symbols/configuration: `AioContext` struct fields, `FDMonOps`, BH APIs (`aio_bh_*`, `qemu_bh_*`), polling (`aio_poll`), fd/event notifier registration, coroutine scheduling (`aio_co_*`), poll/aio/thread-pool tuning setters, `CONFIG_LINUX_IO_URING` paths.
- Dependencies: coroutine core, event notifiers, lock/count primitives, timers, GLib source integration, optional Linux AIO/io_uring.
- Integration role: One of QEMU’s most central runtime subsystems; drives I/O progress and callback dispatch across main loop and IOThreads.
- Risks: Concurrency complexity (`list_lock`, `notify_me`, notifier state), callback lifetime/order pitfalls, context-affinity mistakes with coroutine migration/scheduling.
- Study notes: Map poll cycle phases (prepare/wait/dispatch), then inspect how block layer and chardevs attach handlers.

## `sources/virtualization-containers/qemu/include/qemu/aiocb.h`
- Purpose: Base type for asynchronous block I/O control blocks.
- Important symbols/configuration: `BlockAIOCB`, `AIOCBInfo` (`cancel_async`, `aiocb_size`), refcount helpers (`qemu_aio_ref/unref`), allocation (`qemu_aio_get`).
- Dependencies: block layer types (`BlockDriverState`, completion callbacks).
- Integration role: Common lifetime/cancel framework for block async requests across block drivers.
- Risks: Refcount misuse, async cancel semantics varying by backend.
- Study notes: Check concrete block drivers’ `AIOCBInfo` implementations for cancellation guarantees.

## `sources/virtualization-containers/qemu/include/qemu/async-teardown.h`
- Purpose: Linux-gated init entrypoint for asynchronous teardown logic.
- Important symbols/configuration: `init_async_teardown()` under `CONFIG_LINUX`.
- Dependencies: build-time platform config.
- Integration role: Optional platform-specific shutdown/cleanup path.
- Risks: Hidden behavior because interface is minimal; compile-time exclusion on non-Linux.
- Study notes: Read `util`/platform implementation to see teardown trigger points.

## `sources/virtualization-containers/qemu/include/qemu/atomic.h`
- Purpose: QEMU-wide atomic and memory-ordering primitives over C11/GCC builtins.
- Important symbols/configuration: barriers (`smp_mb`, `smp_rmb`, `smp_wmb`), relaxed/acquire/release helpers, RCU read/set helpers, seq-cst RMW macros (`qatomic_*`), architecture/sanitizer-specific overrides.
- Dependencies: `compiler.h`; host/compiler support for `__atomic_*`.
- Integration role: Foundation for lock-free/shared-state code across subsystems.
- Risks: Incorrect ordering choice causes rare races; macro misuse with oversized types blocked via `qemu_build_assert`.
- Study notes: Pair this header with `docs/devel/atomics.rst`; identify where `smp_mb__before/after_rmw` is required.

## `sources/virtualization-containers/qemu/include/qemu/atomic128.h`
- Purpose: 128-bit atomic support abstraction with host-specific fallbacks.
- Important symbols/configuration: `CONFIG_ATOMIC128_OPT`, `CONFIG_ATOMIC128`, inclusion of `host/atomic128-cas.h.inc` and `host/atomic128-ldst.h.inc`.
- Dependencies: `atomic.h`, `int128.h`, compiler optimization behavior.
- Integration role: Enables large atomic guest-memory operations in portable way.
- Risks: Compiler/version quirks around alignment and inlining; correctness depends on host-specific include implementations.
- Study notes: Inspect selected host include files to confirm which operations are lock-free vs emulated.

## `sources/virtualization-containers/qemu/include/qemu/audio-capture.h`
- Purpose: Capture-stream attachment API for audio backends.
- Important symbols/configuration: `CaptureState`, `capture_ops`, `audio_be_add_capture`, `audio_be_del_capture`.
- Dependencies: `audio.h` backend/voice types.
- Integration role: Lets consumers tap output stream data and lifecycle notifications.
- Risks: Callback lifecycle ordering (`destroy`) and backend-specific capture behavior.
- Study notes: Follow backend class `add_capture/del_capture` implementations.

## `sources/virtualization-containers/qemu/include/qemu/audio.h`
- Purpose: Core audio subsystem API and backend class contract.
- Important symbols/configuration: `audsettings`, `Volume`, `AudioBackend` QOM type, `AudioBackendClass` virtual methods, open/close/read/write/active/volume APIs, capture hooks, optional DBus server hooks (`CONFIG_GIO`), format helpers.
- Dependencies: QOM, qapi audio types, qdev props, optional GIO.
- Integration role: Main abstraction between guest audio devices and host audio backends.
- Risks: Backend capability differences, buffer sizing/latency mismatches, format/endianness handling bugs.
- Study notes: Compare backend implementations for callback threading and activation semantics.

## `sources/virtualization-containers/qemu/include/qemu/base-arch-defs.h`
- Purpose: Bitmask constants for target architecture availability checks.
- Important symbols/configuration: `QEMU_ARCH_*` enum bitmasks, `QEMU_ARCH_ALL`, `qemu_arch_available()`, build assert on target count (`<=32`).
- Dependencies: `qapi-types-machine.h` target enums.
- Integration role: Compile/runtime gating for arch-specific features.
- Risks: Bitmask drift if target enum layout changes.
- Study notes: Locate call sites for conditional feature registration.

## `sources/virtualization-containers/qemu/include/qemu/base64.h`
- Purpose: Base64 decode helper with QEMU `Error` reporting.
- Important symbols/configuration: `qbase64_decode(input, in_len, out_len, errp)`.
- Dependencies: QEMU error framework, GLib allocator expectations (`g_free`).
- Integration role: Utility for parsing encoded inputs (config/protocol data).
- Risks: Caller confusion around `in_len=-1` vs embedded NUL handling.
- Study notes: Verify how strict parser is regarding whitespace/padding in implementation.

## `sources/virtualization-containers/qemu/include/qemu/bcd.h`
- Purpose: Tiny binary↔BCD conversion helpers.
- Important symbols/configuration: `to_bcd`, `from_bcd`.
- Dependencies: none beyond integer types.
- Integration role: Common in RTC/legacy-device register encoding.
- Risks: No validation for invalid BCD nibbles.
- Study notes: Check device models for bounds checking before conversion.

## `sources/virtualization-containers/qemu/include/qemu/bitmap.h`
- Purpose: Rich bitmap operations for `unsigned long` arrays, with fast small-bitmap paths.
- Important symbols/configuration: allocation helpers, logical ops (`bitmap_and/or/xor/...`), range ops (`set/clear`), count/intersection tests, endian conversion, offset-copy helpers.
- Dependencies: `bitops.h`, GLib allocators, slow-path functions implemented elsewhere.
- Integration role: General-purpose state tracking (dirty bits, resource maps, feature sets).
- Risks: Bit-count alignment/size mistakes, atomic vs non-atomic API confusion.
- Study notes: Distinguish inline fast paths vs `slow_bitmap_*` behavior and complexity.

## `sources/virtualization-containers/qemu/include/qemu/bitops.h`
- Purpose: Bit-level primitives on `unsigned long` and `uint32_t` arrays plus misc scalar bit utilities.
- Important symbols/configuration: set/clear/test/test-and-* APIs (atomic and non-atomic), find-bit helpers, rotates, extract/deposit, shuffle/unshuffle.
- Dependencies: `host-utils.h`, `atomic.h`.
- Integration role: Low-level building block for bitmaps, flags, register manipulation.
- Risks: Non-atomic variants unsafe under concurrency; undefined behavior avoided via assertions but caller must pass valid ranges.
- Study notes: Audit callers for correct atomic variant usage in shared structures.

## `sources/virtualization-containers/qemu/include/qemu/bswap.h`
- Purpose: Endianness conversion and unaligned load/store helpers across host/target byte orders.
- Important symbols/configuration: `cpu_to_*` / `*_to_cpu`, `ld/st{w,l,q}_{he,le,be}_p`, generic `ldm_p/stm_p`, target-endian wrappers `ld*_p/st*_p`.
- Dependencies: target info, memory-op enums, compiler builtins.
- Integration role: Core utility for portable device state serialization and memory-mapped register access.
- Risks: Using these for guest addresses instead of dedicated guest memory APIs can be wrong; size/endian mismatch bugs are subtle.
- Study notes: Learn naming convention (`he/le/be/te`) to quickly validate call-site correctness.

## `sources/virtualization-containers/qemu/include/qemu/buffer.h`
- Purpose: Growable byte buffer abstraction with capacity/offset tracking.
- Important symbols/configuration: `Buffer` fields (`capacity`, `offset`, `avg_size`, `buffer`), reserve/append/advance/shrink/move APIs.
- Dependencies: GLib types/macros.
- Integration role: Reusable buffering primitive for I/O/data assembly paths.
- Risks: Caller must reserve before append; ownership transfer semantics in move APIs can be misused.
- Study notes: Inspect implementation growth/shrink heuristics to understand memory behavior.

## `sources/virtualization-containers/qemu/include/qemu/cacheflush.h`
- Purpose: Host instruction/data cache synchronization API for self-modifying/generated code paths.
- Important symbols/configuration: `flush_idcache_range(rx, rw, len)`; no-op on x86_64/s390/emscripten.
- Dependencies: host architecture.
- Integration role: Ensures code/data coherence when writing executable memory on non-coherent hosts.
- Risks: Missing calls break translated code execution on affected architectures.
- Study notes: Find all writers of executable buffers and verify flush coverage.

## `sources/virtualization-containers/qemu/include/qemu/cacheinfo.h`
- Purpose: Exposes detected host I-cache/D-cache line sizes.
- Important symbols/configuration: `qemu_icache_linesize(_log)`, `qemu_dcache_linesize(_log)` externs.
- Dependencies: startup constructor initialization in implementation.
- Integration role: Tuning/alignment decisions in performance-sensitive code.
- Risks: Best-effort detection may be inaccurate on exotic platforms.
- Study notes: Identify consumers and fallback assumptions when values are unexpected.

## `sources/virtualization-containers/qemu/include/qemu/chardev_open.h`
- Purpose: Helper to open a character device with expected `dev_t`.
- Important symbols/configuration: `open_cdev(const char *devpath, dev_t cdev)`.
- Dependencies: POSIX device semantics.
- Integration role: Safer chardev opening for backend/device passthrough.
- Risks: TOCTOU and permissions issues depend on implementation.
- Study notes: Check whether implementation verifies major/minor after open.

## `sources/virtualization-containers/qemu/include/qemu/co-shared-resource.h`
- Purpose: Coroutine-safe quota allocator for a shared abstract resource.
- Important symbols/configuration: `SharedResource`, `shres_create/destroy`, `co_get_from_shres`, `co_put_to_shres`.
- Dependencies: coroutine scheduler/yield semantics.
- Integration role: Backpressure and fairness control among concurrent coroutine clients.
- Risks: Deadlock/starvation possible if callers forget to return quota.
- Study notes: Inspect wait-queue policy to understand fairness guarantees.

## `sources/virtualization-containers/qemu/include/qemu/compiler.h`
- Purpose: Central compiler/attribute/macro portability layer.
- Important symbols/configuration: endianness/host-bit macros, `glue/stringify`, build-bug macros, sanitizer flags, TSA annotations, `QEMU_ALWAYS_INLINE`, `QEMU_FALLTHROUGH`, `IS_ENABLED`.
- Dependencies: compiler feature probes (`__has_*`), config macros.
- Integration role: Cross-platform consistency and static-analysis support across codebase.
- Risks: Misusing portability macros can silently alter behavior across compilers.
- Study notes: Treat as authoritative source for attributes and compile-time checks.

## `sources/virtualization-containers/qemu/include/qemu/config-file.h`
- Purpose: VM config-file and option-group parsing interfaces.
- Important symbols/configuration: `QEMUConfigCB`, `qemu_config_parse`, `qemu_read_config_file`, options-group registries (`vm_config_groups`, `drive_config_groups`), qdict parser.
- Dependencies: `QemuOpts*`, `QDict`, QEMU `Error`.
- Integration role: Parses CLI-equivalent config representations into runtime option lists.
- Risks: Dynamic module loading via group names (`qemu_load_module_for_opts`) can affect startup behavior.
- Study notes: Track option resolution order between config file and command line.

## `sources/virtualization-containers/qemu/include/qemu/coroutine-core.h`
- Purpose: Minimal coroutine API (create/enter/yield/context query) and coroutine mutex primitives.
- Important symbols/configuration: `Coroutine`, `CoroutineEntry`, `qemu_coroutine_*`, `qemu_aio_coroutine_enter`, `qemu_in_coroutine`, `CoMutex` lock/unlock prototypes.
- Dependencies: `AioContext` integration.
- Integration role: Foundation for asynchronous sequential-style code in block/net/etc.
- Risks: Entering coroutine from invalid context; calling `coroutine_fn` APIs from non-coroutine code.
- Study notes: Understand entry/yield contract before using higher-level coroutine utilities.

## `sources/virtualization-containers/qemu/include/qemu/coroutine-tls.h`
- Purpose: Coroutine-safe wrapper macros for TLS variables to avoid stale cached TLS across yields.
- Important symbols/configuration: `QEMU_DECLARE_CO_TLS`, `QEMU_DEFINE_CO_TLS`, `QEMU_DEFINE_STATIC_CO_TLS`.
- Dependencies: compiler optimization behavior and inline asm barriers.
- Integration role: Prevents subtle cross-thread coroutine bugs when TLS is used.
- Risks: Raw `__thread` usage in coroutine paths can produce stale reads.
- Study notes: Grep for `__thread` in coroutine-aware code and migrate risky cases.

## `sources/virtualization-containers/qemu/include/qemu/coroutine.h`
- Purpose: Extended coroutine synchronization and utility APIs.
- Important symbols/configuration: full `CoMutex` layout, `CoQueue`, `CoRwlock`, sleep/timeouts (`qemu_co_sleep*`, `qemu_co_timeout`), coroutine socket I/O helpers.
- Dependencies: `coroutine-core.h`, atomics, timers, lockable abstraction.
- Integration role: Provides higher-level primitives for coroutine coordination and I/O.
- Risks: Queue/lock misuse can cause starvation or reentrancy hazards; timeout helper does not cancel underlying work.
- Study notes: Study lock handoff fields (`handoff`, `sequence`) for fairness and wakeup behavior.

## `sources/virtualization-containers/qemu/include/qemu/coroutine_int.h`
- Purpose: Internal coroutine implementation details and switching API.
- Important symbols/configuration: `Coroutine` internals (`caller`, `ctx`, wake queues, pool links), `COROUTINE_STACK_SIZE`, `qemu_coroutine_switch`.
- Dependencies: `coroutine.h`, queue macros, optional `CONFIG_SAFESTACK`.
- Integration role: Backend implementation contract for coroutine engines/pooling.
- Risks: Internal-only; external use would tightly couple to unstable details.
- Study notes: Use when debugging scheduler behavior, not as public API.

## `sources/virtualization-containers/qemu/include/qemu/cpu-float.h`
- Purpose: Union helpers for bit reinterpretation between float and integer encodings.
- Important symbols/configuration: `CPU_FloatU`, `CPU_DoubleU`, `CPU_LDoubleU`, `CPU_QuadU` with endian-aware layouts.
- Dependencies: softfloat types.
- Integration role: CPU emulation and floating-point state marshalling.
- Risks: Strict aliasing/layout assumptions; endian-conditional fields must match usage.
- Study notes: Validate all field-level accesses against host endianness branches.

## `sources/virtualization-containers/qemu/include/qemu/cpuid.h`
- Purpose: x86 host CPUID feature bit and vendor-signature compatibility definitions.
- Important symbols/configuration: `bit_*` macros, Intel/AMD signatures, `xgetbv_low`.
- Dependencies: `<cpuid.h>`, `CONFIG_CPUID_H`.
- Integration role: Host feature detection for optimized implementations and CPU compatibility checks.
- Risks: Inline asm `xgetbv` requires CPU support/context checks by caller.
- Study notes: Follow call sites to ensure feature gating before executing privileged-ish instructions.

## `sources/virtualization-containers/qemu/include/qemu/crc-ccitt.h`
- Purpose: CRC16-CCITT calculation API and tables.
- Important symbols/configuration: `crc_ccitt_table`, `crc_ccitt_false_table`, bulk APIs and per-byte inline helpers.
- Dependencies: standard integer/size types.
- Integration role: Protocol/device checksum routines.
- Risks: Two algorithm variants (`ccitt` vs `false`) are easy to mix up.
- Study notes: Confirm initial seed and polynomial variant expected by each caller protocol.

## `sources/virtualization-containers/qemu/include/qemu/crc32.h`
- Purpose: Declares CRC32 lookup table.
- Important symbols/configuration: `extern const uint32_t crc32_table[256]`.
- Dependencies: implementation file provides algorithm usage.
- Integration role: Shared low-level checksum table.
- Risks: Header alone does not define API semantics (init/final xor expected elsewhere).
- Study notes: Locate consumers for exact CRC flavor details.

## `sources/virtualization-containers/qemu/include/qemu/crc32c.h`
- Purpose: CRC32C (Castagnoli) interfaces plus table.
- Important symbols/configuration: `crc32c_table`, `crc32c`, `iov_crc32c`.
- Dependencies: iovec support in users.
- Integration role: Integrity checks for storage/network paths requiring CRC32C.
- Risks: Confusion with standard CRC32 polynomial.
- Study notes: Verify per-protocol seed/finalization conventions at call sites.

## `sources/virtualization-containers/qemu/include/qemu/ctype.h`
- Purpose: Safe wrappers around libc ctype/toupper/tolower that cast to `unsigned char`.
- Important symbols/configuration: `qemu_is*`, `qemu_to*` macros.
- Dependencies: libc ctype APIs.
- Integration role: Prevents UB from negative `char` inputs.
- Risks: Locale-dependent libc behavior still applies.
- Study notes: Prefer these wrappers over raw libc macros in QEMU code.

## `sources/virtualization-containers/qemu/include/qemu/cutils.h`
- Purpose: Broad utility API set: string helpers, robust numeric parsing, size/frequency formatting, hex dump, zero-buffer tests, relocation path logic, misc helpers.
- Important symbols/configuration: `qemu_strto*`, `qemu_strtosz*`, `buffer_is_zero*`, `uleb128_*`, `get_relocated_path`, `parse_debug_env`, `yes_no`.
- Dependencies: GLib strings/types, QEMU ctype/error helpers.
- Integration role: Shared “stdlib” layer used by many subsystems.
- Risks: Parsing APIs return error codes; caller must inspect both status and end pointers.
- Study notes: Standardize on these helpers for consistent error handling and overflow safety.

## `sources/virtualization-containers/qemu/include/qemu/datadir.h`
- Purpose: Data/firmware file lookup across configured search paths.
- Important symbols/configuration: `QemuFileType`, `qemu_find_file`, directory registration/list functions.
- Dependencies: runtime data-dir configuration and build-time `DATADIR`.
- Integration role: Resolves BIOS/DTB/keymap assets at startup/runtime.
- Risks: Path resolution surprises between relative, absolute, and injected `-L` dirs.
- Study notes: Inspect startup sequence for default firmware path population.

## `sources/virtualization-containers/qemu/include/qemu/dbus.h`
- Purpose: D-Bus helper declarations and display-specific error domain.
- Important symbols/configuration: `DBUS_DEFAULT_TIMEOUT`, `DBUS_DISPLAY1_ROOT`, `DBusDisplayError`, `qemu_dbus_get_queued_owners`.
- Dependencies: GIO/GLib, QOM/chardev/notify headers.
- Integration role: Common DBus plumbing used by display and possibly other DBus-exposed components.
- Risks: Runtime DBus availability/permission failures.
- Study notes: Follow error propagation via `Error **errp` in ownership queries.

## `sources/virtualization-containers/qemu/include/qemu/defer-call.h`
- Purpose: Deferred-call batching API.
- Important symbols/configuration: `defer_call_begin/end`, `defer_call(fn, opaque)`.
- Dependencies: internal implementation in `util/defer-call.c`.
- Integration role: Defers callbacks until safe/desired execution phase.
- Risks: Missing balanced begin/end could leak deferred work timing assumptions.
- Study notes: Inspect nesting and execution-order guarantees in implementation.

## `sources/virtualization-containers/qemu/include/qemu/drm.h`
- Purpose: Minimal helper to open a DRM render node.
- Important symbols/configuration: `qemu_drm_rendernode_open`.
- Dependencies: Linux DRM subsystem.
- Integration role: Graphics/virtio-gpu host rendering setup.
- Risks: Permissions and device-selection failures.
- Study notes: Check call sites for fallback behavior when open fails.

## `sources/virtualization-containers/qemu/include/qemu/envlist.h`
- Purpose: Mutable environment-variable list abstraction.
- Important symbols/configuration: opaque `envlist_t`, create/free/set/unset/export APIs.
- Dependencies: libc environment conventions.
- Integration role: Controlled construction of environment blocks for spawned processes.
- Risks: Exported `char **` ownership and lifetime handling.
- Study notes: Verify whether duplicate keys overwrite or append in implementation.

## `sources/virtualization-containers/qemu/include/qemu/error-report.h`
- Purpose: User-facing error/warn/info reporting and source-location tracking.
- Important symbols/configuration: `Location` stack helpers, `error_report/warn_report/info_report`, once-only macros, timestamp/guestname globals, `real_time_iso8601`.
- Dependencies: GLib printf attributes, varargs.
- Integration role: Consistent diagnostics surface for CLI and logs.
- Risks: Global formatting flags can affect output consistency across threads/components.
- Study notes: Track where location is set before parsing/reporting errors for good UX.

## `sources/virtualization-containers/qemu/include/qemu/event_notifier.h`
- Purpose: Cross-platform event notifier primitive (eventfd-like on POSIX, event handle on Windows).
- Important symbols/configuration: `EventNotifier` struct, init/set/test-and-clear/cleanup, fd/handle accessors.
- Dependencies: platform APIs (`eventfd` style or Windows sync primitives).
- Integration role: Fundamental wakeup mechanism used by AIO and inter-thread signaling.
- Risks: Lost/extra wakeups if notifier protocol not followed.
- Study notes: Pair with `aio_notify` logic to understand notifier lifecycle.

## `sources/virtualization-containers/qemu/include/qemu/exit-with-parent.h`
- Purpose: Optional “terminate if parent exits” process behavior.
- Important symbols/configuration: `can_exit_with_parent()`, `set_exit_with_parent()`.
- Dependencies: OS-specific support (Linux/FreeBSD/macOS true, others false).
- Integration role: Process supervision safety for helper subprocesses.
- Risks: Calling `set_exit_with_parent` on unsupported platforms is documented as abort-prone.
- Study notes: Ensure callers guard with `can_exit_with_parent()`.

## `sources/virtualization-containers/qemu/include/qemu/fifo32.h`
- Purpose: 32-bit-word FIFO wrapper built atop byte FIFO (`Fifo8`).
- Important symbols/configuration: `Fifo32`, create/destroy/push/pop/reset/usage APIs, `VMSTATE_FIFO32`.
- Dependencies: `fifo8.h`.
- Integration role: Convenience buffer for device models that transact u32 words.
- Risks: Uses little-endian byte packing order internally; not a native-word view.
- Study notes: Verify serialization/guest-visible ordering expectations in consumers.

## `sources/virtualization-containers/qemu/include/qemu/fifo8.h`
- Purpose: Byte ring-buffer API with peek/pop, contiguous-pointer fast paths, and migration state descriptor.
- Important symbols/configuration: `Fifo8` internals, push/pop/peek/drop/reset/num APIs, `fifo8_pop_bufptr/peek_bufptr`, `vmstate_fifo8`.
- Dependencies: VMState migration framework macros.
- Integration role: Widely reusable queue primitive in emulated devices/channels.
- Risks: “Undefined if full/empty” contracts push correctness burden to callers.
- Study notes: Prefer safe count-check patterns before push/pop.

## `sources/virtualization-containers/qemu/include/qemu/filemonitor.h`
- Purpose: File/directory change monitor abstraction (currently Linux inotify-backed).
- Important symbols/configuration: `QFileMonitor`, event enum, watch add/remove APIs, callback signature.
- Dependencies: platform backend support, QEMU error handling.
- Integration role: Enables dynamic reload/react behavior on file changes.
- Risks: Deadlock warning: do not remove watch from callback; platform support limitations.
- Study notes: Review threading model and callback execution context in implementation.

## `sources/virtualization-containers/qemu/include/qemu/futex.h`
- Purpose: Thin wrappers over Linux futex or Windows WaitOnAddress-style synchronization.
- Important symbols/configuration: `qemu_futex_wake_all/single`, `qemu_futex_wait`, `HAVE_FUTEX`.
- Dependencies: `CONFIG_LINUX` syscall ABI or `CONFIG_WIN32` synchronization APIs.
- Integration role: Low-level wait/wakeup primitive for lock-free sync structures.
- Risks: Spurious wakeups explicitly possible; callers must recheck condition.
- Study notes: Audit users for correct wait-loop pattern.

## `sources/virtualization-containers/qemu/include/qemu/guest-random.h`
- Purpose: Guest-visible RNG API with optional deterministic seeding mode.
- Important symbols/configuration: seed functions for main/threads, `qemu_guest_getrandom`, `_nofail`.
- Dependencies: QEMU error handling, thread lifecycle integration.
- Integration role: Supplies randomness to guests while supporting reproducible runs.
- Risks: Deterministic mode can weaken entropy if used unintentionally.
- Study notes: Track when `-seed` enables deterministic behavior and thread seed propagation.

## `sources/virtualization-containers/qemu/include/qemu/hbitmap.h`
- Purpose: Hierarchical bitmap optimized for large sparse dirty-bit tracking.
- Important symbols/configuration: `HBitmap`, `HBitmapIter`, granularity/size constants, set/reset/query/count, serialization/deserialization, dirty-range iteration/search APIs.
- Dependencies: `bitops.h`, `host-utils.h`, hashing/error APIs for `hbitmap_sha256`.
- Integration role: Core data structure for block dirty tracking and bitmap-based synchronization.
- Risks: Alignment rules on `hbitmap_reset`/serialization are strict; misuse can corrupt state.
- Study notes: Understand granularity semantics first; then inspect iterators and dirty-area APIs used by block jobs.

## `sources/virtualization-containers/qemu/include/qemu/help-texts.h`
- Purpose: Centralized static help/version text constants.
- Important symbols/configuration: `QEMU_COPYRIGHT`, `QEMU_HELP_BOTTOM`.
- Dependencies: none.
- Integration role: Consistent CLI/about messaging.
- Risks: User-visible text changes impact packaging/docs expectations.
- Study notes: Keep in sync with project year/version policy.

## `sources/virtualization-containers/qemu/include/qemu/help_option.h`
- Purpose: Utility to parse “help requested” option values.
- Important symbols/configuration: `is_help_option`, `starts_with_help_option`.
- Dependencies: `strcmp`, GLib prefix helper.
- Integration role: Standardizes behavior for `-cpu help`, `-M help`, legacy `?`.
- Risks: Legacy `?` wildcard shell ambiguity documented.
- Study notes: Prefer `help` in user docs, keep `?` only for compatibility.

## `sources/virtualization-containers/qemu/include/qemu/host-pci-mmio.h`
- Purpose: Host PCI MMIO load/store helpers with s390x-specific special accessors.
- Important symbols/configuration: `host_pci_ld*/st*` for LE accesses, size-generic `host_pci_ldn_le_p/stn_le_p`.
- Dependencies: `bswap.h`, `s390x_pci_mmio.h`, host arch ifdefs.
- Integration role: Provides safer/portable BAR access path, especially on s390x where plain loads/stores are insufficient.
- Risks: Wrong size dispatch triggers assert; endian assumptions are explicitly little-endian APIs.
- Study notes: Compare with generic MMIO helpers to see where host PCI path is required.

## `sources/virtualization-containers/qemu/include/qemu/host-utils.h`
- Purpose: Broad host-side integer/math bit utility library (mul/div helpers, bit scans, overflow checks, saturating ops, shifts, power-of-two helpers).
- Important symbols/configuration: `mulu64/muls64/divu128/divs128`, `clz/ctz/ctpop/revbit`, `*_overflow`, `mulu128`, `uadd64_carry`, `udiv_qrnnd`, `divu256/divs256`.
- Dependencies: `int128.h`, compiler builtins, host arch inline asm for fast paths.
- Integration role: Performance-critical arithmetic substrate for emulation and utility code.
- Risks: Architecture/compiler-specific paths can diverge; some inline functions appear to have suspicious return types in this snapshot and merit verification.
- Study notes: Prioritize testing around overflow/saturation helpers and 128/256-bit division paths.

## `sources/virtualization-containers/qemu/include/qemu/hw-version.h`
- Purpose: Guest-visible hardware-version constant.
- Important symbols/configuration: `QEMU_HW_VERSION` fixed `"2.5+"`.
- Dependencies: none.
- Integration role: Compatibility signaling to guests/devices expecting stable version string.
- Risks: Changing breaks guest-visible ABI expectations (explicitly warned).
- Study notes: Treat as ABI constant, not normal version metadata.

## `sources/virtualization-containers/qemu/include/qemu/id.h`
- Purpose: ID generation/validation helpers across subsystem namespaces.
- Important symbols/configuration: `IdSubSystems` enum (`QDEV/BLOCK/CHR/NET`), `id_generate`, `id_wellformed`.
- Dependencies: none explicit.
- Integration role: Ensures consistent unique identifiers for user-visible/configurable objects.
- Risks: Namespace collisions if subsystem handling is inconsistent.
- Study notes: Inspect format rules enforced by `id_wellformed`.

## `sources/virtualization-containers/qemu/include/qemu/int128.h`
- Purpose: Unified 128-bit integer abstraction with native `__int128` path and struct fallback.
- Important symbols/configuration: constructors/accessors (`int128_make*`, `get*`), arithmetic/bitwise/comparison helpers, endian conversion (`bswap128`), division/remainder APIs, `Int128Alias`.
- Dependencies: config flags (`CONFIG_INT128`, `CONFIG_TCG_INTERPRETER`, `CONFIG_INT128_TYPE`), host endianness.
- Integration role: Portable wide-integer foundation for emulation math and APIs requiring stable memory layout.
- Risks: Behavior differs between native and emulated implementations; code must avoid assuming one representation beyond documented layout.
- Study notes: Verify callers that cross ABI boundaries rely on documented byte representation.

## `sources/virtualization-containers/qemu/include/qemu/interval-tree.h`
- Purpose: Interval tree API (RB-tree based) for overlap queries.
- Important symbols/configuration: `IntervalTreeNode` (`start`, `last`, `subtree_last`), root types, insert/remove, overlap iterators (`iter_first/next`).
- Dependencies: internal RB-tree node structures embedded here.
- Integration role: Efficient range-overlap indexing in memory-region-like subsystems.
- Risks: Caller must maintain node interval fields correctly before insert/update; otherwise query correctness breaks.
- Study notes: Locate concrete users to understand expected lifetime and mutation patterns of nodes.

