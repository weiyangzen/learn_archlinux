# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.replies/chunk-40b87dea8c11-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.replies/chunk-40b87dea8c11-00002-of-00003_research.md` |
| 3 | 524288-588939 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.replies/chunk-40b87dea8c11-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-40b87dea8c11-00001-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.replies` (chunk `00001/00003`)

- **Purpose**
  - Test fixture capturing a real QMP session for `qemu-system-riscv64` version `9.1.0` (`query-version`, `query-target`, then a large `query-qmp-schema` dump).
  - Used as deterministic input for libvirt capability parsing tests.

- **Important symbols / configuration in this chunk**
  - Handshake sequence: `qmp_capabilities` -> `{}` success.
  - Version pin: `major=9`, `minor=1`, `micro=0`, `package="v9.1.0"`.
  - Target arch pin: `arch="riscv64"`.
  - Schema model: commands/events/objects/enums/arrays/alternates with cross-references (`arg-type`, `ret-type`) via numeric type IDs (`"58"`, `"[196]"`, etc.).
  - Capability qualifiers present in schema entries:
    - `features: ["deprecated"]`
    - `features: ["unstable"]`
    - `allow-oob: true` on selected commands.

- **Dependencies**
  - QEMU QMP schema shape for 9.1.0 on riscv64.
  - Libvirt test code that replays/parses `.replies` fixtures under `qemucapabilitiesdata`.
  - Implicit dependency on stable fixture formatting (JSON objects in transcript order).

- **Integration role**
  - Provides the raw source-of-truth surface for what libvirt should consider available on this QEMU+arch combo.
  - Helps guard regressions in feature detection across QEMU releases and architectures.

- **Risks / fragility**
  - Numeric type IDs are positional and opaque; any QEMU schema reorder can cause large diffs without semantic change.
  - `unstable`/`deprecated` entries can be misinterpreted if test logic does not filter correctly.
  - This is only chunk 1/3; schema is incomplete here (ends mid-definition), so full capability coverage cannot be concluded from this chunk alone.

- **Study notes**
  - Trace command capability by following: command -> `arg-type`/`ret-type` -> object/enum definitions.
  - Pay special attention to domains libvirt commonly gates on: block jobs, migration, CPU/machine queries, device hotplug, and OOB commands.
  - When reviewing changes, diff semantically (names/features) rather than by numeric type IDs alone.

### Chunk 2: `chunk-40b87dea8c11-00002-of-00003`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.replies` (chunk `40b87dea8c11-00002-of-00003`)

**Purpose**
- This chunk is a captured QMP reply fixture used by libvirt capability tests for QEMU 9.1.0 on `riscv64`.
- It records runtime-discovered capabilities, not hand-authored config: schema/types, object model (`qom-list-types`), and per-device property surfaces (`device-list-properties`).

**Important symbols / configuration surfaced here**
- Large `query-qmp-schema` type graph (numeric type IDs like `457`, `505`, `677`, etc.) including:
  - object enums (`memory-backend-*`, `tls-creds-*`, `rng-*`, `authz-*`, migration/block/audio/input enums),
  - unstable/deprecated flags (`features: ["unstable"]`, `["deprecated"]`),
  - union/tagged-object structures used by QMP command validation.
- `query-kvm` result: `enabled=false`, `present=false` (no KVM path in this fixture environment).
- `qom-list-types`: extensive RISC-V-oriented and generic device inventory (virtio/vhost/vfio/tls/authz/filter/memory-backend classes).
- `device-list-properties` highlights for key devices:
  - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `virtio-gpu-*`, `virtio-balloon-pci`, `vfio-pci`, `scsi-hd`, `ide-hd`, `usb-redir`, `usb-storage`.
  - Common modern virtio toggles appear (`disable-legacy`, `disable-modern`, `packed`, `event_idx`, `indirect_desc`, `iommu_platform`, queue sizing, iothread links/mapping).
- Expected `DeviceNotFound` probes for non-RISC-V/other-bus devices (`virtio-net-ccw`, `virtio-scsi-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`).

**Dependencies**
- Depends on QEMU’s live QMP introspection output and exact device model set compiled into the tested binary.
- Consumed by libvirt test parsers in `qemucapabilitiesdata` to assert capability detection behavior.

