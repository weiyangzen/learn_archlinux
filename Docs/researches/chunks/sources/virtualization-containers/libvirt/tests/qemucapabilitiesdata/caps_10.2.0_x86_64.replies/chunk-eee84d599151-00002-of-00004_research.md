### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies` (chunk `eee84d599151-00002-of-00004`)

**Purpose**
- Snapshot of QMP reply data used by libvirt tests to emulate a QEMU 10.2.0 x86_64 monitor.
- This chunk is mainly capability surface definition data (schema/types) plus concrete probe outputs (`query-accelerators`, `qom-list-types`, `device-list-properties`).

**Important symbols / configuration in this chunk**
- Large QAPI schema block (`id: "libvirt-4"`) with many numbered type definitions (`"name": "425"`, `"446"`, etc.).
- Strong presence of:
  - Migration enums/stats (`442`, `443`, `446`, `447`, `580`).
  - Object/model enums (`472`) including confidential guest and TLS/auth objects.
  - Memory backend object shapes (`496`–`500`) and NUMA/HMAT-related types (`523`–`529`).
  - Block format/encryption/creation types (`598` onward, qcow2/vmdk/luks/rbd/file variants).
  - Chardev/audio/input/network transport type families (`636`+, `642`+, `712`+).
- Probe result `libvirt-5` (`query-accelerators`):
  - `enabled: "kvm"`, `present: ["kvm","mshv","qtest","tcg"]`.
- Probe result `libvirt-6` (`qom-list-types`):
  - Very large type inventory showing machine types, CPU models, device classes, buses, backends.
- Probe results `libvirt-7` / `libvirt-8` (`device-list-properties`):
  - Detailed property tables for `virtio-blk-pci` and `virtio-net-pci` including many `x-*` compatibility/experimental knobs and default values.
  - `virtio-net-pci` list is truncated at chunk end (partial).

**Dependencies**
- Depends on QEMU QMP command/reply schema conventions (`execute`/`return`/`id`).
- Consumed by libvirt test code that parses QMP capabilities and maps them into internal feature flags / domain capability decisions.
- Implicitly tied to exact QEMU version behavior (10.2.0 x86_64 snapshot).

**Integration role**
- Acts as a deterministic fixture for capability detection tests: avoids requiring a live QEMU process.
- Bridges raw QMP introspection output to libvirt’s higher-level capability matrix (accelerators, object support, device properties, migration/block features).

**Risks / fragility**
- High churn risk: numbered schema type IDs and exhaustive type/property lists are version-sensitive.
- `x-*`, `unstable`, and `deprecated` entries can break assumptions if parser logic treats them as stable.
- Very large `qom-list-types` output may cause brittle tests if expectations are exact rather than feature-based.
- Chunk boundary truncation means local analysis of `virtio-net-pci` properties is incomplete.

**Study notes**
- For understanding capability derivation, focus on command groups rather than raw volume:
  1. Schema (`libvirt-4`) for structural support.
  2. Runtime probes (`libvirt-5`/`6`) for available accelerators and object classes.
  3. Per-device properties (`libvirt-7`/`8`) for feature toggles/defaults.
- Track deprecated/unstable markers explicitly; they are likely central to compatibility logic in libvirt tests.
