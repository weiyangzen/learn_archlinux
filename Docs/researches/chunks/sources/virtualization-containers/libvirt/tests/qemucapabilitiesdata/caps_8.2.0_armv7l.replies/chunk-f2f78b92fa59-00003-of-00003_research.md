## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies` (CHUNK `f2f78b92fa59-00003-of-00003`)

- **Purpose**: Snapshot of QMP reply fixtures used by libvirt capability tests for QEMU `8.2.0` on `armv7l`, focused on late-stage capability probing (`libvirt-9` through `libvirt-44` in this chunk).
- **What this chunk contains**: `device-list-properties`, `qom-list-properties`, `query-machines`, `query-cpu-definitions`, `query-command-line-options`, `query-gic-capabilities`, and `query-cpu-model-expansion` responses.

- **Important symbols/configuration**:
  - **Device availability and absences**:
    - Present: `vfio-pci`, `virtio-gpu-pci`/`virtio-gpu-device`, `virtio-balloon-pci`/`virtio-balloon-device`, `virtio-mem-pci`, `virtio-iommu-pci`, `pcie-root-port`, `nvdimm`, `usb-host`, `usb-storage`, `usb-redir`, `vhost-user-fs-device`, `VGA`.
    - Not found: `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit` (consistent with non-s390/non-x86 ARM context).
    - Special error for `scsi-block`/`scsi-generic`: “device dump was not collected” (fixture collection gap, not necessarily true runtime absence).
  - **Virtio feature surface**: Repeated properties like `disable-legacy`, `disable-modern`, `event_idx`, `packed`, `queue_reset`, `any_layout`, `indirect_desc`, `iommu_platform`, `x-disable-legacy-check`, showing what libvirt can gate for XML/QEMU arg generation.
  - **Machine model landscape**:
    - Large ARM board list plus `virt-*` versions through `virt-8.2` (`alias: virt`).
    - `virt-8.2-machine` exposes knobs for `acpi`, `gic-version`, `iommu` (`none|smmuv3`), `secure` (TrustZone), `virtualization`, `highmem*`, `nvdimm`, `mte`, flash backends.
  - **CPU capability surface**:
    - CPU definitions include many ARM cores and `max`.
    - `host` CPU model expansion fails with `The CPU type 'host' requires KVM` (for both plain and passthrough props).
  - **Interrupt controller capabilities**:
    - `query-gic-capabilities`: emulated GICv2/v3 available, `kernel: false` for both.

- **Dependencies**:
  - Tied to QEMU QMP schema/command outputs and property naming.
  - Consumed by libvirt test logic that parses capability fixtures (`qemucapabilitiesdata`) and maps them into capability bits/behavior.

- **Integration role in libvirt tests**:
  - Acts as a deterministic golden input for ARM capability detection paths: machine selection, device feature toggles, CPU model handling, IOMMU/GIC support, and command-line option support introspection.
  - Validates architecture-specific branching (ARM vs x86/s390) via expected `DeviceNotFound` responses.

- **Risks / fragility**:
  - Fixture drift risk when QEMU changes property defaults/order/names.
  - Misinterpreting “not collected” as “unsupported” can bias capability logic/tests.
  - Sentinel defaults (`4294967295`, `18446744073709551615`) require careful treatment as “unset/max”, not literal operational settings.
  - `host` CPU expansion error path is environment-sensitive (depends on KVM availability assumptions in tests).

- **Study notes**:
  - Track capability inference by command ID groups (`libvirt-12..31` devices, `37` machines, `38/39` machine QOM props, `40` CPU defs, `41` CLI options, `42` GIC, `43/44` host CPU failure).
  - For ARM virt machines, focus on interplay of `acpi`, `gic-version`, `iommu=smmuv3`, `highmem*`, and virtio `iommu_platform` flags.
  - Distinguish transport-specific devices (`*-pci`, `*-device`, missing `*-ccw`) when mapping libvirt XML models to backend support.
