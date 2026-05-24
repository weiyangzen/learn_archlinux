## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies` (chunk `00002/00003`)

**Purpose**
- Captures serialized QMP probe replies for an `armv7l` QEMU 8.2.0 test fixture used by libvirt capability parsing.
- This chunk is mainly the mid-section of schema/type metadata plus runtime capability queries (`query-kvm`, `qom-list-types`, `device-list-properties`).

**Important symbols/configuration in this chunk**
- Large `query-qmp-schema` type table with numeric type IDs (`443`..`774`), `meta-type` categories (`object`, `enum`, `array`, `alternate`, `builtin`).
- Feature flags on members, especially `deprecated` and `unstable` markers, which libvirt must tolerate.
- Core capability enums and objects shown here include:
  - Object classes: `memory-backend-*`, `tls-creds-*`, `secret*`, `rng-*`, `cryptodev-*`, `throttle-group`, `input-linux`, `qtest`.
  - Block/image schema: `qcow2`, `vmdk`, `luks`, `rbd`, encryption/layout/preallocation enums.
  - Topology/NUMA/cache structures and CPU/state enums.
- `query-kvm` reply: `"enabled": false, "present": false` (important accelerator state for this fixture).
- `qom-list-types` reply: very large type inventory with parent relationships (machine types, buses, devices, object backends).
- `device-list-properties` shown for `virtio-blk-pci`, `virtio-net-pci`, and start of `virtio-scsi-pci`, including many defaults and transport/feature toggles.

**Dependencies**
- Depends on QEMU QMP command semantics and naming stability (`query-qmp-schema`, `query-kvm`, `qom-list-types`, `device-list-properties`).
- Consumed by libvirt test logic that parses these replies into internal capability models for device support and XML/QEMU translation decisions.

**Integration role**
- Serves as a golden-input snapshot for regression testing libvirt’s QEMU capability detection on ARMv7 userspace.
- Bridges raw QMP introspection to higher-level libvirt feature gates (virtio options, object support, accel assumptions, backend/property availability).

**Risks / fragility**
- Numeric schema IDs are opaque and version-coupled; parser assumptions tied to IDs are brittle.
- `deprecated`/`unstable` fields can change or disappear across QEMU releases.
- Extremely long `qom-list-types` / property dumps increase fixture churn and review noise.
- This chunk is partial (middle of file + truncated tail), so full command coverage must be confirmed against other chunks.

**Study notes**
- Cross-check with chunk `00001`/`00003` to reconstruct full QMP exchange order and final `virtio-scsi-pci` property set.
- Focus analysis on semantic anchors (command names, member names, defaults, enums) rather than numeric type IDs.
- For future diffs, prioritize changes in:
  - accelerator state (`query-kvm`),
  - device property defaults for virtio classes,
  - presence/removal of object classes in `qom-list-types`,
  - enum/value changes tied to encryption, networking, and memory backends.
