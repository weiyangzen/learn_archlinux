## `caps_10.1.0_x86_64.replies` (chunk `00003/00004`) Research Notes

- **Purpose**
  - This chunk is a recorded QMP reply fixture used by libvirt tests to model QEMU 10.1.0 capability discovery on `x86_64`.
  - It captures management-plane introspection, not runtime guest execution.

- **Important symbols / configuration captured**
  - Repeated `device-list-properties` responses for many device types: `virtio-scsi-pci`, `vfio-pci`, `scsi-hd`, `ide-hd`, `VGA`, `vmware-svga`, `qxl`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `pcie-root-port`, `usb-host`, `vhost-user-fs-device`, etc.
  - Architecture absence signals via errors: `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw` => `DeviceNotFound` (expected for this x86_64 profile).
  - IOMMU knobs: `intel-iommu` (`pt`, `device-iotlb`, `intremap`, `aw-bits`, etc.) and `amd-iommu` (`pt`, `device-iotlb`, `xtsup`).
  - Machine inventory (`query-machines`): default machine is `pc-i440fx-10.1` (alias `pc`), `pc-q35-10.1` present (alias `q35`), many legacy machine types marked deprecated.
  - CPU model catalog (`query-cpu-definitions`): large set of named Intel/AMD generations with `migration-safe` and `unavailable-features`.
  - Host expansion (`query-cpu-model-expansion`): expanded `host` CPU props show `vendor: AuthenticAMD`, model string consistent with Ryzen-era host, and a very large feature bit map.
  - Capability negatives: `query-sev-capabilities` and `query-sgx-capabilities` fail due to missing `/dev/sev` and `/dev/sgx_vepc`.
  - CLI schema coverage (`query-command-line-options`): options like `machine`, `spice`, `iscsi`, `virtfs`, `fsdev`, `drive`, etc., with typed parameters.

- **Dependencies implied**
  - Depends on QEMU QMP schema/version behavior for 10.1.0.
  - Depends on host environment at capture time (CPU features, kernel device nodes for SEV/SGX, enabled accelerators/backends).
  - Consumed by libvirt test parsers that map these replies to internal capability flags.

- **Integration role in libvirt**
  - Serves as a regression fixture for capability probing logic (device support, machine types, CPU model handling, memory backend properties, CLI option parsing).
  - Validates translation from raw QMP data into libvirt’s domain XML and compatibility decisions.

- **Risks / fragility**
  - Highly brittle to upstream QEMU property churn (new/removed fields, default changes, renamed types).
  - Error-path fixtures (`DeviceNotFound`, missing SEV/SGX devices) are environment-sensitive and may differ across builders.
  - Very large CPU-property matrices can cause subtle parser regressions and noisy diffs.
  - This is a partial chunk ending mid-object, so conclusions must be limited to visible records.

- **Study notes**
  - Focus first on high-signal commands for capability logic: `query-machines`, `query-cpu-definitions`, `query-cpu-model-expansion`, and selected `device-list-properties`.
  - Track “default-value” fields carefully; libvirt often keys behavior off defaults vs explicit toggles.
  - Treat negative capability replies (missing devices/features) as first-class test inputs, not incidental failures.
