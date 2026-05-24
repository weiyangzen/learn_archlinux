## Chunk Notes: `chunk-257097caf84f-00002-of-00003`
Source file: [caps_10.0.0_s390x.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.replies)

- **Purpose**
  - This chunk captures QMP reply fixtures used by libvirt capability tests for QEMU `10.0.0` on `s390x`.
  - It includes a large `query-qmp-schema` type graph (numeric type IDs), plus runtime probing replies (`query-kvm`, `qom-list-types`, `device-list-properties`).

- **Important symbols/configuration**
  - QAPI schema entries define enums/objects/alternates for block jobs, memory backends, TLS/crypto, chardev backends, migration, input/audio, PCI topology, and image formats.
  - Feature annotations appear in schema members, including `deprecated` and `unstable` (notably many `x-*` and compatibility/debug fields).
  - `query-kvm` reports `{ enabled: true, present: true }`.
  - `qom-list-types` shows extensive `s390x` machine/CPU lineage and device classes, including `s390-pv-guest`, ccw virtio families, vfio/iommufd, and many virtio/vhost variants.
  - `device-list-properties` outputs detailed defaults/capabilities for:
    - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`
    - `virtio-blk-ccw`, `virtio-net-ccw`, `virtio-scsi-ccw`
    - `vfio-pci`, `scsi-hd`, `usb-redir`, `usb-storage`
  - Negative probes are present and likely intentional: `ide-hd`, `PIIX4_PM`, `kvm-pit` return `DeviceNotFound`.

- **Dependencies**
  - Depends on QEMU QMP command behavior and schema shape for version `10.0.0`.
  - Consumed by libvirt’s qemu capability parsing test pipeline (`qemucapabilitiesdata` fixtures).
  - Tied to `s390x`/ccw platform semantics and KVM availability.

- **Integration role**
  - Acts as a golden reply dataset for regression-testing libvirt’s capability detection logic.
  - Drives expected behavior for feature gating, device/property exposure, and architecture-specific enablement/absence handling.

- **Risks**
  - High brittleness to upstream QEMU changes in property defaults, ordering, or type catalog IDs.
  - `x-*` and `unstable` fields may churn and trigger fixture drift.
  - `DeviceNotFound` cases can flip across machine types/build configs; tests must treat them as context-sensitive expectations.
  - This chunk is partial (starts/ends mid-structures), so some type/command context lives in other chunks.

- **Study notes**
  - Cross-check adjacent chunks for the start of the enclosing `query-qmp-schema` response and continuation after `virtio-gpu-pci`.
  - When updating fixtures, validate both positive capability presence and expected negative probes to avoid false regressions.

