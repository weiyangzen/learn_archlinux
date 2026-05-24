### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies` (chunk 3/3)

**Purpose**
- QMP fixture data for libvirt capability probing tests on QEMU `10.1.0` / `s390x`.
- This chunk captures late-stage probe replies: device property inventories, machine/cpu enumerations, CPU model expansions, and CLI option schemas.

**Important symbols/configuration observed**
- Core probe commands: `device-list-properties`, `qom-list-properties`, `query-machines`, `query-cpu-definitions`, `query-cpu-model-expansion`, `query-command-line-options`, `qmp_capabilities`.
- Device families covered: `virtio-*` (`gpu`, `balloon`, `mem`, `iommu`, `blk`), both `-pci` and `-ccw`; USB (`usb-redir`, `usb-storage`, `usb-host`); `scsi-hd`; `vhost-user-fs-device`.
- S390x-specific fields are explicit on CCW devices: `devno`, `subch_id`, `dev_id`, `max_revision`, `loadparm`.
- Virtio feature toggles recur across devices: `event_idx`, `indirect_desc`, `queue_reset`, `packed`, `in_order`, `disable-legacy`, `disable-modern`, `iommu_platform`.
- Memory backends (`memory-backend-file`, `memory-backend-memfd`) expose `prealloc`, NUMA policy (`host-nodes`, `policy`), sharing/merge flags, and memfd-specific `hugetlb`, `seal`.
- Machine inventory centers on `s390-ccw-virtio-*`; default machine is `s390-ccw-virtio-10.1`, `cpu-max=248`, `acpi=false`, `numa-mem-supported=false`.

**Dependencies and integration role**
- Depends on QEMU’s QMP schema and device model availability for `qemu-system-s390x`.
- Consumed by libvirt test tooling that parses `.replies` into expected capability flags and compatibility behavior.
- `DeviceNotFound` replies for `ide-hd`, `PIIX4_PM`, `kvm-pit`, `ICH9-LPC` act as negative capability signals (arch/machine gating).
- `child<...>` and `link<...>` types (`virtio-backend`, `memory-backend`, `iothread`, `PCI`) indicate object-graph dependencies libvirt must model correctly.

**Risks / fragility**
- High churn risk: very large `query-cpu-definitions` unavailable-feature matrices and `query-cpu-model-expansion` props are version-sensitive.
- Probe-context drift risk: chunk shows two `query-machines` views with different `default-cpu-type` (`host-s390x-cpu` vs `qemu-s390x-cpu`), so parsers must keep accel/context separation.
- Synthetic/placeholder errors (`"The libvirt device dump was not collected for this version+device tuple"` for `scsi-block`/`scsi-generic`) can be misread as real QEMU behavior if not treated specially.
- Descriptions contain minor typos/inconsistencies (for example `Enale device migration`), so tests should key on structure/fields, not free-text.

**Study notes**
- Treat this as a partial tail view: it starts mid-reply (inside `libvirt-13`) and includes non-monotonic command IDs later (`libvirt-1..5`), so sequence interpretation should rely on command/reply pairing, not numeric ordering alone.
- For capability diffs across releases, prioritize stable axes in this chunk: machine list defaults, CPU `migration-safe`/`deprecated-props`, and recurring virtio property presence.
