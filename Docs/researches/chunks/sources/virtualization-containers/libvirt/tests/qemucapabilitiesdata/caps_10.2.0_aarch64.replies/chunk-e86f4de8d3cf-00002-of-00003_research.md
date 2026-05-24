## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.replies` (chunk 2/3)

### Purpose
This chunk is a mid-file segment of a captured QMP reply fixture used by libvirt tests. It primarily records:
- A large `query-qmp-schema` type table (numeric type IDs mapped to enums/objects/alternates).
- Follow-up monitor probes: `query-accelerators` and `qom-list-types`.

### Important symbols/configuration
- **Schema type graph**: IDs like `430..816` define QMP types (`meta-type`: `enum`, `object`, `array`, `alternate`), including tagged unions (`tag` + `variants`).
- **Capability-heavy enums/objects** include:
  - Migration state/features (`442`, `446`, `580`).
  - Block/image/crypto formats (`598`, `611`, `614`, `622`, `626`, `757`, `760`).
  - Memory backends/NUMA/topology (`496..500`, `523..529`, `706..710`).
  - Chardev/network transports (`636`, `642`, `660..662`, `767..781`).
  - Input/audio backends (`668..673`, `712..719`, `808..810`).
- **Accelerators probe result**:
  - `enabled: "kvm"`
  - `present: ["kvm", "qtest", "tcg"]`
- **QOM inventory** (`qom-list-types`): very large list of object/class names and parent classes (devices, machines, buses, backends, etc.), including many ARM/aarch64 machine types (`virt-*`, raspi/aspeed/npcm families).

### Dependencies
- Depends on QEMU QMP monitor command outputs and schema semantics.
- Consumed by libvirt qemu capabilities parsing tests (`qemucapabilitiesdata` fixtures).
- Implicitly tied to QEMU version/build config for aarch64 (`10.2.0` fixture naming).

### Integration role
- Serves as a golden snapshot for regression testing libvirt’s capability detection/parsing logic.
- Validates libvirt handling of:
  - QMP schema evolution (new/removed fields, enums, variants).
  - Runtime-available accelerators.
  - Exposed QOM type universe for feature inference.

### Risks
- **High churn surface**: `qom-list-types` is very sensitive to QEMU build options and upstream changes; fixture diffs can be noisy.
- **Deprecated/unstable markers** exist in schema (`features: ["deprecated"]`, `["unstable"]`), requiring careful parser behavior.
- **Numeric type IDs** are not self-describing; cross-referencing is error-prone without full schema context.
- Chunk is partial (2/3), so command boundaries and complete type relationships may be elsewhere.

### Study notes
- Treat this as three layers:
  1. **Schema definitions** (type system),
  2. **Runtime accelerator status**,
  3. **Runtime QOM class catalog**.
- For future analysis, focus on stable semantic anchors (enum names, field names, tagged variant cases) rather than numeric IDs.
- Compare with adjacent chunks to reconstruct full `libvirt-4/5/6` request-response flow and confirm parser expectations end-to-end.
