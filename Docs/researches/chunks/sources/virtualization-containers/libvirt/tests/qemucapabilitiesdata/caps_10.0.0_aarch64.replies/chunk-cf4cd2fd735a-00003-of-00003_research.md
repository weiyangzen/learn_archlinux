## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies` (chunk `00003/00003`)

### Purpose
This chunk is a captured QMP reply fixture for libvirt capability probing on **QEMU 10.0.0 aarch64**. It encodes what devices/properties exist (or fail to exist) so libvirt tests can validate capability detection and feature gating.

### Important symbols/configuration surfaced
- Repeated `device-list-properties` responses for major device classes:
  - Virtio PCI devices (`virtio-net-pci`, `virtio-scsi-pci`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`)
  - Passthrough/storage/display (`vfio-pci`, `scsi-hd`, `ide-hd`, `usb-storage`, `VGA`, `nvdimm`, `pcie-root-port`, `vhost-user-fs-device`)
- Arch/platform absence captured as explicit errors:
  - `virtio-*-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`, `usb-host` => `DeviceNotFound`
  - `scsi-block`/`scsi-generic` marked as “dump not collected for this version+device tuple”
- QOM property probes:
  - `memory-backend-file`, `memory-backend-memfd` (NUMA policy, prealloc, hugepage knobs)
  - `max-arm-cpu` (SVE widths, `pauth`, `pmu`, `aarch64`, KVM timing flags)
  - `virt-10.0-machine` and `none-machine` (machine-level ACPI/IOMMU/highmem/DTB/NVDIMM controls)
- Platform inventories:
  - `query-machines` includes `virt-10.0` (alias `virt`) and many board models with deprecation flags.
  - `query-cpu-definitions` and `query-cpu-model-expansion` for `host` and `max`.
  - `query-gic-capabilities` shows GICv3 (kernel+emulated) and emulated GICv2.
- Behavior edge:
  - `query-cpu-model-expansion` with `hv-passthrough` returns `GenericError` (“unexpected parameter”), useful as a negative capability expectation.

### Dependencies
- Depends on QEMU QMP/QOM schema and exact property names/defaults.
- Consumed by libvirt qemu capability test machinery (`qemucapabilitiesdata` fixtures).
- Implicitly tied to architecture (`aarch64`) and QEMU version (`10.0.0`), including experimental `x-*` properties.

### Integration role
This data is a golden snapshot used to ensure libvirt:
- Maps supported devices/features correctly for aarch64.
- Rejects/omits unsupported device families.
- Handles migration-, IOMMU-, virtio-, and machine-level knobs consistently across upgrades.

### Risks
- High brittleness: default values and `x-*` debug/compat properties can change between QEMU versions.
- False regressions if probe collection is incomplete (`not collected` tuples).
- Arch confusion risk: ccw/legacy PC device absence is expected on this target and must not be treated as failures.
- Duplicate/reshuffled probe sequences in the fixture can complicate parser assumptions if order-sensitive.

### Study notes
- Treat this as **partial-file context**: chunk starts/ends mid-stream, so global sequencing should be confirmed against earlier chunks.
- For regression analysis, prioritize:
  - device presence/absence transitions,
  - default flips on virtio flags (`event_idx`, `packed`, `iommu_platform`, etc.),
  - machine-level flags (`acpi`, `iommu`, `highmem*`, `gic-version`),
  - CPU feature exposure (`sve*`, `pauth`, `pmu`).
