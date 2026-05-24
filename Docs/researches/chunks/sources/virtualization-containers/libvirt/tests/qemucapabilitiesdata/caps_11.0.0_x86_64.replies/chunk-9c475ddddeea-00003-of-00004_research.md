## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies` (chunk `00003/00004`)

**Purpose**
- Captures recorded QMP replies for a QEMU 11.0.0 x86_64 capability probe run used by libvirt tests.
- This chunk is mostly mid/late probe data: device property introspection, machine/cpu inventory, CLI option surface, and host CPU expansion.

**Important symbols/configuration seen**
- Request/response IDs: sequential `libvirt-8` through `libvirt-50`, mapping specific probe commands to expected replies.
- Heavy `device-list-properties` coverage for:
  - Virtio families (`virtio-net-*`, `virtio-scsi-pci`, `virtio-gpu-pci/device`, `virtio-balloon-pci/device`, `virtio-mem-pci`, `virtio-iommu-pci`)
  - Passthrough/host devices (`vfio-pci`, `usb-host`, `usb-redir`, `usb-storage`)
  - Storage (`scsi-hd`, `ide-hd`, `scsi-block`, `scsi-generic`)
  - Chipset/platform (`PIIX4_PM`, `ICH9-LPC`, `mch`, `pcie-root-port`, `intel-iommu`, `amd-iommu`)
- Architecture-negative capability checks:
  - `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw` return `DeviceNotFound` (expected on x86_64).
- `query-machines` snapshot:
  - `pc-i440fx-11.0` is default (`alias: "pc"`), `pc-q35-11.0` available (`alias: "q35"`), many older machine types marked deprecated.
- `query-cpu-definitions`:
  - Large x86 CPU model catalog with versioned aliases and `unavailable-features`; `host`/`max` not migration-safe, many static models migration-safe.
- `query-command-line-options`:
  - Enumerates option schemas (notably `machine`, `spice`, `drive`, `chardev`, etc.) and accepted parameter names/types.
- Security capability probes:
  - `query-sev-capabilities` fails: `SEV is not enabled in KVM`.
  - `query-sgx-capabilities` fails: missing `/dev/sgx_vepc`.
- `query-cpu-model-expansion` for `host`:
  - Expands to `base` with extensive feature map; identifies host vendor/model (`AuthenticAMD`, Ryzen 9 9950X in this capture).

**Dependencies**
- Depends on QEMU QMP schema and runtime host state (kernel/KVM config, SGX device node availability, CPU flags).
- Depends on libvirt capability parsing logic that consumes these fixed replies in tests.

**Integration role in repo/tests**
- Serves as a golden fixture for regression tests validating libvirt’s QEMU capability detection and normalization for x86_64 on QEMU 11.0.0.
- Ensures libvirt behavior remains stable when interpreting:
  - device property defaults/types,
  - machine type deprecations/defaults,
  - CPU model inventory/feature availability,
  - expected error paths for unsupported features.

**Risks**
- High brittleness to QEMU drift: property names/defaults, machine lists, and CPU model sets change frequently between releases.
- Host-coupled portions (`host` CPU expansion, SEV/SGX probe errors) can mismatch if regenerated on different hardware/kernel configs.
- Very large feature maps increase maintenance overhead and make diffs noisy.
- Chunk is truncated at the end (`libvirt-50` response incomplete here), so full validation needs adjacent chunks.

**Study notes**
- Cross-check adjacent chunks for command context before `libvirt-8` and completion after truncated `libvirt-50`.
- When updating fixtures, treat expected errors (`DeviceNotFound`, SEV/SGX failures) as first-class assertions, not incidental output.
- Pay special attention to migration-related flags (`migration-safe`, `migratable`, CPU feature filtering), since they directly affect libvirt compatibility logic.
