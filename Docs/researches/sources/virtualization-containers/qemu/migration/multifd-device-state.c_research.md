# Research: sources/virtualization-containers/qemu/migration/multifd-device-state.c

Source group: `group-036515-4793c17255fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/migration/migration.c`
- **Purpose:** Core live-migration orchestrator for both source and destination: lifecycle/state machine, QMP entrypoints, transport setup, switchover, postcopy recovery, cancellation, and cleanup.
- **Important symbols/config:** `MigrationState`/`MigrationIncomingState` singletons (`current_migration`, `current_incoming`), `enum mig_rp_message_type` return-path protocol, state transitions via `migrate_set_state()`, `qmp_migrate*` handlers, `migration_thread()` / `bg_migration_thread()`, `postcopy_start()` / `postcopy_pause()`, compatibility checks (`migration_transport_compatible()`).
- **Dependencies:** Heavily coupled to `savevm`, RAM/postcopy/multifd subsystems, runstate/global-state, QAPI events/commands, block layer activation/inactivation, COLO, CPR, dirty-limit/cpu-throttle, yank, sockets/channels.
- **Integration role:** Central coordinator that binds transport/channel layer to VMState serialization and migration policy (capabilities, pause-before-switchover, return-path, postcopy, background snapshot, CPR modes).
- **Risks:** High concurrency complexity (BQL + multiple mutex/semaphore domains), many state-dependent branches, return-path protocol parsing correctness critical, error propagation/cleanup ordering fragile, and explicit comment notes possible refcount leak in incoming ref hold path.
- **Study notes:** Trace state transitions (`MIGRATION_STATUS_*`) and return-path messages first; then follow two execution spines: precopy loop (`migration_iteration_run`) and postcopy recovery (`postcopy_pause`/`postcopy_do_resume`).

### `sources/virtualization-containers/qemu/migration/migration.h`
- **Purpose:** Public migration contract: thread names, constants, core structs, and API declarations used across migration modules.
- **Important symbols/config:** `MigrationState`, `MigrationIncomingState`, `MIGRATION_RESUME_ACK_VALUE`, `CLEAR_BITMAP_SHIFT_*`, postcopy/multifd/cpr flags, return-path semaphores, notifier and helper APIs.
- **Dependencies:** Pulls in QOM/QAPI types, RAM/RAMBlock, runstate, channels, announce timer, coroutine/thread primitives.
- **Integration role:** Shared ABI-like internal header for migration subsystem modules (`multifd-*`, RAM/postcopy handlers, QMP control paths).
- **Risks:** Large mutable structs shared across threads; correctness relies on documented lock/ownership comments (easy to violate in future edits).
- **Study notes:** Treat comments as synchronization spec; map each field to owning thread before modifying behavior.

### `sources/virtualization-containers/qemu/migration/multifd-colo.c`
- **Purpose:** COLO-specific receive-side handling for multifd RAM pages.
- **Important symbols/config:** `multifd_colo_prepare_recv()` records bitmaps in COLO state; `multifd_colo_process_recv()` mirrors cache pages into guest when not yet in COLO state.
- **Dependencies:** `migration/colo.h`, `multifd.h`, RAMBlock host/cache buffers.
- **Integration role:** Hook called from multifd RAM receive path to keep COLO cache/guest memory semantics consistent across migration phases.
- **Risks:** Raw `memcpy`/`memset` loops on page offsets assume prior validation; correctness depends on exact COLO state transitions.
- **Study notes:** Cross-read with `migration_incoming_in_colo_state()` and `colo_record_bitmap()` behavior.

### `sources/virtualization-containers/qemu/migration/multifd-colo.h`
- **Purpose:** Compile-time COLO hook interface for multifd.
- **Important symbols/config:** `CONFIG_REPLICATION` gates real functions vs inline no-op stubs.
- **Dependencies:** `MultiFDRecvParams` type from multifd headers.
- **Integration role:** Lets generic multifd code call COLO hooks unconditionally without extra `#ifdef`s.
- **Risks:** Behavior silently compiles out when replication is disabled; easy to misread during debugging.
- **Study notes:** Confirm build config before investigating COLO-related multifd behavior.

### `sources/virtualization-containers/qemu/migration/multifd-device-state.c`
- **Purpose:** Sends device state payloads over multifd and runs device save-complete handlers in a thread pool.
- **Important symbols/config:** Global singleton `multifd_send_device_state`, `multifd_queue_device_state()`, thread controls `multifd_spawn_device_state_save_thread()`, `multifd_abort_device_state_save_threads()`, `multifd_join_device_state_save_threads()`, support gate `multifd_device_state_supported()`.
- **Dependencies:** `thread-pool`, migration error propagation (`migrate_error_propagate`), multifd payload APIs, migration options.
- **Integration role:** Extends multifd beyond RAM pages to carry per-device state in parallelized completion flows.
- **Risks:** Singleton/assert-based lifecycle is strict; queue submission guarded by one mutex but global state still sensitive to setup/cleanup ordering; thread error winner is nondeterministic by design.
- **Study notes:** Check callers for guaranteed setup/cleanup pairing and abort semantics around migration failures.

### `sources/virtualization-containers/qemu/migration/multifd-nocomp.c`
- **Purpose:** Baseline multifd RAM transport without compression (also supports mapped-ram behavior and sync policies).
- **Important symbols/config:** `multifd_queue_page()`, `multifd_ram_fill_packet()` / `multifd_ram_unfill_packet()`, `multifd_ram_flush_and_sync()`, per-section/per-round sync selectors, `multifd_nocomp_ops`.
- **Dependencies:** RAMBlock bookkeeping, recv bitmap APIs, zero-page detection hooks, COLO hooks, migration stats, QIO I/O helpers.
- **Integration role:** Default multifd RAM engine and shared helper path (`multifd_send_prepare_common`) used by compressed backends.
- **Risks:** Protocol validation and ramblock lookup are critical; mapped-ram and zero-copy branches diverge materially; compatibility logic with old peers (`RAM_SAVE_FLAG_MULTIFD_FLUSH`) is subtle.
- **Study notes:** Follow packet format (`normal_pages`, `zero_pages`, offsets) and sync points first; many backend behaviors inherit from this model.

