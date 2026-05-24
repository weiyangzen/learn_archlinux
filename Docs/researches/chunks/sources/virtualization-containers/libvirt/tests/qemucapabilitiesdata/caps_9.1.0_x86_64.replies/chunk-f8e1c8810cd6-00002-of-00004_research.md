## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies` (chunk `00002/00004`)

**Purpose**
- Captured QMP reply fixture for libvirt capability probing against a QEMU 9.1.0 x86_64 environment.
- This chunk is the middle of a large `query-qmp-schema` response plus follow-up probe commands (`query-kvm`, `qom-list-types`, `device-list-properties`).

**Important symbols/configuration in this chunk**
- Large schema block (`meta-type`: `enum`/`object`/`array`/`alternate`) with numeric type IDs (`441`…`792`), including:
  - Memory backend/object models (`memory-backend-ram/file/memfd/shm`, NUMA/HMAT/CXL-related structs).
  - Block/image format schemas (qcow2/vmdk/luks/rbd/file, encryption variants, preallocation modes).
  - Chardev/network/TLS/audio/input/property schemas.
  - `features` markers: `deprecated`, `unstable`, and many `x-` prefixed experimental knobs.
- Probe outcomes:
  - `query-kvm` => `{ enabled: true, present: true }`.
  - `qom-list-types` => very large type inventory including machine types (`pc-q35-*`, `pc-i440fx-*`), CPU models, virtio, vfio, CXL, Xen, etc.
  - `device-list-properties` captured for `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `scsi-hd`, `ide-hd` (last one truncated in this chunk).
  - `virtio-net-ccw` and `virtio-scsi-ccw` return `DeviceNotFound` (expected on this x86_64 target).

**Dependencies**
- QEMU QMP interface and command set for version/profile represented here.
- Host/target profile reflected by results: x86_64 + KVM available; no s390 ccw virtio device models.
- Libvirt test harness that replays/parses these JSON replies.

**Integration role**
- Acts as golden capability data for libvirt tests validating QEMU feature detection and device/property mapping logic.
- Supports regression checks when monitor parsing, capability flags, or XML-to-QEMU translation behavior changes.

**Risks**
- High fixture brittleness: defaults, enum members, and `x-*`/deprecated fields can change across QEMU releases.
- Numeric schema IDs are opaque; accidental reordering or parser assumptions can cause subtle test breakage.
- Architecture-specific negatives (`DeviceNotFound` for ccw types) must remain scoped to x86_64 expectations.

**Study notes**
- Track evolution-sensitive areas first: virtio property defaults, vfio migration/dirty-tracking flags, and block encryption schema branches.
- When updating fixtures, compare both presence and semantic defaults (`OnOffAuto`, booleans, queue sizes), not just key existence.
- Because this is a partial chunk, final interpretation should be confirmed with chunks `00001/00004`, `00003/00004`, and `00004/00004`.
