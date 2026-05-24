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
