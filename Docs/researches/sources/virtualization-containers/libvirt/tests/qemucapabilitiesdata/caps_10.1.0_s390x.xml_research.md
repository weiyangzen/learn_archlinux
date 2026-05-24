# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.xml

Source group: `group-029753-516f106de47e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.xml`

### Purpose
Static capability snapshot used by libvirt tests to emulate `qemu-system-s390x` probing output for QEMU `v10.1.0` (`version=10001000`). It is test fixture data, not runtime logic.

### Important symbols / configuration
- Root metadata:
  - `<emulator>/usr/bin/qemu-system-s390x</emulator>`
  - `<package>v10.1.0</package>`, `<arch>s390x</arch>`
  - `<microcodeVersion>39100286</microcodeVersion>`
- Capability flags (`<flag name='...'>`):
  - Broad feature surface: virtualization (`kvm`, `tcg`), device models (virtio, vfio, usb, nvme), migration/state (`dbus-vmstate`, dirty-rate/stat flags), memory backends (`memfd`, file reserve/prealloc), security/confidential guest (`s390-pv-guest`, `confidential-guest-support`), networking (`netdev.*`, vhost variants), display/graphics (`vnc`, `egl-headless`, `display-dbus`, virtio-gpu variants).
- CPU capability model split:
  - Separate `<hostCPU type='kvm'>` and `<hostCPU type='tcg'>`.
  - Large `<cpu ... usable='yes|no'>` catalog per accelerator, with `<blocker>` entries explaining why a model is unusable.
  - Frequent blocker/deprecation marker: `csske`; also many crypto/vector/FP-related blockers under TCG.
- Machine types:
  - Versioned `s390-ccw-virtio-*` machine definitions for both `kvm` and `tcg`.
  - `10.1` marked default; older lines marked `deprecated='yes'`.
  - `acpi='no'` consistently for this arch family.

### Dependencies
- Consumed by libvirt’s qemu capabilities test harness/parsers expecting this exact XML schema (`qemuCaps`, `flag`, `hostCPU`, `cpu`, `machine`, blockers/deprecation nodes).
- Semantically tied to QEMU’s s390x capability reporting behavior and machine/cpu naming conventions.

### Integration role
- Regression anchor for:
  - Capability detection logic.
  - CPU model usability/blocker handling.
  - Machine type default/deprecation selection.
  - Feature gating decisions in libvirt XML translation/validation paths.

### Risks
- High churn risk: QEMU feature names, CPU models, or blockers can change; stale fixture can cause false regressions or mask real incompatibilities.
- Architecture-specific complexity: s390x-specific blockers/deprecated features (especially `csske`) may be misinterpreted in generic code paths.
- Large fixture size increases maintenance overhead and review difficulty.

### Study notes
- Read this as a “golden probe output” snapshot, not hand-curated design data.
- Focus on patterns rather than every CPU entry:
  - `kvm` side has many usable models; `tcg` side is heavily blocker-constrained.
  - Default machine is newest (`s390-ccw-virtio-10.1`) with compatibility history preserved.
- For debugging test failures, first diff:
  1. `flag` set changes,
  2. `usable` flips for CPU models,
  3. machine default/deprecation transitions.