**Integration role in libvirt tests**
- Acts as regression baseline for architecture/version-specific capability parsing.
- Negative probe results (`DeviceNotFound`) are part of expected detection logic, ensuring libvirt gracefully handles absent device classes.
- Property defaults/types drive libvirt feature gating for domain XML translation and CLI generation.

**Risks / fragility**
- High churn risk: `x-*` experimental fields and deprecated fields can change between QEMU versions/build options.
- Fixture sensitivity to ordering and breadth of large QMP lists can make updates noisy.
- Architecture skew risk: assumptions from this RISC-V fixture must not leak into x86/s390 code paths.
- Missing chunk context means some referenced type IDs/aliases may be defined outside this segment.

**Study notes**
- Treat numeric schema IDs as internal graph nodes; map them only through local references in the same fixture set.
- Prioritize parsing logic around:
  - virtio feature toggles and queue/iothread knobs,
  - VFIO migration/display/tracking knobs,
  - memory backend/tls/authz object availability.
- For future diffs, focus on semantic changes (new/removed properties, default flips, missing objects) over raw list length/order noise.

### Chunk 3: `chunk-40b87dea8c11-00003-of-00003`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.replies` (chunk 3/3)

- **Purpose:** Captures QMP/QOM probe replies for a RISC-V (`riscv64`) QEMU 9.1.0 capability snapshot used by libvirt tests. This chunk is late-stage probing (IDs `libvirt-24` to `libvirt-39`) focused on device properties, machine/CPU discovery, CLI option surface, and one unsupported CPU expansion path.
- **Important symbols/configuration:**
  - `device-list-properties` coverage includes `virtio-balloon-device`, `pcie-root-port`, `usb-host`, `vhost-user-fs-device`, `virtio-iommu-pci`.
  - Negative probes are explicit: `virtio-balloon-ccw` not found; `scsi-block`/`scsi-generic` marked not collected for this tuple.
  - `virtio-*` feature flags surfaced repeatedly: `packed`, `in_order`, `iommu_platform`, `event_idx`, `queue_reset`, `disable-legacy`, `disable-modern`, `x-disable-legacy-check`.
  - Memory backend capabilities via `qom-list-properties` for `memory-backend-file` and `memory-backend-memfd` (NUMA policy, prealloc knobs, hugepage/memfd fields).
  - `query-machines` reports RISC-V machine set (`none`, `spike` default, `virt`, `sifive_*`, `shakti_c`, `microchip-icicle-kit`), with `virt` showing `acpi: true`, `cpu-max: 512`.
  - `query-cpu-definitions` includes `rv64`, `max`, `any`, `rva22*`, vendor cores (`sifive-*`, `thead-c906`, `veyron-v1`), plus experimental `x-rv128`.
  - `query-command-line-options` is broad; visible options include `machine`, `spice`, `virtfs`, `fsdev`, `vnc`, `drive`, etc.
  - `query-cpu-model-expansion` with model `host` and type `static` returns unsupported expansion error.
- **Dependencies:** Assumes QEMU exposes stable QMP command schemas and property names/types; libvirt test parser depends on exact JSON structure, IDs, and some error payloads.
- **Integration role:** Acts as a golden capability fixture for libvirt’s qemu capability detection logic on RISC-V, including both supported features and expected failure responses.
- **Risks/regression sensitivity:**
  - High churn risk in option/property lists and defaults across QEMU releases can cause fixture drift.
  - Exact error text/class matching may be brittle (`DeviceNotFound`, `GenericError`, “not collected” wording).
  - Architecture-specific absence/presence (e.g., no `virtio-balloon-ccw`, unsupported host model expansion) can break cross-arch assumptions if reused improperly.
  - As a partial chunk, upstream command context and earlier probes are not visible; interpretation should be merged with chunks 1/3 and 2/3.
- **Study notes:**
  - Track which of these probed properties are actually consumed by libvirt capability flags versus preserved pass-through metadata.
  - Compare this RISC-V fixture against x86/aarch64 fixtures for differences in machine defaults, ACPI/AIA knobs, and CPU model expansion behavior.
  - Pay attention to repeated virtio transport properties; they often drive migration/device XML compatibility decisions.
