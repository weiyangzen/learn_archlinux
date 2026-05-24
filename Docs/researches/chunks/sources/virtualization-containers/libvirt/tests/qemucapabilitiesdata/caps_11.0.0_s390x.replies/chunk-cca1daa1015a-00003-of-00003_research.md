## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies` (chunk `00003/00003`)

### Purpose
This chunk is a golden QMP/QOM transcript used by libvirt capability-detection tests for **s390x + QEMU 11.0**. It captures what device properties, machine types, CPU models/features, and CLI options QEMU reports, so libvirt can derive stable capability flags and architecture-specific behavior.

### Important symbols and configuration
- `device-list-properties` responses for many devices, notably:
  - s390x **CCW virtio** devices: `virtio-scsi-ccw`, `virtio-balloon-ccw`, `virtio-gpu-ccw`, `virtio-mem-ccw`, `virtio-blk-ccw`.
  - PCI variants: `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `vfio-pci`.
  - Storage/USB: `scsi-hd`, `scsi-block`, `scsi-generic`, `usb-storage`, `usb-host`, `usb-redir`.
- Architecture-negative probes are explicit:
  - `DeviceNotFound` for `ide-hd`, `PIIX4_PM`, `kvm-pit`, `ICH9-LPC` (expected on s390x).
- High-impact property families:
  - Virtio queue/memory features (`packed`, `event_idx`, `indirect_desc`, `iommu_platform`, `queue_reset`, `use-started`).
  - VFIO migration/debug knobs (`enable-migration`, `migration-events`, many `x-*` debug/override properties).
  - Balloon controls (`free-page-reporting`, `free-page-hint`, `deflate-on-oom`, guest stats polling).
  - Virtio-mem controls (`memdev`, `requested-size`, `dynamic-memslots`, `x-early-migration`).
- QOM backend capabilities:
  - `memory-backend-file` and `memory-backend-memfd` properties (NUMA policy, prealloc, share/reserve, hugeTLB/memfd-specific fields).
- Machine inventory (`query-machines`):
  - Default machine: `s390-ccw-virtio-11.0` (`alias: s390-ccw-virtio`), `cpu-max: 248`, `acpi: false`, `numa-mem-supported: false`.
- CPU model inventory/expansion:
  - Large `query-cpu-definitions` + `query-cpu-model-expansion` (`host`, `max`, static/full), including deprecated props (`bpb`, `te`, `cte`, sometimes `csske`) and long unavailable-feature sets.
- `query-command-line-options` snapshot includes option schemas for `machine`, `drive`, `chardev`, `fsdev`, `virtfs`, etc.

### Dependencies and integration role
- Depends on QEMU QMP/QOM schema output format and exact property names/defaults.
- Consumed by libvirt test code that parses these replies to compute:
  - supported devices/buses on s390x,
  - migration-safe CPU/machine compatibility,
  - feature gating for XML->QEMU translation.
- Cross-links device capabilities with machine/cpu model data, which is critical for policy decisions in libvirt’s qemu driver tests.

### Risks
- **Version drift fragility**: defaults and `x-*` debug properties can change frequently between QEMU releases.
- **Architecture assumptions**: missing devices are expected here; reusing this data on non-s390x would mislead tests.
- **Transcript complexity**: repeated command blocks and large CPU feature lists increase parser brittleness and maintenance cost.
- **Host-sensitive fields**: CPU expansion and unavailable-feature lists can vary with host/kernel/QEMU build config.

### Study notes
- Treat this as a **reference fixture**, not normative API docs.
- For parser debugging, focus first on:
  - `DeviceNotFound` handling,
  - virtio common property normalization across `-pci` vs `-ccw`,
  - machine default/alias resolution,
  - CPU expansion path differences (`static` vs `full`, `host` vs `max`).
- Since this is chunk 3/3 and starts mid-object, confirm conclusions against earlier chunks before changing tests.
