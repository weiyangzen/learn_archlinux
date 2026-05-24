# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies/chunk-f8e1c8810cd6-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies/chunk-f8e1c8810cd6-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies/chunk-f8e1c8810cd6-00003-of-00004_research.md` |
| 4 | 786432-860043 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies/chunk-f8e1c8810cd6-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f8e1c8810cd6-00001-of-00004`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies` (bytes `0-262144`)

### Purpose
This chunk is a recorded QMP session fixture used by libvirt tests to model QEMU capability probing for `qemu 9.1.0` on `x86_64`.  
It captures:
1. QMP handshake (`qmp_capabilities`)
2. Version/target detection (`query-version`, `query-target`)
3. Large `query-qmp-schema` response describing commands/events/types.

### Important Symbols and Configuration
- Session IDs follow libvirt-style request tagging (`libvirt-1`, `libvirt-2`, ...).
- Version identity is explicit:
  - `major=9`, `minor=1`, `micro=0`
  - `package="v9.1.0"`
- Architecture is explicit: `arch="x86_64"`.
- Core schema model is type-indexed (`"arg-type": "58"`, `"ret-type": "[179]"`, etc.) with meta-types:
  - `command`, `event`, `object`, `enum`, `array`, `builtin`, `alternate`.
- Many entries carry `features` markers like `deprecated` and `unstable` (important for filtering in capability logic).

### Dependency Surface
- Depends on QEMU QMP schema format and naming conventions.
- Consumed by libvirt test code that parses `.replies` fixtures to infer supported features/capabilities.
- Indirectly tied to libvirt capability-mapping logic across subsystems (block, migration, device hotplug, memory, display, security/TEE, etc.).

### Integration Role
- Acts as a golden snapshot for regression testing capability detection behavior.
- Encodes both command availability and argument/return structure, enabling tests to validate more than simple command presence.
- Architecture- and version-specific fixture likely compared against other fixtures for matrix coverage.

### Risks and Limitations
- This is chunk `1/4`; schema is incomplete here (ends mid-definition at enum `440`), so conclusions must be partial.
- Numeric type indirection is brittle for manual review; errors can hide in cross-references.
- `unstable`/`deprecated` entries can change between QEMU releases and cause fixture drift.
- Overfitting tests to exact schema details may make upgrades noisy if semantically compatible changes occur.

### Study Notes
- For full understanding, continue with remaining chunks and reconstruct full type graph.
- Pay special attention to:
  - block layer commands/types (`blockdev-*`, jobs, bitmaps),
  - migration capabilities/parameters,
  - object model/QOM commands,
  - security features (`SEV`, `SGX`) and newer CXL commands.
- Useful follow-up: diff this fixture against adjacent versions (e.g., 9.0.x/9.2.x) to isolate capability deltas that may require libvirt logic updates.

### Chunk 2: `chunk-f8e1c8810cd6-00002-of-00004`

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

### Chunk 3: `chunk-f8e1c8810cd6-00003-of-00004`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies` (chunk `f8e1c8810cd6` 3/4)

- **Purpose:** Captured QMP/QOM replies used as a libvirt test fixture for QEMU 9.1.0 x86_64 capability probing. This chunk is the dense “capability surface” portion (device properties, machine types, CPU models, CLI options, host expansion).
- **Key symbols/structures:** Repeated `{"execute": ... "id": "libvirt-N"}` / `{"return": ...}` pairs, mainly:
  - `device-list-properties` for chipset, storage, USB, GPU, virtio, IOMMU, memory hotplug devices.
  - `qom-list-properties` for machine classes and memory backends.
  - `query-machines`, `query-cpu-definitions`, `query-command-line-options`.
  - `query-cpu-model-expansion` with `host`, `migratable=false`, and `hv-passthrough=true`.
- **Important configuration signals in this chunk:**
  - PCI/PCIe hotplug and ACPI plumbing appears broadly (`pcie-root-port`, `ICH9-LPC`, `PIIX4_PM`, `acpi-index`, `hotplug`, `smm-*`).
  - Virtio feature toggles are explicit and repeated across devices (`disable-legacy`, `disable-modern`, `packed`, `event_idx`, `indirect_desc`, `iommu_platform`, `queue_reset`, `notify_on_empty`).
  - Machine inventory includes both legacy and modern pc/q35 variants; defaults/aliases shown (`pc-i440fx-9.1` default alias `pc`, `pc-q35-9.1` alias `q35`).
  - Confidential compute probes fail here (`query-sev-capabilities`, `query-sgx-capabilities` errors due to missing `/dev/sev` and `/dev/sgx_vepc`).
  - CPU model expansion exposes massive host feature map plus Hyper-V/KVM fields when `hv-passthrough=true`.
