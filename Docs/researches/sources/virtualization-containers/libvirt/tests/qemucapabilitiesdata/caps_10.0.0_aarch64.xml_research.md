# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.xml

Source group: `group-029750-43705609241b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/README.rst`
- **Purpose**: Defines how QEMU capability fixtures are named, generated, and consumed by libvirt tests.
- **Important symbols/config**:  
  - Naming contract: `caps_$QEMUVERSION_$ARCHITECTURE[+$VARIANT].{replies|xml}`.  
  - Variant semantics (`+hvf`, `+amdsev`, `+inteltdx`).  
  - Capture/generation flow: `tests/qemucapsprobe` -> `.replies` -> `VIR_TEST_REGENERATE_OUTPUT=1 ninja test`.  
  - Manual edit helper: `scripts/qemu-replies-tool.py`.
- **Dependencies**: QEMU binary on target arch, hardware accel access (ex: `/dev/kvm`), libvirt test harness.
- **Integration role**: Governs fixture lifecycle used by `qemucapabilitiestest`, `domaincapstest`, `qemuxmlconftest`, and QMP schema validation paths.
- **Risks**: Host-specific drift in dumps; manual `.replies` edits can desync numbering/schema; unreleased-version dumps can become stale if not updated at final release.
- **Study notes**: Treat this as the contract file for any capability data change; validate naming + regen path before reviewing XML diffs.

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.xml`
- **Purpose**: Snapshot of libvirt-parsed QEMU 10.0.0 capabilities for `aarch64`.
- **Important symbols/config**:  
  - Metadata: `package v10.0.0`, `version 10000000`, `arch aarch64`.  
  - Capability flags include accel/device/migration/security features (`kvm`, `tcg`, `virtio-*`, `iommufd`, `confidential-guest-support`, `virtio-mem-*`, `query-stats*`, etc.).  
  - Dual execution contexts: separate `hostCPU` + CPU/machine inventories for `type='kvm'` and `type='tcg'`.  
  - `hostCPU` (kvm) shows SVE granularity and `pauth`; TCG host model is `max`.  
  - Machine matrix includes many `virt-*` versions and board targets; GIC support explicitly lists v2/v3.
- **Dependencies**: QEMU aarch64 feature set, KVM host CPU exposure, libvirt capability parser.
- **Integration role**: Baseline fixture for arch-specific domain capability and XML behavior tests on ARM.
- **Risks**: Very broad machine list can cause noisy diffs across QEMU updates; host CPU feature bits (SVE widths, pauth) are environment-sensitive and may destabilize expectations if recaptured on different hardware.
- **Study notes**: For regressions, first classify changes by class (flag vs CPU model vs machine alias/default) before judging behavioral impact.

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.xml`
- **Purpose**: Snapshot of QEMU 10.0.0 capabilities for `ppc64`.
- **Important symbols/config**:  
  - Metadata: `package v10.0.0`, `arch ppc64`, KVM+TCG both present.  
  - Large feature surface with pseries/spapr-specific items (`spapr-pci-host-bridge*`, `spapr-vty`, `spapr-tpm-proxy`) plus modern virtio/vhost flags.  
  - Extremely large CPU catalog (POWER generations + legacy PPC aliases), duplicated across `kvm`/`tcg`; many alias-like names without `typename` in some entries.  
  - Machine defaults differ by accel mode: KVM pseries defaults to `host-powerpc64-cpu`; TCG defaults skew to emulated POWER models (often `power9`/`power10` families).
- **Dependencies**: QEMU ppc64 machine/CPU model registry, host accelerator mode, libvirt XML capability parsing.
- **Integration role**: High-coverage fixture for POWER-family CPU model handling, machine-version compatibility, and accel-dependent defaults.
- **Risks**: High maintenance burden from huge CPU alias set; subtle defaultCPU/default machine changes can create regressions in guest CPU selection logic; duplicated kvm/tcg sections increase chance of inconsistent updates.
- **Study notes**: When diffing this file, prioritize `defaultCPU`, `default='yes'`, `deprecated='yes'`, and pseries/powernv entries over raw CPU count churn.

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.xml`
- **Purpose**: Snapshot of QEMU 10.0.0 capabilities for `s390x`, including extensive CPU usability/blocker data.
- **Important symbols/config**:  
  - Metadata: `package v10.0.0`, `arch s390x`.  
  - Arch-specific flags: `virtio-ccw`, `vfio-ccw`, `vfio-ap`, `zpci`, `s390-pv-guest`, `virtio-mem-ccw`, `virtio-ccw.loadparm`, CPU model query extensions.  
  - KVM `hostCPU` model `gen16a-base` with explicit `deprecatedFeatures` and `hostDeprecatedFeatures`.  
  - TCG section is dominated by `usable='no'` CPU models with long `<blocker>` lists (crypto/vector/facility gaps), making capability constraints explicit.  
  - Machine set centers on `s390-ccw-virtio-*` version line with deprecation markers.
- **Dependencies**: QEMU s390x CPU facility modeling, host capabilities (KVM vs TCG), libvirt CPU-compatibility logic.
- **Integration role**: Critical fixture for s390 CPU-baseline/expansion/comparison behavior and for validating libvirt handling of unusable CPU models under TCG.
- **Risks**: Very large blocker matrices are fragile to upstream naming/feature changes; easy to introduce parser/test regressions around deprecated features and unusable CPU reporting; accel-mode divergence is substantial.
- **Study notes**: For s390 failures, inspect: `usable` transitions, blocker set changes, and `s390-ccw-virtio-*` default/deprecated fields before device-flag noise.

