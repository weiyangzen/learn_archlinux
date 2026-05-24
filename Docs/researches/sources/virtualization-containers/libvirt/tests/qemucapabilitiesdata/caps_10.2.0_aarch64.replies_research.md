# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.replies/chunk-e86f4de8d3cf-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.replies/chunk-e86f4de8d3cf-00002-of-00003_research.md` |
| 3 | 524288-755251 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.replies/chunk-e86f4de8d3cf-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e86f4de8d3cf-00001-of-00003`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.replies` (chunk `00001/00003`)

### Purpose
- Captured QMP conversation fixture for QEMU `v10.2.0` on `aarch64`.
- Used as deterministic test input to validate libvirt capability/schema parsing against a real-ish QMP reply stream.

### Important symbols and configuration seen in this chunk
- Initial handshake and identity:
  - `qmp_capabilities` negotiation
  - `query-version` → `{ major: 10, minor: 2, micro: 0, package: "v10.2.0" }`
  - `query-target` → `{ arch: "aarch64" }`
- Main payload is `query-qmp-schema` with:
  - Command entries (`meta-type: "command"`)
  - Event entries (`meta-type: "event"`)
  - Type system entries (`meta-type`: `object`, `enum`, `array`, `alternate`, `builtin`)
- Extensive capability surface captured, including:
  - block layer operations (`blockdev-*`, `query-block*`, jobs, bitmaps, export)
  - migration (`migrate*`, capabilities/parameters, postcopy/dirty-rate)
  - device/QOM/object management (`device_add/del`, `qom-*`, `object-add/del`)
  - network/chardev/display/input subsystems
- Feature flags are explicitly embedded per symbol, notably:
  - `unstable`
  - `deprecated`
  - command-specific features (e.g., `json-cli`, `allow-oob`).

### Dependencies and integration role
- Depends on QMP schema format conventions and command/event/type naming from QEMU.
- Acts as a golden test artifact in libvirt’s `qemucapabilitiesdata` dataset; downstream tests likely derive supported features from this schema snapshot.
- Numeric type references (`"arg-type": "NNN"`, `"ret-type": "NNN"`) require parser resolution against later object/enum definitions in the same reply.

### Risks / caveats
- Snapshot brittleness: any QEMU schema drift can invalidate expectations.
- Heavy use of deprecated/unstable markers means parser logic must handle both legacy and experimental symbols carefully.
- Chunk is partial (ends mid-type definition near `429`), so conclusions about full schema coverage must wait for chunks `00002/00003` and `00003/00003`.

### Study notes
- Read this file as a schema graph, not just a command list: command/event signatures map to numbered type definitions.
- Track architecture/version tuple (`aarch64`, `10.2.0`) as the primary context key when comparing with other fixture files.
- For follow-up analysis, focus on:
  - which commands/events are marked unstable/deprecated,
  - migration and block-job related type definitions,
  - arch-sensitive areas (`query-gic-capabilities`, CPU/machine sections).

### Chunk 2: `chunk-e86f4de8d3cf-00002-of-00003`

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

### Chunk 3: `chunk-e86f4de8d3cf-00003-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_aarch64.replies` (chunk 3/3)

### Purpose
This chunk is a QMP reply fixture (golden data) for libvirt capability probing against **QEMU 10.2.0 on aarch64**. It captures what devices/properties exist, what are missing, and machine/CPU capability surfaces used by libvirt tests.

### Important symbols/configuration observed
- **Device class inventory tail** (`libvirt-6`): long `name`/`parent` QOM list (e.g., `virtio-*`, `vfio-pci`, `pcie-root-port`, `CXL`, many ARM SoC/machine classes).
- **Per-device property probes** via `device-list-properties`:
  - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`
  - storage/USB: `scsi-hd`, `scsi-block`, `scsi-generic`, `ide-hd`, `usb-storage`, `usb-host`, `usb-redir`
  - passthrough: `vfio-pci`
  - PCI topology: `pcie-root-port`
- **Expected not-found probes** (architecture gating):
  - `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw`
  - `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`
- **QOM property probes**:
  - `memory-backend-file`, `memory-backend-memfd`
  - `max-arm-cpu`, `virt-10.2-machine`, `none-machine`
- **Machine/CPU capability queries**:
  - `query-machines` includes many ARM boards plus versioned `virt-*`; `virt-10.2` has alias `virt`; many older `virt-*` marked deprecated.
  - `query-cpu-definitions` includes ARM cores + `host` + `max`.
  - `query-cpu-model-expansion`:
    - `host`: `aarch64=true`, `pmu=true`, many `sve*` false, `pauth=false`
    - `max`: broad `sve*` true, `pauth=true`
  - `query-gic-capabilities`: emulated GICv3 available; kernel GICv2 available.
- **Command-line surface**:
  - `query-command-line-options` returns large option schema (`machine`, `drive`, `chardev`, `spice`, etc.), including ARM-specific machine knobs (`gic-version`, `iommu`, `highmem-*`, `its`, `mte`, `secure`, `cxl`, `nvdimm`).

### Dependencies
- QEMU QMP/QOM schema and runtime device model for `aarch64`.
- libvirt qemu capabilities parser + regression tests that compare against this static replies file.
- Architecture-specific availability rules (ARM vs x86/ccw paths).

### Integration role in libvirt
This fixture drives tests that ensure libvirt correctly:
- detects feature availability by parsing QMP property sets,
- handles unsupported devices cleanly via `DeviceNotFound`,
- derives machine/cpu capabilities and deprecation handling for ARM guests,
- maps host CPU vs `max` CPU feature behavior.

### Risks / fragility
- **High churn risk**: property lists/defaults (`x-*`, virtio tuning flags, migration flags) can change between QEMU releases.
- **Ordering/duplication sensitivity**: repeated probe blocks (`libvirt-1..5` appear after later IDs) can confuse naive parsers.
- **Architecture assumptions**: missing x86/ccw devices are expected here; cross-arch reuse of this fixture would be invalid.
- **Deprecated machine coverage drift**: versioned `virt-*` entries can be added/removed or deprecation-flipped.

### Study notes
- Treat this as a **capability snapshot**, not normative API docs.
- Focus on patterns: common virtio transport flags, machine-level ARM knobs (`gic`, `iommu`, `highmem`, `acpi`), and error-path expectations.
- For future diffs, prioritize:
  1. `query-machines` changes (aliases/deprecations),
  2. `query-cpu-model-expansion` (`host` vs `max`),
  3. per-device property additions/removals that affect libvirt XML feature mapping.