- **Dependencies implied:**
  - QEMU QMP schema and device/QOM type names.
  - Host kernel/device-node availability for SEV/SGX.
  - KVM/CPU feature exposure behavior (host-dependent).
  - Libvirt capability parsing logic that consumes these exact replies.
- **Integration role in repo/tests:**
  - Serves as golden input for libvirt’s qemu capability detection code paths.
  - Validates how libvirt interprets machine deprecation/defaults, virtio feature flags, CPU model sets, and host expansion behavior.
  - Anchors regression tests around “what QEMU 9.1.0 reported” rather than live probing.
- **Risks / fragility:**
  - Host-coupled data in CPU expansion may become misleading across environments.
  - Large duplicated/alias CPU entries and repeated feature names increase parser edge-case risk.
  - Error-path fixtures (missing SEV/SGX, missing device dumps) are environment-specific and can mask real regressions if over-relied on.
  - Any QEMU schema drift (renamed properties/types) can stale this fixture quickly.
- **Study notes:**
  - Track `libvirt-*` IDs as phases: device props -> machine/QOM -> CPU definitions -> option schema -> host expansion.
  - Focus review on common virtio knobs and migration-related flags (`migratable`, `disable-legacy`, `packed`, Hyper-V toggles), since they are high impact for compatibility.
  - Compare with adjacent chunks to confirm full probe lifecycle and whether duplicate `query-cpu-definitions` blocks correspond to different accel/context states.

### Chunk 4: `chunk-f8e1c8810cd6-00004-of-00004`

## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies` (bytes 786432-860043)

### Purpose
This chunk is test fixture data capturing QMP capability replies for x86_64 in libvirt’s `qemucapabilities` tests.  
It records CPU model catalogs, CPU model expansion output, and machine-type inventory for a QEMU 9.1 environment.

### Important symbols / configuration in this chunk
- CPU model entries (array objects) use:
  - `name`, `typename`
  - `unavailable-features` (feature gating)
  - `alias-of` (compatibility aliases like `Haswell -> Haswell-v1`)
  - `static`, `migration-safe`, `deprecated`
- Visible model families include Intel (`SandyBridge`, `Icelake-Server`, `GraniteRapids`, etc.), AMD (`EPYC-*`, `Dhyana`, `Opteron_*`), and legacy (`486`, `Conroe`).
- `query-cpu-model-expansion` for `model: max` (`type: static`) returns `model.name: base` with a very large `props` map.
  - Notable observed state: many advanced/security/virtualization bits are `false`.
  - `vendor: "AuthenticAMD"`, `model-id: "QEMU TCG CPU version 2.5+"`.
- Second expansion call adds `props: { "migratable": false }`; returned `props` appear effectively the same in this chunk.
- `query-machines` return includes many `pc-i440fx-*` and `pc-q35-*` versions plus `microvm`, `none`, `isapc`, `x-remote`.
  - Keys: `hotpluggable-cpus`, `numa-mem-supported`, `default-cpu-type`, `acpi`, `cpu-max`, `deprecated`, `default-ram-id`, optional `alias`, `is-default`.
  - Visible defaults/aliases: `pc-i440fx-9.1` has `is-default: true`, alias `pc`; `pc-q35-9.1` alias `q35`.

### Dependencies
- Depends on QEMU QMP command schema and response semantics (`query-cpu-model-expansion`, `query-machines`, and prior CPU-definition query content visible as returned objects).
- Consumed by libvirt test code that parses these JSON replies to validate capability detection behavior.

### Integration role
- Acts as a golden snapshot for regression tests of:
  - CPU model alias/version handling.
  - Feature availability masking (`unavailable-features`).
  - Migration-safety/deprecation metadata interpretation.
  - Machine-type selection logic (default machine, deprecated versions, CPU limits).

### Risks
- Fixture staleness: QEMU capability output changes frequently; outdated snapshots can produce brittle failures.
- Large sparse `props` maps are hard to review manually; subtle key changes can be missed.
- Potential confusion between host-independent TCG-like CPU expansion (`model-id` shown) and real KVM host capabilities.
- Duplicate/near-duplicate blocks (`migratable: false` expansion) increase maintenance overhead and diff noise.

### Study notes
- Track naming patterns: `-vN`, `-IBRS`, `-noTSX`, `alias-of` are central to compatibility policy.
- When debugging failures, compare:
  - `unavailable-features` deltas across versions of the same family.
  - machine `deprecated` flips and `is-default` changes.
  - expansion output consistency between `max` and `max + migratable=false`.
