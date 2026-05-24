# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_s390x.xml

Source group: `group-029769-c1a0af5d96d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_s390x.xml`

### Purpose
Static libvirt test fixture capturing a full QEMU capability probe snapshot for `qemu-system-s390x` at package `v9.1.0` (`version=9001000`). It is used to regression-test capability parsing, CPU model usability logic, and machine-type exposure for s390x.

### Important symbols / configuration
- Root: `<qemuCaps>` with metadata (`emulator`, `version`, `package`, `arch`, `microcodeVersion`).
- Capability surface: large set of `<flag name='...'>` entries (device, migration, block, netdev, security, crypto, display, IOMMU, vfio, etc.).
- Dual accelerator modeling:
  - `<hostCPU type='kvm' ...>` with many enabled properties and deprecated feature lists.
  - `<hostCPU type='tcg' ...>` with narrower property set.
- CPU catalog:
  - Many `<cpu type='kvm' ... usable='yes'>` models.
  - Many `<cpu type='tcg' ... usable='no'>` with explicit `<blocker>` reasons.
  - Shows feature-compatibility matrix across generations (`z*`, `gen15*`, `gen16*`, `host`, `max`, `qemu`).
- Machine types:
  - Versioned `s390-ccw-virtio-*` entries for both `kvm` and `tcg`, with deprecation markers on older versions.
  - `default='yes'` on `s390-ccw-virtio-9.1`.
  - `acpi='no'` consistently for s390 machines.

### Dependencies
- Tied to libvirt’s qemu capability parser and its test harness for `qemucapabilitiesdata`.
- Semantically depends on QEMU’s reported schema/flags for s390x in 9.1.0.
- Indirectly aligned with KVM/TCG feature availability and CPU model definitions in QEMU.

### Integration role
- Acts as golden input for unit/integration tests that ensure libvirt:
  - Recognizes available QEMU features.
  - Correctly handles architecture-specific constraints (s390x).
  - Distinguishes `kvm` vs `tcg` CPU usability and blocker diagnostics.
  - Selects/validates machine type defaults and deprecated machine handling.

### Risks
- Snapshot drift: upstream QEMU capability changes can break tests or create false regressions.
- High maintenance footprint: very large CPU/blocker matrix is hard to review manually.
- Brittle expectations: tests that assert exact flag/model sets may fail on benign upstream reorder/add/remove changes.
- Subtle semantic risk: blocker lists encode negative capability logic; parser mistakes can silently mis-gate CPU models.

### Study notes
- Read this as a **capability contract fixture**, not runtime config.
- For analysis, prioritize:
  1. `flag` deltas between versions,
  2. `kvm` vs `tcg` `usable` transitions,
  3. machine default/deprecation changes.
- Repeated blocker families (crypto instruction sets, FP/EDAT/features) indicate expected TCG gaps versus KVM on s390x.

