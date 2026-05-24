# Research: sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/ppc64/pseries-7.2.json

Source group: `group-036817-fccdf9cd0443`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/ppc64/pseries-7.2.json`

**Purpose**
- Static vmstate reference for QEMU `pseries-7.2` (ppc64) used by the vmstate static checker.
- Encodes expected migration-state layout per device/type so tests can catch migration ABI drift.

**Important symbols / configuration**
- Root machine marker: `vmschkmachine.Name = "pseries-7.2"`.
- Per-entry schema pattern:
  - `Name`, `version_id`, `minimum_version_id`
  - `Description` with `name`, version bounds, `Fields`, optional `Subsections`
  - Field metadata: `field`, `version_id`, `field_exists`, `size`, optional nested `Description`
- Notable device families represented:
  - sPAPR platform: `spapr-nvram`, `spapr-vty`, `spapr-vscsi`, `spapr-vlan`, `spapr-wdt`, `spapr-rtc`, `spapr-xive`
  - Interrupt/XIVE/ICS: `xive-source`, `xive-tctx`, `ics`, `ics-spapr`
  - Storage/network/fw: `scsi-hd`, `scsi-cd`, `fw_cfg`, `fw_cfg_io`, `fw_cfg_mem`
- Compatibility/version-switch example:
  - `fw_cfg.cur_offset` appears with `field_exists: true` at `version_id: 0` and again at `version_id: 2` with `field_exists: false`, indicating version-conditional layout handling.

**Dependencies**
- QEMU migration/vmstate subsystem conventions (versioned fields/subsections).
- Device vmstate definitions in corresponding QEMU device implementations (sPAPR, XIVE, SCSI, fw_cfg, PCI host).
- Test harness that consumes this JSON for static validation.

**Integration role**
- Acts as an architecture+machine-version baseline fixture in CI/tests.
- Cross-check point between runtime vmstate declarations and expected serialized schema for backward migration compatibility.

**Risks / fragility**
- High churn risk when device vmstate structs evolve; stale JSON causes test failures.
- Deep nesting/repeated shared blocks (`spapr_vio`, `ics/irq`, `SCSIDevice`) increases maintenance error probability.
- `field_exists` semantics are subtle; misinterpreting version gating can create false positives/negatives in checks.
- Multiple `fw_cfg*` entries may diverge unintentionally if not updated consistently.

**Study notes**
- Read this as a declarative migration ABI map, not runtime config.
- Start from repeated primitives (`spapr_vio`, `ics/irq`, `fw_cfg` subsections) to understand most entries quickly.
- Version triad (`version_id`, `minimum_version_id`, per-field `version_id`) is the key to compatibility reasoning.

