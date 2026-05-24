## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies` (bytes 524288–786432)

### Purpose
This chunk is a captured QMP reply fixture for libvirt capability detection against QEMU 9.0.0 on x86_64. It encodes what devices, machine properties, CPU models/features, and CLI options libvirt should see and parse during `qemuCaps` probing.

### Important symbols / configuration seen
- Sequential probe records with `execute` / `return|error` pairs and stable IDs (`libvirt-17`…`libvirt-51`, then wraps back to `libvirt-1`).
- Heavy use of:
  - `device-list-properties` (device feature matrix)
  - `qom-list-properties` (QOM object/machine properties)
  - `query-machines`, `query-cpu-definitions`, `query-command-line-options`
  - `query-cpu-model-expansion` (`static` and `full`)
- Device/property coverage includes:
  - Graphics: `VGA`, `vmware-svga`, `qxl`, `virtio-gpu-pci`, `virtio-gpu-device`
  - Memory/virtio: `virtio-balloon-pci/device`, `virtio-mem-pci`, `nvdimm`, `memory-backend-file`, `memory-backend-memfd`
  - IOMMU/chipset/root port: `intel-iommu`, `virtio-iommu-pci`, `ICH9-LPC`, `mch`, `pcie-root-port`
  - Passthrough/fs: `usb-host`, `vhost-user-fs-device`
- Machine inventory shows legacy + modern pc/q35 variants, aliases (`q35`, `pc`), default machine (`pc-i440fx-9.0`), and large `cpu-max` differences (e.g., q35 up to 4096).
- CPU expansion output exposes host-like AMD profile (`AuthenticAMD`, Ryzen 9 3900X string) and large feature flag surface (KVM/Hyper-V toggles included when `hv-passthrough=true`).

### Dependencies and interfaces
- Depends on QMP schema stability: enum names (`OnOffAuto`, `PCIELinkSpeed`, etc.), property names, and type tags (`child<>`, `link<>`, `size`, `strList`).
- Consumed by libvirt tests that compare expected capability parsing outcomes against this serialized reply stream.

### Integration role
- Acts as golden test input to validate libvirt behavior across:
  - device availability detection,
  - per-device option recognition,
  - CPU model compatibility/migration safety logic,
  - machine-type default/alias resolution,
  - feature gating for confidential compute and SGX/SEV paths.

### Risks / edge cases
- Intentional negative cases must be preserved exactly:
  - `DeviceNotFound` for absent devices (`virtio-balloon-ccw`, `scsi-*` tuple dump gap).
  - SEV/SGX capability failures (`/dev/sev` missing, SGX not enabled in KVM).
- Some errors look synthetic/inconsistent (e.g., `amd-iommu` request returning `"example-device"` in error text), which may be deliberate fixture behavior; changing them can break parser expectations.
- Duplicate/second probe sequence appears in-chunk (`libvirt-1`, `libvirt-2` reappearing), suggesting multi-phase capture; ordering matters for tests.

### Study notes
- Treat this as protocol transcript, not hand-edited config.
- When updating QEMU/libvirt versions, diff:
  1. added/removed device properties,
  2. machine defaults/aliases,
  3. CPU model `unavailable-features`,
  4. expected error signatures/messages.