### `sources/virtualization-containers/qemu/migration/multifd-qatzip.c`
- **Purpose:** Multifd RAM compression backend using QATzip (with QAT library software fallback enabled in session init).
- **Important symbols/config:** `QatzipData`, `qatzip_send_setup/prepare`, `qatzip_recv`, `migrate_multifd_qatzip_level()`, registered via `MULTIFD_COMPRESSION_QATZIP`.
- **Dependencies:** `qatzip.h` APIs (`qzInit`, `qzSetupSessionDeflate`, `qzCompress`, `qzDecompress`), multifd packet flow.
- **Integration role:** Pluggable compression method selected by multifd compression option.
- **Risks:** Large per-packet memcpy into contiguous buffer; strict size assumptions (`MULTIFD_PACKET_SIZE` bounds); no per-page fallback path (packet-level failure aborts channel).
- **Study notes:** Verify runtime availability and behavior of QATzip fallback path in target deployments.

### `sources/virtualization-containers/qemu/migration/multifd-qpl.c`
- **Purpose:** Multifd compression backend using Intel QPL/IAA with hardware path + software fallback per page.
- **Important symbols/config:** `QplData`, `QplHwJob`, `check_hw_avail()`, retry policy `MAX_SUBMIT_RETRY_NUM`, per-page length header `zlen[]`, `MULTIFD_FLAG_QPL`.
- **Dependencies:** `qpl/qpl.h`, multifd packet/header conventions, RAM page metadata.
- **Integration role:** Accelerator-backed multifd mode that can degrade gracefully page-by-page to software/raw sends.
- **Risks:** Complex mixed HW/SW per-page flow increases edge-case surface; relies on assertions for some invariants; compression level effectively fixed (`job->level = 1`).
- **Study notes:** Focus on symmetry of sender `zlen` encoding and receiver decompression path, especially fallback cases.

### `sources/virtualization-containers/qemu/migration/multifd-uadk.c`
- **Purpose:** Multifd compression backend using UADK compression hardware.
- **Important symbols/config:** `struct wd_data`, session init/teardown (`wd_comp_*`), send/recv prepare logic with per-page compressed-length header, registered as `MULTIFD_COMPRESSION_UADK`.
- **Dependencies:** UADK APIs (`wd_comp_init2`, `wd_do_comp_sync`), migration options, multifd framework.
- **Integration role:** Optional hardware-accelerated compression backend; can send raw pages when compression not beneficial/unavailable.
- **Risks:** HW availability asymmetry can fail receive-side decompression for compressed pages; global init/uninit per session may be contention-prone across many channels; receiver error text expects `MULTIFD_FLAG_ZLIB` (likely typo in message).
- **Study notes:** Validate multi-channel lifecycle around `wd_comp_uninit2()` and test mixed compressed/raw page decoding thoroughly.

### `sources/virtualization-containers/qemu/migration/multifd-zero-page.c`
- **Purpose:** Zero-page detection/handling for multifd to reduce payload.
- **Important symbols/config:** `multifd_send_zero_page_detect()`, `multifd_recv_zero_page_process()`, option gate `ZERO_PAGE_DETECTION_MULTIFD`.
- **Dependencies:** `buffer_is_zero`, RAM release/map tracking (`ram_release_page`, recv bitmap APIs), migration stats, postcopy option checks.
- **Integration role:** Shared optimization used by multifd send/recv backends via common helpers.
- **Risks:** Detection is content-based and may race with guest writes; postcopy interaction is delicate (explicit workaround ensures zero pages are actually materialized when needed).
- **Study notes:** The postcopy-specific zero-page logic is a key correctness point; keep it in mind when changing recv bitmap semantics.

### `sources/virtualization-containers/qemu/migration/multifd-zlib.c`
- **Purpose:** Multifd compression backend using zlib stream APIs.
- **Important symbols/config:** `struct zlib_data`, `deflateInit` with `migrate_multifd_zlib_level()`, per-packet `Z_SYNC_FLUSH`, `inflate` receive loop, `MULTIFD_FLAG_ZLIB`.
- **Dependencies:** zlib, multifd common RAM packet framing, RAM recv bitmap marking.
- **Integration role:** Mature software compression backend for multifd.
- **Risks:** Stateful stream semantics require strict sender/receiver alignment; sender copies each page before compressing to avoid concurrent mutation issues; malformed sizes/flush issues break channel.
- **Study notes:** Understand why page copy is required before `deflate()`; it documents a real data-race concern with running VM memory.

### `sources/virtualization-containers/qemu/migration/multifd-zstd.c`
- **Purpose:** Multifd compression backend using zstd streaming APIs.
- **Important symbols/config:** `struct zstd_data`, `ZSTD_CStream`/`ZSTD_DStream`, level from `migrate_multifd_zstd_level()`, packet flush with `ZSTD_e_flush`, `MULTIFD_FLAG_ZSTD`.
- **Dependencies:** zstd library, multifd packet framing and RAM metadata.
- **Integration role:** Alternative software compression backend with zstd performance/ratio tradeoffs.
- **Risks:** Same stream-state coupling risk as zlib; buffer sizing and stream progress checks are critical; file header comment says “zlib” (copy/paste artifact) but implementation is zstd.
- **Study notes:** Compare zstd vs zlib error-handling patterns and flush semantics when investigating compression interoperability.

