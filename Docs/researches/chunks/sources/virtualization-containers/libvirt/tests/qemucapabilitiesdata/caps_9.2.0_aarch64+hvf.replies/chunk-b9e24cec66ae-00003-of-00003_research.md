## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_aarch64+hvf.replies` (chunk `b9e24cec66ae-00003-of-00003`)

### Purpose
This chunk is a **QMP reply fixture** used by libvirt capability-detection tests for **QEMU 9.2.0 on aarch64+HVF**. It encodes what devices/properties/machines/options are visible so libvirt can derive feature flags deterministically.

### Important symbols and configuration surfaced
- **Device property probes (`device-list-properties`)** for:
  - Storage: `ide-hd`, `usb-storage`, `nvdimm`
  - GPU: `VGA`, `virtio-gpu-pci`, `virtio-gpu-device`
  - Memory/virtio: `virtio-balloon-pci`, `virtio-balloon-device`
  - PCI fabric: `pcie-root-port`, `virtio-iommu-pci`
  - USB passthrough: `usb-host`
- **Negative capability signals** (explicitly absent/not collected):
  - `PIIX4_PM`, `kvm-pit`, `ICH9-LPC`, `virtio-balloon-ccw` => `DeviceNotFound`
  - `scsi-block`, `scsi-generic` => “device dump was not collected…”
- **QOM property probes (`qom-list-properties`)**:
  - `memory-backend-file` (NUMA policy, prealloc, sharing, mem-path)
  - `max-arm-cpu` (ARM CPU feature surface, PMU/PAUTH/SVE-related knobs)
  - `virt-9.2-machine` and `none-machine` (machine-level config keys: ACPI, GIC, IOMMU, NVDIMM, DTB/kernel/initrd, secure/virtualization/mte)
- **Machine inventory (`query-machines`)**:
  - Many ARM boards + versioned `virt-*` machines.
  - `virt-9.2` present with alias `virt`; many older `virt-*` entries marked deprecated.
- **CPU model inventory (`query-cpu-definitions`)**:
  - ARM model set includes `host`, `max`, Cortex/Neoverse families, legacy ARM cores.
- **Command-line option schema (`query-command-line-options`)**:
  - Rich option metadata for `machine`, `drive`, `chardev`, `vnc`, `fsdev/virtfs`, etc.
- **Interrupt controller capabilities (`query-gic-capabilities`)**:
  - Emulated GICv2/v3 available; kernel-assisted mode not available (`kernel: false`).
- **CPU expansion behavior**:
  - `query-cpu-model-expansion` for `host` fails: **“requires KVM”** (expected on HVF context).

### Dependencies
- Depends on QEMU QMP/QOM introspection command outputs and type names.
- Consumed by libvirt’s qemu capabilities parsing/test harness under `tests/qemucapabilitiesdata`.
- Semantics are accelerator-specific (`hvf` vs `kvm`) and architecture-specific (`aarch64`).

### Integration role in libvirt
- Acts as a golden snapshot for capability parsing logic:
  - Detects which devices/properties libvirt may expose in domain XML generation.
  - Verifies fallback/error-path handling for missing devices and unsupported CPU expansion.
  - Anchors machine/cpu selection logic for aarch64 HVF environments.

### Risks and fragility
- **High churn risk**: property names/defaults/types in QEMU can change between minor versions, breaking fixture-based assertions.
- **Coverage gap**: “not collected” tuples for `scsi-block/scsi-generic` reduce confidence in related capability inference.
- **Accelerator mismatch risk**: host CPU expansion failure is expected here; logic must not accidentally treat it as generic aarch64 failure.
- **Ordering/duplication noise**: chunk shows repeated command blocks (`libvirt-1..4` reappearing), so parsers/tests must rely on semantics, not naive unique-id assumptions.

### Study notes
- Compare with sibling fixtures for `aarch64+kvm` to isolate HVF-specific deltas (especially CPU expansion and GIC/kernel fields).
- Track machine-level flags (`acpi`, `iommu`, `highmem*`, `gic-version`, `nvdimm`) since these strongly influence domain feature gating.
- Prioritize understanding how libvirt maps `DeviceNotFound` vs “not collected” into capability booleans; those are distinct signals in this dataset.
