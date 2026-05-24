# Research: sources/virtualization-containers/qemu/include/migration/qemu-file-types.h

Source group: `group-036441-39e096772203`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/migration/blocker.h`
- **Purpose**: Public API for registering/removing migration blockers so migration attempts fail with a specific `Error`.
- **Important symbols**: `migrate_add_blocker*()`, `migrate_del_blocker()`, mode-specific blocker APIs (`_normal`, `_modes`, `_internal`).
- **Dependencies**: `qapi/qapi-types-migration.h`, QEMU `Error` ownership conventions.
- **Integration role**: Used by subsystems to gate migration when preconditions are not met (globally or by `MigMode` bitset).
- **Risks**: Error-pointer ownership is strict; on failure `*reasonp` is freed/NULLed. Mispaired add/del can leak or use-after-free.
- **Study notes**: Track callers that use temporary blockers vs persistent blockers; compare semantics of `-only-migratable` handling in `_internal`.

## `sources/virtualization-containers/qemu/include/migration/client-options.h`
- **Purpose**: Read-only accessors for migration properties/capabilities/parameters exposed to migration clients.
- **Important symbols**: capability booleans (`migrate_postcopy_ram()`, `migrate_dirty_limit()`, etc.), `migrate_mode()`, `migrate_vcpu_dirty_limit_period()`.
- **Dependencies**: `MigMode` from migration QAPI types.
- **Integration role**: Decouples feature checks from raw option storage; other modules query runtime migration policy through this header.
- **Risks**: Behavior depends entirely on current migration config state; no context here on default values or thread-safety.
- **Study notes**: Find option initialization/update path to map each getter to QMP/CLI knobs.

## `sources/virtualization-containers/qemu/include/migration/colo.h`
- **Purpose**: API surface for COLO (continuous replication/fault tolerance) control flow.
- **Important symbols**: `enum colo_event`, `migrate_start_colo_process()`, `colo_incoming_co()`, `colo_do_failover()`, `colo_checkpoint_delay_set()`.
- **Dependencies**: `MigrationState`, `COLOMode`, coroutine annotations, BQL locking expectations.
- **Integration role**: Bridges core migration execution with COLO-specific incoming/start/failover/checkpoint behavior.
- **Risks**: Concurrency/lock correctness is critical (`colo_incoming_co` may temporarily release BQL). Event ordering bugs can break failover semantics.
- **Study notes**: Inspect implementation around `process_incoming_migration_co()` and parameter apply path for checkpoint delay.

## `sources/virtualization-containers/qemu/include/migration/cpr.h`
- **Purpose**: CPR subsystem API for preserving/restoring migration-related process/file-descriptor/device-transfer state.
- **Important symbols**: `CprState` lists, FD lifecycle APIs (`cpr_save_fd`, `cpr_open_fd`, walkers), state I/O (`cpr_state_save/load`), transfer and exec helpers.
- **Dependencies**: migration QAPI types, `MigrationChannel`, `QIOChannel`, `QEMUFile`, QLIST.
- **Integration role**: Central coordination point for CPR state persistence across incoming mode, channel transfer, and exec-based flows.
- **Risks**: FD identity management (`name`,`id`) can desync; persistent state versioning (`QEMU_CPR_FILE_VERSION`) must stay compatible.
- **Study notes**: Follow `cpr_state` global usage and verify cleanup paths (`cpr_state_close`, `*_unpersist_*`, `*_unpreserve_fds`) to avoid leaked descriptors/state.

## `sources/virtualization-containers/qemu/include/migration/cpu.h`
- **Purpose**: Target-word-size abstraction macros for vmstate CPU serialization fields.
- **Important symbols**: `VMSTATE_UINTTL_*` macros mapping to 32-bit or 64-bit vmstate macros by `TARGET_LONG_BITS`.
- **Dependencies**: `exec/cpu-defs.h`, `migration/vmstate.h`.
- **Integration role**: Lets CPU/device state descriptions encode target-long values portably without per-target duplication.
- **Risks**: Wrong macro usage across host/target assumptions can cause migration ABI mismatch.
- **Study notes**: Audit callers of `VMSTATE_UINTTL*` to confirm field widths correspond to guest ABI expectations.

## `sources/virtualization-containers/qemu/include/migration/failover.h`
- **Purpose**: State machine API for failover request/status tracking (COLO-adjacent).
- **Important symbols**: `failover_init_state()`, `failover_set_state()`, `failover_get_state()`, `failover_request_active()`.
- **Dependencies**: `FailoverStatus` QAPI type, `Error`.
- **Integration role**: Provides centralized failover state transitions and request signaling to migration/COLO code.
- **Risks**: Transition validation is implementation-defined; illegal old→new transitions could be silently mishandled if not checked.
- **Study notes**: Locate where `failover_set_state` is called to reconstruct allowed transition graph.

## `sources/virtualization-containers/qemu/include/migration/global_state.h`
- **Purpose**: Save/restore VM global run-state during migration.
- **Important symbols**: `register_global_state()`, `global_state_store*()`, `global_state_received()`, `global_state_get_runstate()`.
- **Dependencies**: `RunState` QAPI type.
- **Integration role**: Ensures destination restores coherent run-state semantics after transfer/snapshot load.
- **Risks**: Ordering with device state and VM start/resume path is sensitive.
- **Study notes**: Inspect call order relative to migration phase boundaries and snapshot resume logic.

## `sources/virtualization-containers/qemu/include/migration/misc.h`
- **Purpose**: Aggregated migration helper API spanning precopy notifications, lifecycle, URI parsing, block activation, and multifd device-state threading.
- **Important symbols**:
  - Precopy notifier APIs and `PrecopyNotifyReason`.
  - Migration event notifier APIs (`MigrationEventType`, `migration_add_notifier*`).
  - State checks (`migration_is_running`, postcopy/bg-snapshot flags).
  - URI utilities (`migrate_is_uri`, `migrate_uri_parse`).
  - Multifd device-state async thread APIs.
- **Dependencies**: notifier framework, migration/net QAPI types, `client-options.h`, `MigrationChannel`, multifd handler types.
- **Integration role**: Cross-module glue for migration eventing and operational helpers used by RAM/block/savevm/multifd subsystems.
- **Risks**: Event callback contracts differ by event type (`MIG_EVENT_SETUP` can return errors); notifier misuse can cause hard-to-debug migration failures.
- **Study notes**: Map notifier registration sites and expected event order; verify which APIs are normal-mode-only vs mode-parameterized.

## `sources/virtualization-containers/qemu/include/migration/qemu-file-types.h`
- **Purpose**: Core typed serialization/deserialization API over `QEMUFile`.
- **Important symbols**: big-endian put/get primitives, signed wrappers, counted-string helpers, `qemu_file_get_error()`, `migration_rate_exceeded()`.
- **Dependencies**: `QEMUFile`, coroutine annotations.
- **Integration role**: Foundational wire-format helpers used by vmstate and custom migration handlers.
- **Risks**: Endianness/size mismatch bugs directly corrupt migration stream; callers must check file errors and rate-limit behavior.
- **Study notes**: Trace how `qemu_file_get_error` propagates to migration status; confirm counted-string length constraints at call sites.

## `sources/virtualization-containers/qemu/include/migration/register.h`
- **Purpose**: Registration API for complex subsystem live-migration handlers beyond pure VMSD tables.
- **Important symbols**:
  - `MigPendingData` accounting fields.
  - `SaveVMHandlers` callback suite (`save_prepare/setup/iterate/complete`, load hooks, postcopy hooks, switchover hooks, etc.).
  - `register_savevm_live()` / `unregister_savevm()`.
- **Dependencies**: `hw/core/vmstate-if.h`, `QEMUFile`, `MigrationState`, `Error`, multifd precopy thread data types.
- **Integration role**: Defines the lifecycle contract between migration core and subsystem-specific transfer logic (RAM, block, VFIO, etc.).
- **Risks**: Mixed locking model (BQL vs outside BQL) is explicit; callbacks violating thread/lock assumptions can race or deadlock.
- **Study notes**: Build a phase matrix (setup/iterate/complete/postcopy/load) per subsystem and verify which callbacks are implemented.

## `sources/virtualization-containers/qemu/include/migration/snapshot.h`
- **Purpose**: High-level API for internal snapshot save/load/delete and runstate resume.
- **Important symbols**: `save_snapshot`, `load_snapshot`, `delete_snapshot`, `load_snapshot_resume`.
- **Dependencies**: `strList`, `RunState`, `Error`.
- **Integration role**: Entry points for snapshot operations with optional explicit device lists and vmstate node selection.
- **Risks**: Device-list scoping (`has_devices` + `devices`) can produce partial operations if misused.
- **Study notes**: Check how snapshot operations coordinate with VM pause/run transitions and block layer transactions.

## `sources/virtualization-containers/qemu/include/migration/vmstate.h`
- **Purpose**: Main migration/snapshot serialization framework: schema definitions, flags, helpers, and registration APIs.
- **Important symbols**:
  - Core structs: `VMStateInfo`, `VMStateField`, `VMStateDescription`.
  - Flag model: `VMS_*` (arrays, pointers, variable-size buffers, alloc semantics, must-exist, etc.).
  - Priority model: `MigrationPriority`.
  - Large macro DSL: `VMSTATE_*` field declaration helpers.
  - Runtime APIs: `vmstate_save/load_vmsd`, `vmstate_register_*`, RAM registration helpers.
- **Dependencies**: `hw/core/vmstate-if.h`, `QEMUFile`, `JSONWriter`, `Error`, QOM device/memory types.
- **Integration role**: Canonical contract for migration compatibility and device state ABI; almost all device migration code depends on this DSL.
- **Risks**:
  - Schema/version mistakes break migration compatibility.
  - Misused flags (`VMS_POINTER`, `VMS_ALLOC`, varray sizes) can cause corrupt loads or memory issues.
  - Deprecated hooks/APIs coexist with new `errp` variants, increasing maintenance complexity.
- **Study notes**:
  - Focus on versioning rules (`version_id`, `minimum_version_id`, field gating).
  - Audit deprecated `get/put` and non-`errp` hooks in existing devices.
  - Review pointer/varray auto-allocation rules before touching dynamic structures.

