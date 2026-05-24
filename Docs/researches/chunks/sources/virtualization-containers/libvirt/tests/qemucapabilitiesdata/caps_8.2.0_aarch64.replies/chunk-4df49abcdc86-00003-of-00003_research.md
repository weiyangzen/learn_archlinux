## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies` (chunk `00003/00003`)

### Purpose
This tail chunk is a captured QMP reply fixture for libvirt capability detection tests on QEMU `8.2.0` for `aarch64`. It encodes what features/devices/properties libvirt should “see” during probing.

### Important symbols/configuration in this chunk
- Heavy use of `device-list-properties` for ARM-relevant devices:
  - Storage/USB/graphics/virtio: `scsi-hd`, `ide-hd`, `usb-redir`, `usb-storage`, `usb-host`, `VGA`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `vhost-user-fs-device`, `pcie-root-port`, `nvdimm`.
- Expected missing-device errors (`DeviceNotFound`) for unsupported tuples:
  - e.g. `PIIX4_PM`, `kvm-pit`, `ICH9-LPC`, `virtio-balloon-ccw`, and explicitly uncollected tuples (`scsi-block`, `scsi-generic`).
- QOM property discovery for:
  - `memory-backend-file`, `memory-backend-memfd`, `max-arm-cpu`, `virt-8.2-machine`, `none-machine`.
- Platform-level capability queries:
  - `query-machines` (large ARM board list; `virt-8.2` has alias `virt`).
  - `query-cpu-definitions` and `query-cpu-model-expansion` (`host`, `max`).
  - `query-gic-capabilities` (GICv3 kernel-backed + emulated, GICv2 emulated only).
  - `query-command-line-options` with broad option surfaces (`machine`, `drive`, `chardev`, etc.).
- Notable compatibility signal:
  - `query-cpu-model-expansion` with `hv-passthrough` fails as unexpected parameter (important negative capability).

### Dependencies and integration role
- Depends on QEMU QMP schema/behavior for 8.2 ARM.
- Consumed by libvirt test code under `qemucapabilitiesdata` to verify:
  - Feature gating,
  - Device/property parsing,
  - Handling of absent devices and unsupported params.
- Acts as a regression lockfile: libvirt parser changes are validated against this snapshot.

### Risks / fragility
- Very sensitive to QEMU minor changes (property defaults, added/removed fields, option help text).
- Large number of `x-` internal/experimental properties (`x-*`) can churn and cause fixture drift.
- Negative-path expectations (`DeviceNotFound`, unexpected parameter) are essential; accidental normalization could hide real regressions.
- Chunk shows repeated early-sequence probes near end (`libvirt-1..4`), which may indicate multi-pass capture; parsers/tests must tolerate ordering/repetition as captured.

### Study notes
- Treat this as architecture-specific (`aarch64`) behavior, not generic across x86/s390x.
- Cross-check earlier chunks for full probe order and any setup context for repeated IDs.
- Pay attention to machine-type evolution (`virt-2.x` … `virt-8.2`) and defaults (`acpi`, `numa-mem-supported`, `cpu-max`) when reasoning about libvirt capability decisions.
