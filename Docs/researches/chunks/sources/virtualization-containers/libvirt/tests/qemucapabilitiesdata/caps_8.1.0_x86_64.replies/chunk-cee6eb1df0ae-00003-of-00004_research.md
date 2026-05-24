### CHUNK Notes — `caps_8.1.0_x86_64.replies` (chunk `00003/00004`)

**Purpose**
- This chunk is a recorded QMP reply stream used by libvirt capability tests for QEMU 8.1.0 on x86_64.
- It captures how libvirt probes device properties, machine types, CPU models, CLI options, and host feature availability.

**Important symbols / configuration observed**
- Repeated `execute` / `return` pairs keyed by `"id": "libvirt-*"` (probe transaction IDs).
- `device-list-properties` for key device types: `ICH9-LPC`, `virtio-balloon-pci`, `virtio-balloon-device`, `intel-iommu`, `amd-iommu`, `pcie-root-port`, `usb-host`, `vhost-user-fs-device`, `virtio-mem-pci`, `virtio-iommu-pci`, `nvdimm`.
- Expected negative probes:
  - `virtio-balloon-ccw` → `DeviceNotFound`.
  - `scsi-block` / `scsi-generic` → “device dump was not collected”.
- `qom-list-properties` for `memory-backend-file`, `memory-backend-memfd`, `none-machine`, `generic-pc-machine`, `max-x86_64-cpu`.
- `query-machines` shows broad pc/q35 matrix; notable defaults/aliases:
  - `pc-i440fx-8.1` marked default (`alias: "pc"`).
  - `pc-q35-8.1` alias `q35`, `cpu-max: 1024`.
- `query-cpu-definitions` includes many aliases/versioned models and migration metadata (`migration-safe`, `deprecated`, `alias-of`).
- `query-command-line-options` includes rich option schemas (`machine`, `drive`, `chardev`, `vnc`, `spice`, etc.).
- `query-sev-capabilities` and `query-sgx-capabilities` return host errors (SEV device missing, SGX not enabled in KVM).
- `query-cpu-model-expansion` (`static` and `full`) resolves `host` model; `full` expansion with `hv-passthrough=true` exposes many `hv-*` and CPU feature booleans; host model string indicates AMD Ryzen 9 3900X.

**Dependencies**
- Depends on QEMU QMP/QOM schema stability for 8.1.0.
- Depends on host runtime context (KVM availability, CPU vendor/features, SGX/SEV kernel exposure), which affects returned capability sets and errors.
- Consumed by libvirt test parsers that match exact property names/types/defaults.

**Integration role**
- Acts as fixture truth data for libvirt’s capability detection logic.
- Validates feature gating and XML/domain construction decisions for devices, machine types, CPU models, and memory backends.
- Encodes both positive detections and expected failures, which are equally important for compatibility logic.

**Risks**
- Very high churn surface: tiny QEMU property/name/default changes can break fixture-based tests.
- Host-sensitive results (especially CPU expansion and security features) risk non-determinism if capture environment differs.
- Duplicate/variant naming (`sse4.1`, `sse4_1`, `sse4-1`, etc.) can cause normalization bugs.
- This chunk is partial (starts/ends mid-stream), so interpretation must avoid assumptions about earlier/later probe context.

**Study notes**
- Treat this as protocol fixture data, not hand-authored config.
- When debugging capability regressions, compare by probe family:
  1. device property diffs,
  2. machine list/default alias diffs,
  3. CPU definition/model-expansion diffs,
  4. command-line option schema diffs.
- Pay attention to ID reset (`libvirt-51` then `libvirt-1`), which suggests a new probe session or mode transition within the same fixture file.
