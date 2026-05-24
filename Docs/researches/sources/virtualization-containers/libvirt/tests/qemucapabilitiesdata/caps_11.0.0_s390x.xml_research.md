# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.xml

Source group: `group-029758-4f04488a10c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.xml`

**Purpose**
- Static capability snapshot fixture for libvirt’s QEMU capability tests on `s390x` (`package v11.0.0`, `version 11000000`).
- Encodes what libvirt should parse/derive from a QEMU probe result for both `kvm` and `tcg` accelerators.

**Important symbols / configuration**
- Core metadata: `<emulator>/usr/bin/qemu-system-s390x</emulator>`, `<arch>s390x</arch>`, `<microcodeVersion>39100286</microcodeVersion>`.
- Capability flags are broad and modern (examples): `kvm`, `tcg`, `s390-pv-guest`, `confidential-guest-support`, `iommufd`, `virtio-mem-*`, `query-stats*`, `display-dbus`, `nvme`, `vhost-user-fs`, `dbus-vmstate`.
- Separate host CPU baselines:
  - `hostCPU type='kvm' model='gen17a-base'` with many enabled properties.
  - `hostCPU type='tcg' model='gen15a-base'` with many properties disabled.
- CPU model matrix is exhaustive for `kvm` and `tcg`:
  - `kvm`: many models usable, but several blocked by `csske`.
  - `tcg`: most models marked `usable='no'` with long `blocker` lists (especially crypto/ISA features).
- Machine types listed per accelerator: `s390-ccw-virtio-*` (5.1 through 11.0), with older versions marked `deprecated='yes'`; default is `s390-ccw-virtio-11.0`; `acpi='no'`.

**Dependencies**
- Consumed by libvirt test code that parses qemuCaps XML fixtures from `tests/qemucapabilitiesdata`.
- Semantically depends on QEMU’s reported capabilities/CPU model naming for `s390x` in 11.0.0.
- Implicit dependency on libvirt’s internal capability flag names and CPU usability/blocker logic.

**Integration role**
- Regression anchor for:
  - feature-flag detection,
  - CPU model usability/blocker handling,
  - machine-type default/deprecation handling,
  - accelerator-specific behavior (`kvm` vs `tcg`) on `s390x`.

**Risks**
- High churn risk: QEMU capability names, CPU properties, or blockers can change between versions and break fixture-based expectations.
- Very large blocker lists are brittle and hard to review; small upstream changes can cause noisy test diffs.
- Microcode/host-model-specific details may overfit to one probe environment.

**Study notes**
- Treat this as a golden snapshot, not normative architecture documentation.
- For debugging failures, focus first on:
  - changed `<flag>` entries,
  - `usable` flips in `<cpu>` entries,
  - machine `default`/`deprecated` transitions,
  - `kvm` vs `tcg` divergence in hostCPU properties and blocker sets.

