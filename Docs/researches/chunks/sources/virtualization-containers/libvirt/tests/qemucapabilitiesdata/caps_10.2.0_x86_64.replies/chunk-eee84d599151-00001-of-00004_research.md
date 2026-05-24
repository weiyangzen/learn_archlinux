### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies` (chunk 1/4)

**Purpose**
- Test fixture capturing a QMP conversation used by libvirt capability probing for QEMU `10.2.0` on `x86_64`.
- Starts with protocol bring-up (`qmp_capabilities`) and identity probes (`query-version`, `query-target`), then dumps a large `query-qmp-schema` response.

**Important symbols / configuration in this chunk**
- Handshake/identity:
  - `query-version` => `major:10`, `minor:2`, `micro:0`, `package:"v10.2.0"`.
  - `query-target` => `arch:"x86_64"`.
- Schema entries are represented as:
  - QMP commands/events with `meta-type`, `arg-type`, `ret-type`.
  - Type definitions keyed by numeric names (`"0"`, `"1"`, ...), plus builtins (`str`, `int`, `bool`, `any`), arrays (`"[17]"`), enums, alternates, objects.
- Capability/compat markers visible in schema:
  - `features: ["deprecated"]`, `["unstable"]`, command flags like `allow-oob: true`.
- Major command families present in this chunk:
  - Block layer (`blockdev-*`, `query-block*`, bitmap ops, export/NBD).
  - Migration (`migrate*`, migrate caps/params, postcopy, dirty-rate).
  - Device/QOM (`device_add/del`, `object-add`, `qom-*`).
  - Net/chardev/display/input (`netdev_*`, `chardev-*`, VNC/SPICE, input).
  - Security/attestation (`query-sev*`, `query-sgx*`), CXL injections, stats, virtio debug queries.

**Dependencies**
- Consumed by libvirt test logic that parses QMP replies and infers capability flags.
- Semantically depends on QEMU QMP schema format (command/event/type descriptors and feature annotations).

**Integration role**
- Acts as a frozen compatibility snapshot for one QEMU/arch pair.
- Lets libvirt verify its capability detection remains stable when parsing a real-world, dense schema.

**Risks / fragility**
- Highly version-sensitive: even small QEMU schema shifts can break fixture-based assertions.
- Numeric type IDs are positional/opaque; parser bugs may hide if tests overfit exact IDs/order.
- Deprecated/unstable tags require careful handling to avoid enabling unsupported features.
- This is a partial chunk; schema tail is truncated here, so full-file conclusions on complete type coverage are not possible.

**Study notes**
- Treat this file as protocol data, not source logic.
- For analysis, group by subsystem (block/migration/network/security) rather than scanning numerically.
- Track replacement paths (e.g., deprecated block-job commands vs newer job APIs) when mapping libvirt capability gates.
