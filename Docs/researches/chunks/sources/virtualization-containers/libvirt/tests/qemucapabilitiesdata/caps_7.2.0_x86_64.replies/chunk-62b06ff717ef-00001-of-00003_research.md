### CHUNK Notes — [caps_7.2.0_x86_64.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.replies)

**Scope**
- Partial view (`bytes 0-262144`, chunk `1/3`) of a QMP transcript fixture.
- Contains handshake replies plus a very large `query-qmp-schema` response; ends mid-object, so schema is incomplete in this chunk.

**Purpose**
- Test data for libvirt QEMU capability probing on `x86_64` with QEMU `7.2.0` (`major=7, minor=2, micro=0`, package `v7.2.0`).
- Encodes what commands/events/types QMP reports, so libvirt can derive supported features without launching real probing in tests.

**Important symbols / configuration observed**
- Initial protocol sequence:
  - `qmp_capabilities` → `{}` success
  - `query-version` → version/package tuple
  - `query-target` → `arch: x86_64`
  - `query-qmp-schema` → full schema model
- Schema structure uses `meta-type` (`command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`) with numeric type IDs (`"arg-type": "141"`, `"ret-type": "144"`, etc.).
- Capability-signaling patterns:
  - `features: ["deprecated"]` and `features: ["unstable"]`
  - `allow-oob: true` on selected commands (e.g., migration/yank-related)
- Large coverage of domains in this chunk: block layer, jobs, NBD/block-export, chardev, dump, netdev, display (VNC/SPICE), migration, QOM/object model, CPU/machine/memory, SEV/SGX, stats, virtio debug queries.

**Dependencies**
- Depends on QMP schema format and naming conventions from QEMU 7.2.
- Consumed by libvirt test code that parses `.replies` fixtures and computes `qemucapabilities`.
- Implicit dependency on strict JSON transcript ordering and request IDs (`libvirt-1`, `libvirt-2`, ...).

**Integration role**
- Acts as a deterministic replay artifact for capability detection tests.
- Bridges QEMU-reported API surface to libvirt’s internal capability flags and feature gating logic for this exact QEMU/arch combo.

**Risks / maintenance concerns**
- High brittleness to QEMU schema churn (new/removed commands, enum values, feature tags).
- Numeric type indirection (`"175"`, `"291"`, etc.) hurts readability and can mask subtle semantic changes.
- Deprecated/unstable entries are present; tests must avoid treating them as stable guarantees.
- Chunk is incomplete; conclusions about full schema support must wait for chunks `2/3` and `3/3`.

**Study notes**
- For follow-up, map commands with `unstable`/`deprecated` features to libvirt capability flags and confirm expected filtering behavior.
- Track migration-related capabilities (`query-migrate-capabilities`, `migrate-set-parameters`, postcopy/multifd fields) since they are commonly version-sensitive.
- Compare with adjacent fixture versions (e.g., 7.1/7.3) to identify exact schema deltas that likely drove test updates.
