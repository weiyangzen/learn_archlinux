## Chunk Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies` (chunk-2d10db534bff-00003-of-00004)

### Purpose
This chunk is a QMP reply fixture segment for libvirt capability tests on QEMU 8.2.0 (x86_64). It records command/reply pairs used to validate how libvirt detects devices, machine types, CPU models, and feature flags.

### Important symbols/configuration
- Repeated `device-list-properties` probes for key devices: `qxl`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `pcie-root-port`, `usb-host`, `vhost-user-fs-device`, `intel-iommu`, `amd-iommu`, `ICH9-LPC`, `mch`, `nvdimm`.
- Rich use of `x-*` properties (internal/compat knobs), migration toggles (`migrate-extra`, `x-early-migration`, `x-migrate-msix`), and virtio transport flags (`disable-legacy`, `packed`, `event_idx`, `indirect_desc`, `iommu_platform`).
- Machine inventory from `query-machines` includes many versioned `pc-i440fx-*` and `pc-q35-*`; default is `pc-i440fx-8.2` (`alias: pc`), and `pc-q35-8.2` has `alias: q35`.
- Large `query-cpu-definitions` and `query-cpu-model-expansion` payloads capture CPU model taxonomy, aliases, migration-safe flags, and unavailable features.
- Host expansion data shows AMD host context (`model-id` contains Ryzen 9 3900X) and hypervisor-related properties (`hv-*`, `kvm-*`, `migratable`, `hv-passthrough`).

### Dependencies
- Depends on QEMU QMP schema/behavior for 8.2.0 and x86_64.
- Depends on host/KVM runtime state for some responses (e.g., SEV/SGX errors, host CPU expansion details).
- Consumed by libvirt test logic that parses capability replies and error objects.

### Integration role
- Acts as deterministic test input for libvirt’s qemu capabilities parser.
- Verifies both success and failure parsing paths via explicit errors:
  - `DeviceNotFound` for `virtio-balloon-ccw`.
  - Missing dump marker for `scsi-block`/`scsi-generic`.
  - Runtime capability failures (`query-sev-capabilities`, `query-sgx-capabilities`).
- Supports validation of machine/cpu selection behavior and migration-related feature handling.

### Risks
- Fixture brittleness: many host-sensitive fields (CPU props, unavailable-features lists) can drift across environments.
- Internal `x-*` knobs are unstable across QEMU releases; parser expectations can break on minor changes.
- Very large CPU feature lists increase risk of accidental truncation/ordering mismatches in tests.
- Chunk is partial and ends mid-structure (`EPYC-Milan-v2` entry cut), so conclusions about full file coverage are incomplete.

### Study notes
- Common virtio capability pattern repeats across `*-pci` and backend child devices; useful for mapping inheritance-like property exposure.
- Compare `query-cpu-definitions` blocks (`libvirt-45` vs later `libvirt-2`) to study how probe stage/order changes reported unavailable features.
- `query-cpu-model-expansion` (`static` vs `full`, with `migratable=false` and `hv-passthrough=true`) is key for understanding libvirt CPU baseline vs passthrough logic.
