# Research: sources/virtualization-containers/qemu/migration/postcopy-ram.c

Source group: `group-036516-c3eb75fdf127`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/migration/multifd.c`

- **Purpose**: Core implementation of multi-channel migration data plane (send/recv), including channel lifecycle, packet framing, thread orchestration, sync barriers, TLS upgrade path, and error propagation.
- **Important symbols/config**:
  - Global states: `multifd_send_state`, `multifd_recv_state`.
  - Wire/init protocol: `MultiFDInit_t`, `MULTIFD_MAGIC`, `MULTIFD_VERSION`, UUID/channel-id validation.
  - Extensibility: `multifd_register_ops()`, `multifd_ops[]`, per-compression `MultiFDMethods`.
  - Synchronization: `pending_job`, `pending_sync`, `channels_ready`, `channels_created`, `sem_sync`, acquire/release barriers and atomics.
  - Payload modes: RAM vs device-state (`MULTIFD_FLAG_DEVICE_STATE`), packet vs mapped-ram/file path (`multifd_use_packets()`).
- **Dependencies**:
  - Migration state/options/stats (`migration.h`, `options.h`, `migration-stats.h`).
  - QIO/channel stack (`qio_channel_*`, TLS, socket/file channels).
  - RAM helpers and device-state helpers (`multifd_ram_*`, `multifd_device_state_*`).
- **Integration role**:
  - Connects migration control thread to worker channels.
  - Bridges transport setup (socket/file/TLS) with compression method hooks.
  - Coordinates iteration sync (`multifd_send_sync_main`, `multifd_recv_sync_main`) and shutdown semantics.
- **Risks**:
  - Concurrency complexity (semaphores + atomics + memory barriers) is high; ordering mistakes can deadlock or cause data races.
  - Error/exit races are explicitly handled but subtle (`exiting`, “kick main” behavior).
  - Compatibility paths for older peers (e.g., SYNC-with-data before 9.0) add edge-case burden.
  - TLS teardown correctness matters to avoid false premature-termination signals.
- **Study notes**:
  - Trace a full send cycle: `multifd_send()` swap -> sender thread `send_prepare` -> write -> clear payload.
  - Compare packet path vs mapped-ram/file path behavior.
  - Follow sync handshake for both socket-based and file-based receive flows.

## `sources/virtualization-containers/qemu/migration/multifd.h`

- **Purpose**: Public API and ABI contract for multifd migration, packet formats, channel parameter structs, and method hooks for compression backends.
- **Important symbols/config**:
  - Sync semantics: `MultiFDSyncReq` (`LOCAL` vs `ALL` remote SYNC packet).
  - Packet flags and layout: `MULTIFD_FLAG_*`, `MultiFDPacket_t`, `MultiFDPacketDeviceState_t`.
  - Core runtime structs: `MultiFDSendParams`, `MultiFDRecvParams`, `MultiFDSendData`, `MultiFDRecvData`.
  - Backend interface: `MultiFDMethods` (`send_setup/prepare/cleanup`, `recv_setup/recv/cleanup`).
- **Dependencies**:
  - RAM types (`RAMBlock`, `ram_addr_t`), QIO/thread/semaphore types from broader QEMU headers.
- **Integration role**:
  - Defines stable interface used by multifd core and compression modules.
  - Encodes wire-level packet expectations used by both source and destination.
- **Risks**:
  - Packed wire structs require strict compatibility discipline.
  - `pending_job`/sync fields have lockless assumptions; misuse in backends can break ordering guarantees.
- **Study notes**:
  - Understand `MultiFDMethods` contracts first; many runtime guarantees depend on backend compliance.
  - Map flags to valid packet type combinations (RAM/device-state/SYNC).

## `sources/virtualization-containers/qemu/migration/options.c`

- **Purpose**: Migration capability/parameter definition, defaulting, validation, compatibility checks, getters, and QMP set/query plumbing.
- **Important symbols/config**:
  - `migration_properties[]`: authoritative defaults and exposed properties.
  - Capability checks: `migrate_caps_check()`, `migrate_rdma_caps_check()`, background-snapshot incompat list.
  - Parameter checks: `migrate_params_check()` (ranges + cross-feature constraints).
  - Accessors heavily used elsewhere: `migrate_multifd_*`, `migrate_tls_*`, `migrate_mapped_ram()`, `migrate_zero_copy_send()`.
  - TLS StrOrNull handling (`qdev_prop_StrOrNull`) normalizes command-line/QMP behavior.
- **Dependencies**:
  - QAPI migration command/types, runstate, KVM checks, RAM write-tracking checks, migration internals.
- **Integration role**:
  - Central policy gate preventing unsupported feature combinations before migration starts.
  - Supplies runtime feature toggles consumed by multifd, postcopy, and transport logic.
- **Risks**:
  - Constraint matrix is large; regressions likely when adding new capabilities.
  - Some checks depend on current runtime state (incoming started, postcopy phase), so timing/order matters.
- **Study notes**:
  - Build a matrix of mutual exclusions (multifd/xbzrle/rdma/postcopy/mapped-ram/TLS/compression/zero-copy).
  - Track separation between “capabilities” and “pseudo capabilities” (derived booleans).

## `sources/virtualization-containers/qemu/migration/options.h`

- **Purpose**: Header for migration capability/parameter query helpers and validation APIs.
- **Important symbols/config**:
  - Capability getters (`migrate_multifd`, `migrate_postcopy_ram`, etc.).
  - Parameter getters (`migrate_multifd_channels`, compression levels, TLS strings, bandwidth/downtime).
  - Validation helpers (`migrate_caps_check`, `migrate_params_check`, `migrate_can_snapshot`).
- **Dependencies**:
  - QDev property headers, migration client options types.
- **Integration role**:
  - Read-side facade used across migration modules to avoid direct `MigrationState` field access.
- **Risks**:
  - Header/API drift if new parameters/caps are added in `.c` but not surfaced consistently.
- **Study notes**:
  - Treat this as the migration policy API surface; consumers should prefer these helpers over direct struct access.

## `sources/virtualization-containers/qemu/migration/page_cache.c`

- **Purpose**: Lightweight hash-based page cache used by migration logic (historically for delta/comparison workflows like XBZRLE).
- **Important symbols/config**:
  - `PageCache`, `CacheItem`.
  - Constraints: cache size must be >= page size and power-of-two page count.
  - Replacement guard: `CACHED_PAGE_LIFETIME` prevents replacing fresh entries for 2 “ages”.
- **Dependencies**:
  - GLib allocators, power-of-two utility, migration tracing.
- **Integration role**:
  - Provides page lookup/insert primitives with low overhead and deterministic hash slot mapping.
- **Risks**:
  - Direct-mapped hashing can collide heavily under adversarial address patterns.
  - Aging policy is simplistic; may reduce hit ratio depending on workload.
  - Not thread-safe by itself.
- **Study notes**:
  - Understand “age” source from callers; cache behavior quality depends on caller’s generation model.

## `sources/virtualization-containers/qemu/migration/page_cache.h`

- **Purpose**: Public API for page cache lifecycle and access.
- **Important symbols/config**:
  - `cache_init`, `cache_fini`, `cache_is_cached`, `get_cached_data`, `cache_insert`.
- **Dependencies**:
  - Uses standard integer/boolean/Error types from QEMU include context.
- **Integration role**:
  - Small utility boundary around page cache internals.
- **Risks**:
  - API does not encode locking/thread ownership; callers must enforce it.
- **Study notes**:
  - Caller must pass consistent `current_age` and page-aligned semantic addresses for meaningful behavior.

## `sources/virtualization-containers/qemu/migration/postcopy-ram.c`

- **Purpose**: Destination-side postcopy RAM machinery: userfaultfd setup, fault handling threads, page request/placement, blocktime accounting, shared-memory fault integration, preempt channel, and lifecycle cleanup.
- **Important symbols/config**:
  - Host support checks: `postcopy_ram_supported_by_host()`, UFFD feature negotiation (`ufd_check_and_apply`).
  - Threading: fault thread, listen thread, optional preempt fast-load thread.
  - Fault path: `postcopy_ram_fault_thread` -> `postcopy_request_page` -> source request -> `postcopy_place_page(_zero)`.
  - State machine: `PostcopyState` atomics (`postcopy_state_get/set`).
  - Metrics: `PostcopyBlocktimeContext`, latency buckets, per-vCPU fault/blocktime accounting.
  - Discard batching: `postcopy_discard_send_*` with `MAX_DISCARDS_PER_COMMAND`.
- **Dependencies**:
  - Linux userfaultfd/eventfd/poll/ioctl ABI, RAMBlock APIs, migration channels, notifier framework, TLS/socket channel creation.
- **Integration role**:
  - Critical runtime for postcopy mode and optional postcopy preemption.
  - Interacts with migration status transitions and error handling/recovery behavior.
- **Risks**:
  - Linux/kernel-feature dependent; many failure modes are environment-specific.
  - Multi-threaded fault accounting and recovery logic is intricate; ordering bugs can stall or corrupt migration flow.
  - Page placement correctness is safety-critical (must avoid races with postcopy phase/state).
- **Study notes**:
  - Follow lifecycle phases: probe -> incoming init -> discard prepare -> incoming setup -> running -> cleanup.
  - Trace one missing-page fault end-to-end including blocktime start/end and bitmap updates.

## `sources/virtualization-containers/qemu/migration/postcopy-ram.h`

- **Purpose**: Public interface for postcopy RAM setup/cleanup, discard messaging, page placement, preempt channel control, notifier hooks, and shared-ufd registration.
- **Important symbols/config**:
  - `PostcopyState` enum and atomic accessor APIs.
  - Notifier reasons (`POSTCOPY_NOTIFY_*`).
  - Shared UFFD interface (`PostCopyFD`, handler/waker callbacks).
  - Preempt channels enum (`RAM_CHANNEL_PRECOPY/POSTCOPY`).
- **Dependencies**:
  - Migration QAPI types and migration core structs.
- **Integration role**:
  - Contract between core migration engine, RAM loader, and device/shared-memory participants in postcopy.
- **Risks**:
  - Callback-based shared UFFD extension points can misbehave if handlers are slow/faulty.
- **Study notes**:
  - Read alongside `postcopy-ram.c`; header gives shape, source defines ordering and error semantics.

## `sources/virtualization-containers/qemu/migration/qemu-file.c`

- **Purpose**: Buffered transport abstraction over `QIOChannel` for migration streams (read/write buffering, iov batching, error model, fd passing, seek/pread/pwrite helpers).
- **Important symbols/config**:
  - `QEMUFile` state: read/write mode, internal buffer, iov batch, sticky `last_error`.
  - Write path: `qemu_put_*` + `qemu_fflush`; tracks `mig_stats.qemu_file_transferred`.
  - Read path: `qemu_fill_buffer`, `qemu_get_buffer`, `qemu_peek_*`.
  - Shutdown/error: `qemu_file_shutdown`, `qemu_file_set_error_obj`, `qemu_file_get_error_obj_any`.
  - FD passing: service-byte protocol in `qemu_file_put_fd/get_fd`.
  - RAM release optimization: `may_free` bitmap + `qemu_madvise(DONTNEED)` after flush.
- **Dependencies**:
  - QIO channel APIs, migration stats, RDMA-related include, GLib containers/allocators.
- **Integration role**:
  - Foundational stream utility used by migration subsystems (precopy/postcopy, channels, return path).
- **Risks**:
  - Sticky error semantics require callers to check errors consistently.
  - Service-byte protocol for fd passing is strict; mismatch desynchronizes stream.
  - Mixed blocking/nonblocking assumptions can cause subtle behavior differences.
- **Study notes**:
  - Understand buffering invariants (`buf_index`, `buf_size`, `iovcnt`) and when flush occurs.
  - The shutdown ordering comment is important for avoiding false-success page installs.

## `sources/virtualization-containers/qemu/migration/qemu-file.h`

- **Purpose**: API declarations for `QEMUFile` stream abstraction.
- **Important symbols/config**:
  - Constructors/destructor: `qemu_file_new_input/output`, `qemu_fclose`.
  - Core IO APIs: buffer put/get/peek, flush, shutdown, offsets, blocking mode.
  - Error APIs: set/get with optional `Error*`.
  - Advanced APIs: fd passing, direct fd copy-out, return-path wrapper.
- **Dependencies**:
  - `QIOChannel`, CPU/common types, migration file-type macros.
- **Integration role**:
  - Shared migration IO contract consumed by many migration components.
- **Risks**:
  - API allows in-place buffer borrowing; callers must respect lifetime constraints.
- **Study notes**:
  - Pair this header with `qemu-file.c` to understand guarantees around buffering and error persistence.

