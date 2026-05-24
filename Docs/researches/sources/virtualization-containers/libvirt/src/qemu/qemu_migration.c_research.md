# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_migration.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/src/qemu/qemu_migration.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_migration.c/chunk-d4cd4396ef77-00001-of-00002_research.md` |
| 2 | 262144-268315 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_migration.c/chunk-d4cd4396ef77-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d4cd4396ef77-00001-of-00002`

## `sources/virtualization-containers/libvirt/src/qemu/qemu_migration.c` (Chunk 1/2)

### Purpose
Core migration orchestration for libvirt’s QEMU driver. This chunk implements most of the migration state machine for source and destination, covering:
- Native and tunnelled migration
- P2P and non-P2P flows
- v2/v3 protocol phases
- Post-copy and post-copy resume/recovery
- Shared and non-shared storage migration (NBD/block jobs)
- Offline migration handling
- Migration to file/sparse file paths

### Important symbols and configuration
- `VIR_ENUM_IMPL(qemuMigrationJobPhase, ...)`: canonical async migration phases (`begin3`, `perform3`, `confirm3`, `prepare`, `finish3`, `postcopy_failed`, resume phases).
- `qemuMigrationParametersValidation[]`: accepted migrate params (`URI`, `DEST_XML`, `BANDWIDTH`, `MIGRATE_DISKS*`, compression knobs, TLS destination, disks URI, etc.).
- Key state/job helpers:
  - `qemuMigrationJobStart/Finish/Continue/IsActive`
  - `qemuMigrationJobStartPhase/SetPhase`
  - `qemuMigrationAnyCompleted`, `qemuMigrationSrcWaitForCompletion`
- Feature/capability gates via `virQEMUCapsGet(...)`:
  - blocked reasons, NBD TLS, TLS hostname override, target-zero mirror, dbus-vmstate, postcopy-recover behavior, etc.
- Migration flags heavily drive control flow:
  - `VIR_MIGRATE_LIVE`, `VIR_MIGRATE_OFFLINE`, `VIR_MIGRATE_POSTCOPY`, `VIR_MIGRATE_POSTCOPY_RESUME`, `VIR_MIGRATE_TUNNELLED`, `VIR_MIGRATE_TLS`, `VIR_MIGRATE_NON_SHARED_DISK`, `VIR_MIGRATE_NON_SHARED_INC`, `VIR_MIGRATE_CHANGE_PROTECTION`, `VIR_MIGRATE_PERSIST_DEST`, `VIR_MIGRATE_UNDEFINE_SOURCE`.
- `qemuMigrationSpec`: internal transport descriptor for host/socket/fd + forwarding mode (direct vs stream tunnel).

### Dependencies and interactions
- QEMU monitor command layer: `qemuMonitorMigrate*`, `qemuMonitorGetMigrationStats`, `qemuMonitorNBDServer*`, bitmap transaction APIs.
- Domain lifecycle/job framework: `virDomainObj*`, async jobs, phase transitions, pause/resume/stop state changes.
- Block layer: `qemuBlockJob*`, blockdev mirror setup/cancel, named-node data, dirty bitmap transfer/merge.
- Security and labeling: `qemuSecuritySet*Label`, path/socket/fd labeling for migration channels.
- Networking/ports: `virPortAllocator*`, `virNetSocket*`, URI parsing, tunnel stream forwarding thread.
- Cookie and parameter transport: `qemuMigrationCookie*`, `qemuMigrationParams*` for source/dest negotiation and stats round-trip.
- Event/audit emission: lifecycle events and migration audit start/stop.

### Integration role
This file is the migration coordinator between:
- External migration APIs (`Begin/Prepare/Perform/Finish/Confirm`)
- QEMU runtime control (monitor commands)
- libvirt job locking/change-protection
- Persistent domain config updates and cleanup
It is effectively the protocol engine that keeps source/destination in sync and reconciles success/failure semantics.

### Risks and edge cases
- High state-machine complexity with many flag/capability branches; regressions likely around phase transitions.
- Error paths are subtle (`-1` vs `-2`, cancel vs failed, postcopy special handling).
- Multiple wait loops release/reacquire locks; races with async events and process death are possible.
- Port/FD/tunnel/NBD cleanup correctness is critical; leaks or stale allocator state can cascade.
- Storage migration safety checks are strict but nuanced (cache mode, shared FS detection, NVMe, block slices).
- Compatibility split (older QEMU/libvirt behavior) creates fallback paths that are harder to validate.
- Chunk ends mid-function (`qemuMigrationSrcToFile` cleanup), so final error/reset behavior for that path is incomplete in this view.

### Study notes
- Read flow in this order for comprehension:
  1. Job/phase helpers and status mapping
  2. `SrcBegin` + `DstPrepare*`
  3. `SrcPerform*` (native/tunnel/p2p)
  4. `DstFinish*` + `SrcConfirm*`
  5. NBD storage-copy helpers and cancel logic
  6. Postcopy failure/resume paths
- Track one scenario at a time (e.g., live v3 non-shared+TLS+postcopy) and map flags to called branches.
- Pay attention to where migration params are applied/reset; mis-ordering here can leave domains with stale runtime settings.

### Chunk 2: `chunk-d4cd4396ef77-00002-of-00002`

## CHUNK Notes — `sources/virtualization-containers/libvirt/src/qemu/qemu_migration.c` (bytes `262144-268315`)

### Purpose (in this partial view)
This chunk covers migration cleanup/recovery paths and migration-related error/stat bookkeeping for QEMU domains in libvirt:
- Final cleanup after source-side migration cancellation/failure (monitor FD rollback + bandwidth restoration).
- Reconnect-safe cancellation of unattended outgoing migration jobs.
- Destination-side migration error stash/restore across async boundaries.
- Source-side mirror/block-copy stats collection for storage migration progress.

### Important symbols and behavior
- `qemuMigrationSrcCancelUnattended(...)`
  - Used during reconnect when migration was already in progress.
  - Avoids issuing `migrate_cancel` if `migStatus` is already terminal (`CANCELED`) to prevent waiting forever for events that will never come.
  - Restores async migration job context (`qemuDomainObjRestoreAsyncJob`) only if needed for event handler state updates.
  - Calls `qemuMigrationSrcCancel(..., VIR_ASYNC_JOB_NONE, true)` under a MODIFY job to avoid nested async job creation.
  - Walks disks, clears `diskPriv->migrating` for non-running jobs, sync-begins running block jobs, cancels NBD copy, removes temp bitmaps.

- Migration destination error cache:
  - `qemuMigrationDstErrorInit(...)` creates `driver->migrationErrors` (`virHashAtomicNew`).
  - `qemuMigrationDstErrorSave(...)` consumes `virErrorPtr` and stores by domain name.
  - `qemuMigrationDstErrorReport(...)` steals and restores saved error into current thread error context (`virErrorRestore`).
  - `qemuMigrationDstErrorFree(...)` provides hash value destructor.

- `qemuMigrationSrcFetchMirrorStats(...)`
  - Fast-exits unless any disk has `diskPriv->migrating=true`.
  - Queries monitor block job info (`qemuMonitorGetAllBlockJobInfo`).
  - Aggregates per-disk `cur` and `end` into `mirrorStats.transferred/total`.

- Partial preceding cleanup logic (start of chunk)
  - Attempts monitor FD-pass rollback (`qemuFDPassNewFromMonitor("libvirt-outgoing-migrate", ...)`, `qemuFDPassTransferMonitorRollback`).
  - Restores `QEMU_MIGRATION_PARAM_MAX_BANDWIDTH` and `priv->migMaxBandwidth`.

### Dependencies and coupling
- Strong coupling to:
  - QEMU monitor entry/exit APIs (`qemuDomainObjEnterMonitorAsync`, `qemuDomainObjExitMonitor`).
  - Domain job framework (`vm->job`, async job restore/end, job status enums).
  - Block job subsystem (`qemuBlockJobDiskGetJob`, `qemuBlockJobIsRunning`, `qemuBlockJobSyncBegin`).
  - Disk private state flags (`qemuDomainDiskPrivate.migrating`).
  - Thread-safe hash/error infra (`virHashAtomic*`, `virError*`).

### Integration role
This is “glue” logic between migration state machines and lower-level QEMU monitor/block-job primitives:
- Keeps libvirt’s in-memory job state consistent with QEMU state during reconnect windows.
- Prevents deadlocks in cancellation paths when events are no longer expected.
- Preserves user-visible migration errors until they can be reported in the right control path.
- Feeds migration progress reporting for storage-mirror transfers.

### Risks / edge cases visible in chunk
- Reconnect race handling is delicate; incorrect `migStatus` interpretation could skip required cancel flow or still risk waits.
- Uses domain name as error-hash key; rename/reuse timing could misattribute stale errors if lifecycle handling elsewhere is weak.
- Mirror stats rely on disk alias lookup in monitor data; alias mismatch/missing entries silently under-report totals.
- Multiple cleanup steps can fail (`NBDCopyCancel`, bitmap removal) after partial state changes, requiring robust caller-side recovery.
- Partial chunk starts mid-function; full guarantees around bandwidth/FD restoration ordering require surrounding context.

### Study notes
- Trace call sites for `qemuMigrationSrcCancelUnattended` from reconnect path (mentioned: `qemuProcessRecoverMigration`) to confirm state assumptions.
- Inspect lifecycle of `driver->migrationErrors` (init/free/driver shutdown) to validate no leak/stale key risk.
- Review where `diskPriv->migrating` is set/cleared during normal vs failed migration to verify mirror stat correctness.
- Compare with migration event handlers to ensure restored async job fields match event-consumer expectations.
