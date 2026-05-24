# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.xml

Source group: `group-029755-13d8679735fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.xml`
- **Purpose:** Golden test fixture capturing QEMU 10.1.0 x86_64 capability probing output for libvirt’s QEMU capability parsing/compat tests.
- **Important symbols/configuration:**  
  - Core identity: `emulator=/usr/bin/qemu-system-x86_64`, `version=10001000`, `package=v10.1.0`, `arch=x86_64`.  
  - Dense `<flag>` set for device/backend/features (virtio families, IOMMU (`intel-iommu`, `amd-iommu`), confidential guest (`tdx-guest`, SEV-related flags), storage/network/migration knobs, `iommufd`, `uefi-vars`, `nvme`, etc.).  
  - Dual host CPU blocks (`type='kvm'` and `type='tcg'`) with per-property booleans plus migratability metadata.  
  - Large CPU model matrix with `usable='yes|no'` and explicit `<blocker>` reasons.  
  - Machine type catalog for `pc-i440fx-*`, `pc-q35-*`, `microvm`, `isapc`; includes deprecation markers and max CPU limits.  
  - `<hypervCapabilities supported='yes'>` block with exposed Hyper-V features and limits.
- **Dependencies:** Generated from QEMU’s runtime introspection (QMP/capability queries) plus host CPU context; consumed by libvirt test harness that compares parsed capabilities to expected XML.
- **Integration role:** Regression anchor for x86 capability decoding, CPU model usability checks, machine-type handling, and feature gating logic in libvirt.
- **Risks:**  
  - Fixture drift when QEMU adds/removes flags or changes defaults.  
  - Host-dependent CPU/property expectations can become brittle (especially migratability/blocker lists).  
  - High-noise diffs due to very large, mostly generated content.
- **Study notes:** Focus on semantic groups: feature flags, KVM vs TCG hostCPU deltas, `usable=no` blocker patterns, machine version lifecycle, and Hyper-V capability encoding.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.xml`
- **Purpose:** Golden test fixture for QEMU 10.2.0 aarch64 capabilities used to validate libvirt’s ARM/QEMU capability parsing and compatibility behavior.
- **Important symbols/configuration:**  
  - Core identity: `emulator=/usr/bin/qemu-system-aarch64`, `version=10002000`, `package=v10.2.0`, `arch=aarch64`.  
  - `<flag>` coverage includes ARM-relevant items (`machine.virt.iommu`, `machine.virt.ras`, `machine.virt.highmem-mmio-size`, `pl011`, `arm-max-cpu`) plus broad virtio/storage/migration/network feature toggles.  
  - `hostCPU type='kvm' model='host'` shows minimal SVE/pauth (mostly false), while `hostCPU type='tcg' model='max'` enables wide SVE widths and pauth.  
  - CPU model inventory spans Cortex/Neoverse/microcontroller lines for both KVM and TCG.  
  - Extensive ARM machine catalog (`virt-*`, `sbsa-ref`, many BMC/dev boards) with deprecation annotations and per-board defaults.  
  - GIC capabilities encoded explicitly (`gic v2/v3`, kernel/emulated availability).
- **Dependencies:** QEMU aarch64 capability reporting plus host/accelerator context; read by libvirt qemucapabilities tests as expected output.
- **Integration role:** Validates ARM-specific feature negotiation, machine selection metadata, CPU model availability, and interrupt-controller capability handling.
- **Risks:**  
  - Fast-moving board/machine lists and flag churn can invalidate fixture expectations frequently.  
  - KVM vs TCG feature asymmetry (especially SVE/pauth) can cause subtle test regressions if parser assumptions are too rigid.  
  - Large generated fixture size increases maintenance overhead and review noise.
- **Study notes:** Prioritize ARM deltas vs x86 fixtures: `virt` machine knobs, GIC section, SVE property encoding, and how KVM/TCG hostCPU capability envelopes differ.

