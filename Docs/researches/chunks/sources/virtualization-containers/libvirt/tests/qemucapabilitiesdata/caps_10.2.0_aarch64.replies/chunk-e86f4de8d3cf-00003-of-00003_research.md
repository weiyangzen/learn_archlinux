## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.replies` (chunk 3/3)

### Purpose
This chunk is a QMP reply fixture (golden data) for libvirt capability probing against **QEMU 10.2.0 on aarch64**. It captures what devices/properties exist, what are missing, and machine/CPU capability surfaces used by libvirt tests.

### Important symbols/configuration observed
- **Device class inventory tail** (`libvirt-6`): long `name`/`parent` QOM list (e.g., `virtio-*`, `vfio-pci`, `pcie-root-port`, `CXL`, many ARM SoC/machine classes).
- **Per-device property probes** via `device-list-properties`:
  - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`
  - storage/USB: `scsi-hd`, `scsi-block`, `scsi-generic`, `ide-hd`, `usb-storage`, `usb-host`, `usb-redir`
  - passthrough: `vfio-pci`
  - PCI topology: `pcie-root-port`
- **Expected not-found probes** (architecture gating):
  - `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw`
  - `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`
- **QOM property probes**:
  - `memory-backend-file`, `memory-backend-memfd`
  - `max-arm-cpu`, `virt-10.2-machine`, `none-machine`
- **Machine/CPU capability queries**:
  - `query-machines` includes many ARM boards plus versioned `virt-*`; `virt-10.2` has alias `virt`; many older `virt-*` marked deprecated.
  - `query-cpu-definitions` includes ARM cores + `host` + `max`.
  - `query-cpu-model-expansion`:
    - `host`: `aarch64=true`, `pmu=true`, many `sve*` false, `pauth=false`
    - `max`: broad `sve*` true, `pauth=true`
  - `query-gic-capabilities`: emulated GICv3 available; kernel GICv2 available.
- **Command-line surface**:
  - `query-command-line-options` returns large option schema (`machine`, `drive`, `chardev`, `spice`, etc.), including ARM-specific machine knobs (`gic-version`, `iommu`, `highmem-*`, `its`, `mte`, `secure`, `cxl`, `nvdimm`).

### Dependencies
- QEMU QMP/QOM schema and runtime device model for `aarch64`.
- libvirt qemu capabilities parser + regression tests that compare against this static replies file.
- Architecture-specific availability rules (ARM vs x86/ccw paths).

### Integration role in libvirt
This fixture drives tests that ensure libvirt correctly:
- detects feature availability by parsing QMP property sets,
- handles unsupported devices cleanly via `DeviceNotFound`,
- derives machine/cpu capabilities and deprecation handling for ARM guests,
- maps host CPU vs `max` CPU feature behavior.

### Risks / fragility
- **High churn risk**: property lists/defaults (`x-*`, virtio tuning flags, migration flags) can change between QEMU releases.
- **Ordering/duplication sensitivity**: repeated probe blocks (`libvirt-1..5` appear after later IDs) can confuse naive parsers.
- **Architecture assumptions**: missing x86/ccw devices are expected here; cross-arch reuse of this fixture would be invalid.
- **Deprecated machine coverage drift**: versioned `virt-*` entries can be added/removed or deprecation-flipped.

### Study notes
- Treat this as a **capability snapshot**, not normative API docs.
- Focus on patterns: common virtio transport flags, machine-level ARM knobs (`gic`, `iommu`, `highmem`, `acpi`), and error-path expectations.
- For future diffs, prioritize:
  1. `query-machines` changes (aliases/deprecations),
  2. `query-cpu-model-expansion` (`host` vs `max`),
  3. per-device property additions/removals that affect libvirt XML feature mapping.
