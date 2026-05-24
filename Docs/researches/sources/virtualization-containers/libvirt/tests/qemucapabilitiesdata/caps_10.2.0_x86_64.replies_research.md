# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies/chunk-eee84d599151-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies/chunk-eee84d599151-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies/chunk-eee84d599151-00003-of-00004_research.md` |
| 4 | 786432-934966 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies/chunk-eee84d599151-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-eee84d599151-00001-of-00004`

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

### Chunk 2: `chunk-eee84d599151-00002-of-00004`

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

### Chunk 3: `chunk-eee84d599151-00003-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies` (chunk `00003/00004`)

### Purpose
This chunk is a recorded QMP conversation fixture used by libvirt tests to model QEMU 10.2.0 capability probing on x86_64.  
It captures request/response pairs (`"execute"` + `"return"`/`"error"`) that libvirt parses into internal capability flags.

### Important symbols and configuration surfaced
- ID-correlated probe stream: `libvirt-8` through `libvirt-51` (in this slice).
- Heavy use of:
  - `device-list-properties` for many device types (`virtio-scsi-pci`, `vfio-pci`, `virtio-gpu-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `usb-*`, `scsi-*`, etc.).
  - `qom-list-properties` for object/machine types (`memory-backend-file`, `memory-backend-memfd`, `generic-pc-machine`, `none-machine`, `max-x86_64-cpu`).
  - `query-machines`, `query-cpu-definitions`, `query-command-line-options`, `query-cpu-model-expansion`.
- Negative capability markers are explicit:
  - `DeviceNotFound` for `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw` (expected for x86_64 context).
  - `query-sev-capabilities` error: SEV unavailable.
  - `query-sgx-capabilities` error: missing `/dev/sgx_vepc`.
- Machine matrix shows both modern and deprecated pc/q35 variants; aliases include `pc` and `q35`.
- CPU data is extensive:
  - Large model catalog with versioned aliases and `unavailable-features`.
  - Host expansion shows AMD host fingerprinting (`model-id` includes Ryzen 9 9950X) and migratability-sensitive deltas (e.g., `invtsc` differs between expansions).

### Dependencies and integration role
- Depends on QMP schema behavior and exact emitted defaults/types from QEMU 10.2.0.
- Feeds libvirt `qemucapabilities` parser tests; test logic likely expects exact property presence/defaults/error classes by probe ID.
- Integrates with other chunks of the same file to form one full probe transcript.

### Risks
- High brittleness to QEMU drift: property names/defaults, option lists, and ordering can change between versions.
- Host-environment sensitivity: SEV/SGX and some CPU expansion fields depend on kernel/device availability.
- Alias/synonym-heavy CPU feature space increases parser/normalization risk.
- This chunk ends mid-object (`libvirt-51`), so interpretation must be completed with next chunk.

### Study notes
- Treat this as golden compatibility data, not normative docs.
- When debugging failures, compare by probe ID and command type first, then by field-level deltas.
- Pay special attention to:
  - expected `DeviceNotFound` entries,
  - machine alias/default flags,
  - `query-cpu-model-expansion` differences under `migratable` settings.

### Chunk 4: `chunk-eee84d599151-00004-of-00004`

## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies` (chunk 4/4)

### Purpose
This tail chunk is a QMP reply fixture used by libvirt tests to validate capability probing/parsing for QEMU 10.2 on x86_64. It captures command/response pairs for CPU model expansion and machine-type enumeration.

### Important symbols/configuration
- QMP flow markers: `execute` / `return` with stable IDs (`libvirt-1`, `libvirt-2`, …).
- CPU discovery commands:
  - `query-cpu-definitions` (large model catalog with `alias-of`, `migration-safe`, `deprecated`, `unavailable-features`).
  - `query-cpu-model-expansion` with:
    - `type: "full"` for `host` and `max`
    - `type: "static"` for `max`
    - property variants (`migratable`, `hv-passthrough`).
- Machine discovery command:
  - `query-machines` with per-machine flags like `hotpluggable-cpus`, `cpu-max`, `deprecated`, `alias`, `default-cpu-type`, `numa-mem-supported`.
- Notable feature-map patterns:
  - Many synonymous keys appear simultaneously (`sse4.1`, `sse4-1`, `sse4_1`; similar for others).
  - Host model shows AMD identity (`vendor: AuthenticAMD`, Ryzen model-id), while `max` static/full expansion shows generic TCG-style model-id.

### Dependencies
- Depends on QEMU QMP command semantics and field names.
- Consumed by libvirt test code that parses capability JSON and compares expected properties/model lists.
- Indirectly tied to KVM/Hyper-V feature exposure conventions (`hv-*`, `kvm-*`, migratability flags).

### Integration role
- Acts as golden data for regression tests around:
  - CPU model catalog completeness and aliases.
  - Feature toggling effects of `hv-passthrough` and `migratable`.
  - Machine-type inventory/default aliases (`pc`, `q35`) and versioned compatibility matrix.

### Risks
- Very brittle fixture: upstream QEMU changes in feature defaults, model list ordering, or machine metadata can cause broad test churn.
- Duplicate/synonym feature keys increase parser complexity and mismatch risk.
- `host` expansion includes environment-shaped data (host CPU traits), so fixture drift across QEMU/KVM behavior changes is likely.
- Large `unavailable-features` sets for many named models are high-maintenance and easy to desync.

### Study notes
- Compare `libvirt-51` vs `libvirt-52`: enabling `hv-passthrough=true` materially flips many `hv-*` capabilities and related limits (`x-hv-max-vps`, `hv-spinlocks`, etc.).
- `static max` (`libvirt-3/4`) appears intentionally stable/minimal versus `full max` (`libvirt-5`) which exposes a broader runtime-shaped property set.
- `query-machines` output encodes both lifecycle status (`deprecated`) and scale limits (`cpu-max`), useful for compatibility logic tests.
