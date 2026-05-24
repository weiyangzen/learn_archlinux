## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies` (chunk `00003/00004`)

### Purpose
This chunk is a recorded QMP conversation fixture used by libvirt tests to model QEMU 10.2.0 capability probing on x86_64.  
It captures request/response pairs (`"execute"` + `"return"`/`"error"`) that libvirt parses into internal capability flags.

### Important symbols and configuration surfaced
- ID-correlated probe stream: `libvirt-8` through `libvirt-51` (in this slice).
- Heavy use of:
  - `device-list-properties` for many device types (`virtio-scsi-pci`, `vfio-pci`, `virtio-gpu-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `usb-*`, `scsi-*`, etc.).
  - `qom-list-properties` for object/machine types (`memory-backend-file`, `memory-backend-memfd`, `generic-pc-machine`, `none-machine`, `max-x86_64-cpu`).
  - `query-machines`, `query-cpu-definitions`, `query-command-line-options`, `query-cpu-model-expansion`.
- Negative capability markers are explicit:
  - `DeviceNotFound` for `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw` (expected for x86_64 context).
  - `query-sev-capabilities` error: SEV unavailable.
  - `query-sgx-capabilities` error: missing `/dev/sgx_vepc`.
- Machine matrix shows both modern and deprecated pc/q35 variants; aliases include `pc` and `q35`.
- CPU data is extensive:
  - Large model catalog with versioned aliases and `unavailable-features`.
  - Host expansion shows AMD host fingerprinting (`model-id` includes Ryzen 9 9950X) and migratability-sensitive deltas (e.g., `invtsc` differs between expansions).

### Dependencies and integration role
- Depends on QMP schema behavior and exact emitted defaults/types from QEMU 10.2.0.
- Feeds libvirt `qemucapabilities` parser tests; test logic likely expects exact property presence/defaults/error classes by probe ID.
- Integrates with other chunks of the same file to form one full probe transcript.

### Risks
- High brittleness to QEMU drift: property names/defaults, option lists, and ordering can change between versions.
- Host-environment sensitivity: SEV/SGX and some CPU expansion fields depend on kernel/device availability.
- Alias/synonym-heavy CPU feature space increases parser/normalization risk.
- This chunk ends mid-object (`libvirt-51`), so interpretation must be completed with next chunk.

### Study notes
- Treat this as golden compatibility data, not normative docs.
- When debugging failures, compare by probe ID and command type first, then by field-level deltas.
- Pay special attention to:
  - expected `DeviceNotFound` entries,
  - machine alias/default flags,
  - `query-cpu-model-expansion` differences under `migratable` settings.
