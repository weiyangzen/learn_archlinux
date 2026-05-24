## FILE: `sources/virtualization-containers/qemu/tests/data/vmstate-static-checker/x86_64/pc-q35-7.2.json`

### Purpose
This JSON is a machine-specific vmstate schema fixture for QEMU tests (`pc-q35-7.2`, `x86_64`).  
It captures expected migration-state layout metadata (devices, fields, versions, subsection structure) for static compatibility checking.

### Important Symbols / Configuration
- Top-level machine selector:
  - `vmschkmachine.Name = "pc-q35-7.2"`.
- Each device block (`fw_cfg`, `ICH9-LPC`, `ich9-ahci`, `ioapic`, `ps2-kbd`, etc.) uses:
  - `Name`, `version_id`, `minimum_version_id`
  - `Description` with nested `Fields` and optional `Subsections`.
- Field descriptor schema is consistent:
  - `field`, `version_id`, `field_exists`, `size`, optional nested `Description`.
- Strong version-gating patterns appear, e.g.:
  - same field toggled across versions (`cur_offset` in `fw_cfg*`)
  - subsection-level versioning (`serial/*`, `ich9_pm/*`, `pckbd/extended_state`).
- Reused structural types are embedded repeatedly:
  - `PCIDevice`, `i8259`, `i8254`, `Fifo8`, `PS2 Common State`, AHCI/IDE nested state.

### Dependencies
- Depends on QEMU’s migration/vmstate model naming and version contracts.
- Coupled to `pc-q35-7.2` machine composition (ICH9, Q35 PCI host, ACPI/SMBus/AHCI/legacy ISA set).
- Consumed by vmstate static-checker test logic in this repo (path indicates test data fixture role).

### Integration Role
- Serves as a golden reference for regression detection in migration ABI/state layout.
- Verifies that device vmstate definitions for this machine type remain compatible with expected version/field presence rules.
- Covers both modern chipset devices and legacy compatibility devices, reflecting full board migration surface.

### Risks
- Fixture drift risk: legitimate upstream vmstate evolution can cause noisy test failures if fixture is not updated in lockstep.
- Manual-edit risk: very large nested structure is error-prone (wrong `size`, `version_id`, or `field_exists`).
- Interpretation risk: `field_exists` transitions are subtle; incorrect assumptions can hide real migration incompatibilities.
- Duplication risk: repeated embedded schemas (`PCIDevice`, `i8259`, `i8254`) can become inconsistently updated.

### Study Notes
- Read this file as a compatibility contract, not runtime config.
- Review by subsystem to reduce cognitive load:
  - firmware (`fw_cfg*`, `vmgenid`, `vmcoreinfo`)
  - interrupt/timer legacy (`i8259`, `ioapic`, `i8254`, `i8257`)
  - chipset/ACPI (`ICH9-LPC`, `ICH9-SMB`, `mch`)
  - storage (`ich9-ahci`, `cfi.pflash01`)
  - input/serial (`i8042*`, `ps2-*`, `isa-serial`).
- Prioritize diffing `version_id/minimum_version_id` and subsection names across machine-version files when investigating migration compatibility changes.
