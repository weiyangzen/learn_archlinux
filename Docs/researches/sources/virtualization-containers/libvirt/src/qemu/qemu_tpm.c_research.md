# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_tpm.c

Source group: `group-029636-5ef122cd6cc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_tpm.c`

**Purpose**
Implements libvirt’s QEMU-side lifecycle management for external TPM emulator (`swtpm`): path initialization, host prep, setup/reconfigure, process launch/stop, cleanup, cgroup attachment, and shared-storage migration behavior.

**Important symbols/configuration**
- Path builders:
  - `qemuTPMEmulatorStorageBuildPath`, `...LogBuildPath`, `...SocketBuildPath`, `...PidFileBuildPath`.
- Storage and shared-FS handling:
  - `qemuTPMEmulatorCreateStorage`, `qemuTPMEmulatorDeleteStorage`,
  - `qemuTPMHasSharedStorage`, `qemuTPMDomainHasSharedStorage`.
- Secret/encryption plumbing:
  - `qemuTPMSetupEncryption` (retrieves `VIR_SECRET_USAGE_TYPE_VTPM` secret and passes via FD),
  - `qemuTPMVirCommandAddEncryption` (for `swtpm_setup`),
  - `qemuTPMVirCommandSwtpmAddEncryption` (for `swtpm` runtime key + migration key).
- `swtpm_setup` integration:
  - `qemuTPMCreateConfigFiles`, `qemuTPMEmulatorRunSetup`,
  - `qemuTPMEmulatorReconfigure` (PCR bank reconfigure),
  - `qemuTPMEmulatorUpdateProfileName` (`--print-info` JSON parsing).
- Runtime command build/start:
  - `qemuTPMEmulatorBuildCommand` (central decision logic),
  - `qemuTPMEmulatorStart` (daemonize, label, spawn, socket wait, failure cleanup),
  - `qemuTPMEmulatorStop`, `qemuExtTPMEmulatorSetupCgroup`.
- Capability gates are heavily used (`virTPMSwtpmCapsGet`, `virTPMSwtpmSetupCapsGet`) to conditionally allow args/features.
- Shared-storage migration semantics:
  - enables `--migration release-lock-outgoing[,incoming]` when supported,
  - records `QEMU_DOMAIN_TPM_PRIVATE(tpm)->swtpm.can_migrate_shared_storage`.

**Dependencies**
- Internal libvirt subsystems: `virCommand`, `virFile*`, `virPidFile*`, `virSecret*`, `virIdentity`, `virJSON`, `virTimeBackOff`, `qemuSecurity*`, domain config types.
- External binaries: `swtpm`, `swtpm_setup`, `swtpm_ioctl`.
- Host FS semantics (permissions/ownership/shared FS detection), process signaling, UNIX sockets.

**Integration role**
Acts as the TPM backend orchestrator for QEMU driver entry points (`qemuExtTPM*`), bridging domain XML TPM definitions to executable host actions and safe startup/migration/teardown behavior.

**Risks**
- Feature mismatch with installed `swtpm`/`swtpm_setup` can hard-fail startup/migration.
- Secret handling depends on correct secret lookup and FD passing; misconfig breaks encrypted state.
- Shared-storage migration has nuanced lock/label exception flow; mistakes can deadlock migration or weaken labeling guarantees.
- Cleanup behavior differs by source type and flags; wrong flag combinations can unexpectedly retain or delete TPM state.
- Startup relies on pidfile/socket timing; race/timeouts produce transient launch failures.

**Study notes**
- Trace full startup path: `qemuExtTPMStart` → `qemuTPMEmulatorBuildCommand` → setup/reconfigure/encryption/migration args.
- Compare incoming vs normal boot paths (`--overwrite` vs `--not-overwrite` setup behavior).
- Focus on capability checks near each CLI flag; this file is largely compatibility logic.
- Review how persistent TPM profile name is synced back into persistent domain definition.

---

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_tpm.h`

**Purpose**
Public header exposing QEMU TPM lifecycle APIs implemented in `qemu_tpm.c`.

**Important symbols/configuration**
- Exported entry points:
  - `qemuExtTPMInitPaths`
  - `qemuExtTPMPrepareHost`
  - `qemuExtTPMCleanupHost`
  - `qemuExtTPMStart`
  - `qemuExtTPMStop`
  - `qemuExtTPMSetupCgroup`
  - `qemuTPMDomainHasSharedStorage`
  - `qemuTPMCanMigrateSharedStorage`
- Uses `ATTRIBUTE_NONNULL` and `G_GNUC_WARN_UNUSED_RESULT` for API contracts.

**Dependencies**
- Includes `vircommand.h`; relies on types from QEMU driver/domain/cgroup headers via transitive includes in users.

**Integration role**
Defines the module boundary for other QEMU driver components to invoke TPM path prep, runtime control, and migration capability checks.

**Risks**
- Header-level risk is mainly contract misuse: callers ignoring return values or passing incomplete TPM defs can break lifecycle ordering.
- Function naming suggests “external TPM” semantics; callers must ensure TPM type is compatible before invoking.

**Study notes**
- Treat this header as the lifecycle sequence contract: init paths → prepare host → start → (cgroup setup) → stop/cleanup.
- Cross-reference each declaration with its implementation to understand required preconditions and side effects.

