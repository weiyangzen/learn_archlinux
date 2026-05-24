# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.xml

Source group: `group-029757-58cc96ab3a25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.xml`

- **Purpose:** Static libvirt test fixture representing QEMU `v10.2.0` capability probing on `x86_64` (`/usr/bin/qemu-system-x86_64`), used to validate capability parsing and feature gating logic.
- **Important symbols/configuration:** Large `<flag>` set for device/backends (VFIO, vhost-user, virtio-*), storage/network/migration features, confidential guest hooks (`tdx-guest`, `sev-*`), IOMMU (`intel-iommu`, `amd-iommu`), and control-plane queries (`query-*`, `qom-list-get`).
- **CPU model data:** Contains separate `hostCPU` blocks for `kvm` and `tcg`, plus a very large CPU-model compatibility matrix (`usable='yes|no'` with `<blocker>` features). `kvm` host block reflects an AMD Ryzen 9 9950X-like feature surface; many Intel VMX features are explicitly false.
- **Machine coverage:** Extensive x86 machine catalog (`pc-i440fx-*`, `pc-q35-*`, `microvm`, `isapc`, `x-remote`) with deprecation/default markers and max CPU limits.
- **Integration role:** Feeds libvirt qemu-capability regression tests, especially around CPU baseline/expansion/comparison, machine-type defaults, hotplug limits, and feature-to-XML mapping.
- **Risks:** Snapshot is highly sensitive to upstream QEMU schema/feature renames and host-dependent CPU/microcode details; any change can cause fixture drift and brittle tests.
- **Study notes:** Focus on semantics of `usable='no'` + `blocker`, differences between `kvm` and `tcg` feature surfaces, and the `hypervCapabilities` block (x86-specific behavior validation).

### FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.xml`

- **Purpose:** Static libvirt test fixture for QEMU `v11.0.0` capabilities on `aarch64` (`/usr/bin/qemu-system-aarch64`), used for ARM-side capability parsing and compatibility tests.
- **Important symbols/configuration:** Includes ARM-relevant flags (`machine.virt.iommu`, `machine.virt.ras`, `machine.virt.highmem-mmio-size`, `pl011`, `arm-max-cpu`, `scsi-block.migrate-pr`, `query-block-flat`) plus broad virtio/vhost/migration/query support.
- **CPU model data:** `kvm` host CPU is `model='host'` with `migratability='no'`, SVE widths mostly false in this snapshot; `tcg` host CPU is `model='max'` with SVE widths true and pointer-auth (`pauth`) enabled. Large ARM CPU list (cortex/neoverse/etc.) for both accelerators.
- **Machine coverage:** Heavy focus on `virt-*` and many ARM board/BMC machine types (including deprecated markers), with GIC declarations at end (`gic v3 emulated-only`, `gic v2 kernel+emulated`).
- **Integration role:** Validates libvirt’s ARM capability translation for machine selection, accelerator-dependent CPU exposure, and ARM interrupt-controller constraints.
- **Risks:** Board/machine inventory and ARM CPU catalogs evolve quickly between QEMU releases; fixture can stale fast and produce noisy regressions if generator expectations lag.
- **Study notes:** Compare `kvm` vs `tcg` hostCPU SVE/pauth behavior, track `virt-*` version deprecation flow, and treat ARM machine list as canonical input for libvirt machine filtering tests.

