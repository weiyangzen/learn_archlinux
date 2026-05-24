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
