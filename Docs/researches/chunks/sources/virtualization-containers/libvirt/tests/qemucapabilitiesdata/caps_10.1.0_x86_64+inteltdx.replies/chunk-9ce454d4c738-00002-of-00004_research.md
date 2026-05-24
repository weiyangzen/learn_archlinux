### CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies` (chunk 2/4)

- **Purpose**
  - Captured QMP reply fixture used by libvirt capability tests for a QEMU 10.1.0 `x86_64` environment with Intel TDX context.
  - This chunk is mainly the middle of a large `query-qmp-schema` result (`id: libvirt-4`), followed by targeted probes (`query-kvm`, `qom-list-types`, `device-list-properties`).

- **Important symbols/configuration observed**
  - **QAPI schema type catalog**: many numbered meta-types (`enum/object/array/alternate`) defining migration, block, memory-backend, TLS, crypto, audio, PCI, input, and char device interfaces.
  - **Confidential guest objects/types present**: `tdx-guest`, `sev-guest`, `sev-snp-guest`, plus related policy/config objects.
  - **Migration/dirty tracking features**: enums/objects for postcopy, multifd, dirty bitmaps/rate, switchover, compression, throttling.
  - **`query-kvm`**: `enabled: true`, `present: true`.
  - **`qom-list-types`**: very large x86-focused type universe; includes machine versions (`pc-q35-*`, `pc-i440fx-*`), virtio variants, vfio, vhost-user, CXL, iommufd, TDX-related objects.
  - **Device property probes**
    - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`: extensive PCI/virtio feature flags and defaults (legacy/modern toggles, queue sizing, iommu flags, in-order/packed/event_idx, iothread mapping).
    - `virtio-net-ccw` and `virtio-scsi-ccw`: `DeviceNotFound` (expected on x86; ccw is s390-centric).
    - `vfio-pci`: migration/debug and PCI override controls appear (including `enable-migration`, dirty page tracking toggles, display/vGPU knobs).

- **Dependencies**
  - Depends on QEMU QMP command surface and QAPI schema stability.
  - Consumed by libvirt `qemucapabilities` test logic that parses these replies into capability bits/feature gates.
  - Tied to architecture/machine-type availability in this specific emulator build.

- **Integration role in libvirt**
  - Acts as a golden snapshot to verify libvirt correctly detects capabilities from raw QMP data.
  - Validates per-device feature extraction and architecture-specific behavior (e.g., PCI virtio present, ccw missing on x86).

- **Risks / maintenance concerns**
  - **High churn fixture**: QAPI numeric IDs and long type/property lists can change frequently between QEMU releases.
  - **Unstable/deprecated fields**: many `x-*`, `unstable`, and `deprecated` markers can break strict expectations.
  - **Default-value drift**: property default changes may silently alter capability detection behavior.
  - **Arch coupling**: relying on this data for non-x86 assumptions would be incorrect.

- **Study notes**
  - Treat numbered QAPI entries as schema graph nodes; names and cross-references matter more than numeric IDs.
  - Capability inference here is driven by three signals: schema presence, QOM type presence, and per-device property availability/defaults.
  - The `DeviceNotFound` negatives are meaningful test signals, not errors to ignore.
