## CHUNK Notes — [caps_11.0.0_aarch64.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies)

**Purpose**
- This chunk captures late-stage QMP/QOM probe replies for the `aarch64` capability fixture (`libvirt-*` request/response IDs).
- It encodes what QEMU 11.0 exposes on ARM for device properties, machine types, CPU models, memory backends, and CLI options.
- In tests, this acts as a golden input for libvirt capability parsing and feature gating.

**Important symbols/configuration surfaced**
- `device-list-properties` coverage for key devices: `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `VGA`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `usb-host`, `usb-storage`, `usb-redir`, `scsi-hd/block/generic`, `pcie-root-port`, `nvdimm`.
- Architecture-negative probes returning `DeviceNotFound`: `virtio-*-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit` (expected non-s390/x86 style absence on this target).
- `qom-list-properties` for `memory-backend-file`/`memfd` and machine objects (`virt-11.0-machine`, `none-machine`) shows tunables for NUMA policy, prealloc, memory sharing, ACPI/DT knobs, IOMMU, CXL/NVDIMM, GIC, TrustZone, MTE.
- `query-machines` reveals large ARM board matrix, with `virt-11.0` aliased as `virt`, multiple deprecated `virt-*` versions, and board-specific CPU defaults.
- `query-cpu-definitions` + `query-cpu-model-expansion` for `host` and `max` expose SVE/PAUTH/PMU feature vectors.
- `query-gic-capabilities`: emulated GICv3 (no kernel accel) and GICv2 with kernel support.
- `query-command-line-options` includes broad option metadata (`machine`, `drive`, `chardev`, `spice`, `vnc`, etc.), used for compatibility interpretation.

**Dependencies**
- Depends on QEMU QMP command schema stability and object/property names.
- Depends on ARM target build composition (which machine boards/devices are compiled in).
- Consumed by libvirt qemu capability parsing tests and downstream feature filters.

**Integration role**
- Validates that libvirt interprets ARM-specific capability surfaces correctly: virtio feature flags, memory backend support, machine selection/deprecation, CPU model expansion, and unsupported device handling.
- Helps ensure domain XML translation only enables features present in this exact QEMU/arch profile.

**Risks**
- Highly brittle to QEMU default/property churn (`x-*` debug/internal properties are especially volatile).
- Repeated command blocks (`libvirt-1..5` appear again) can hide parser assumptions about uniqueness/order.
- Partial chunk boundaries may omit context on setup/teardown and earlier probe rationale.

**Study notes**
- Treat `DeviceNotFound` entries as intentional negative capability signals, not failures.
- For libvirt mapping work, prioritize: `virtio-*` feature toggles, `vfio-pci` migration-related flags, `virt-11.0-machine` ACPI/IOMMU/GIC knobs, and CPU `host` vs `max` model deltas.
