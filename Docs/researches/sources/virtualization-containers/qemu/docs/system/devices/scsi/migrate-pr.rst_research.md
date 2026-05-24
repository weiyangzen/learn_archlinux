# Research: sources/virtualization-containers/qemu/docs/system/devices/scsi/migrate-pr.rst

Source group: `group-036179-5e5485220d93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/docs/system/devices/scsi/index.rst`

- **Purpose**: Top-level SCSI docs index for QEMU system devices; establishes that SCSI devices are mainly used for block storage.
- **Important symbols/configuration**:
  - Title: `SCSI Devices`
  - `.. toctree::` with `:maxdepth: 1`
  - Includes `migrate-pr.rst`
- **Dependencies**: Depends on Sphinx/reStructuredText doc build and the referenced child page existing.
- **Integration role**: Navigation entry point that links the SCSI Persistent Reservation migration documentation into the device docs tree.
- **Risks**: Minimal technical risk; documentation discoverability depends on this index and toctree correctness.
- **Study notes**: Use this file as the anchor when mapping SCSI doc coverage; deeper behavior is in `migrate-pr.rst`.

## FILE: `sources/virtualization-containers/qemu/docs/system/devices/scsi/migrate-pr.rst`

- **Purpose**: Defines how `scsi-block` handles live migration of SCSI Persistent Reservations (PR), including defaults, behavior, and limits.
- **Important symbols/configuration**:
  - Anchor: ``.. _scsi_migrate_pr:``
  - Device option: `scsi-block,migrate-pr=on`
  - Default behavior:
    - Enabled by default for **versioned machine types since QEMU 11.0**
    - Disabled by default on older machine types unless explicitly set
  - Migration mechanism: source QEMU snoops `PERSISTENT RESERVATION OUT`; destination issues `PERSISTENT RESERVATION OUT` with `PREEMPT` to transfer reservation atomically before guest runs.
  - Capability masking (when migration enabled): `SIP_C` and `ATC_C` reported by `PERSISTENT RESERVATION IN / REPORT CAPABILITIES`.
- **Dependencies**:
  - `scsi-block` backend/device behavior
  - Guest-issued SCSI PR commands (`PR OUT`, `PR IN`)
  - Underlying LUN/target support for PR and PREEMPT semantics
- **Integration role**: Connects guest-level PR semantics to QEMU migration flow, aiming to preserve reservation ownership across host move.
- **Risks/limitations**:
  - QEMU does not persist snooped PR state across QEMU restart; guest must reacquire reservation after boot.
  - Reservations acquired outside the guest are not captured/migrated.
  - Snooping is guest-command-only; external initiator changes can make QEMU’s view stale.
  - Multiple guests on same host may share one SCSI initiator identity (unless FC NPIV configured), causing ambiguous behavior on same physical LUN.
  - If migration is disabled, VM migrates but reservation remains at source, which is usually unintended.
- **Study notes**:
  - Validate machine type/version when debugging PR migration behavior.
  - Confirm `migrate-pr` setting explicitly in heterogeneous/legacy deployments.
  - Investigate multi-initiator environments and NPIV setup early; stale-state and identity-collision scenarios are central failure modes.

