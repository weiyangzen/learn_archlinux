# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.xml

Source group: `group-029771-6f6ab738ba4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.xml`

- **Purpose:** Static libvirt test fixture describing QEMU capability probing output for `qemu-system-s390x` version `v9.2.0` (`version=9002000`) on `s390x`. It is used as expected data for capability parsing/regression tests.
- **Important symbols/configuration:**
- Top-level identity: `<emulator>`, `<package>v9.2.0</package>`, `<arch>s390x</arch>`, `<microcodeVersion>39100247</microcodeVersion>`.
- Large `<flag name='...'>` set encodes feature gates (device support, migration features, crypto, display/input, IOMMU/VFIO, storage/network backends, etc.).
- Two host CPU baselines: `<hostCPU type='kvm' model='gen16a-base'>` and `<hostCPU type='tcg' model='gen15a-base'>` with per-feature booleans plus deprecated feature lists.
- Extensive `<cpu ... usable='yes|no'>` matrices for `kvm` and `tcg`; `tcg` entries include explicit `<blocker>` reasons for unsupported features.
- Machine compatibility lists for both `kvm` and `tcg` (`s390-ccw-virtio-*`), with `default='yes'` at `9.2`, `maxCpus='248'`, `acpi='no'`, and many older machine types marked `deprecated='yes'`.
- **Dependencies:**
- libvirt QEMU capability parser/test harness that consumes this XML schema.
- QEMU capability naming conventions (flag names, CPU model names, blocker tokens) must stay synchronized with libvirt enums/expectations.
- Architecture-specific semantics for `s390x` (`virtio-ccw`, `zpci`, `s390-pv-guest`, etc.).
- **Integration role:**
- Acts as a golden snapshot to validate that libvirt correctly interprets QEMU 9.2.0 s390x capabilities and keeps command/domain generation logic feature-gated correctly.
- Supports cross-version behavior checks via machine-type lists and deprecated markers.
- **Risks:**
- High churn surface: any QEMU capability rename/add/remove can break tests.
- Very large blocker lists are easy to desynchronize from parser logic or from companion `.replies`/domaincaps fixtures.
- Mixed `kvm` vs `tcg` capability coverage can hide regressions if tests accidentally assert against the wrong virtualization type.
- Deprecated feature handling (`deprecatedFeatures`, old machine types) is regression-prone if removal policies change.
- **Study notes:**
- Read in layers: metadata -> flags -> hostCPU -> cpu usability/blockers -> machines.
- For debugging failures, map failing libvirt capability enum to exact `<flag>`/`<blocker>` token in this file first.
- Compare `kvm` “usable=yes” CPU set versus `tcg` blocker-heavy set to understand expected emulation limits on s390x.

