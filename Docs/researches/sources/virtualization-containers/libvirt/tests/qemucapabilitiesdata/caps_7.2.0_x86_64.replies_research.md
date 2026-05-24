# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.replies/chunk-62b06ff717ef-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.replies/chunk-62b06ff717ef-00002-of-00003_research.md` |
| 3 | 524288-756432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.replies/chunk-62b06ff717ef-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-62b06ff717ef-00001-of-00003`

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

### Chunk 2: `chunk-62b06ff717ef-00002-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.replies` (chunk `00002/00003`)

- **Purpose**
  - This chunk is a captured QMP transcript fixture for libvirt capability probing against **QEMU 7.2.0 on x86_64**.
  - It records both schema/type metadata and command replies used by libvirt tests to validate capability detection and device-property parsing.

- **Important symbols/configuration in this chunk**
  - Large block of **QAPI type graph entries** (`name: "445"` … `name: "704"`) with `meta-type` values (`object`, `enum`, `array`, `alternate`) and feature flags (`deprecated`, `unstable`).
  - Key enum/object families visible here:
    - Memory backends and NUMA policy (`policy` type `471`, `memory-backend-file`, `memory-backend-memfd` fields like `prealloc`, `hugetlb`, `mem-path`, `seal`).
    - Block/image creation and encryption types (`qcow2`, `vmdk`, `luks`, `rbd`, cipher/hash enums).
    - Chardev/network endpoint structures and enums (`inet/unix/vsock/fd`, many `chardev-*` subtypes).
    - Input/key/button enums and trace/injection-related block I/O enums.
  - Runtime probe replies include:
    - `query-kvm` => `enabled/present: true`.
    - `qom-list-types` => extensive available machine/device/object class inventory.
    - `device-list-properties` for many key devices (`virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `pcie-root-port`, `virtio-mem-pci`, `virtio-iommu-pci`, etc.).
    - Expected negative probes on x86 (`virtio-*-ccw` => `DeviceNotFound`).
    - Missing tuple capture errors for `scsi-block`/`scsi-generic` in this fixture.

- **Dependencies**
  - Consumed by libvirt’s QEMU capability test/parsing stack (qemucapabilities test data path).
  - Semantics depend on QEMU QMP/QAPI behavior and on build-time-enabled device models/features in the probed binary.

- **Integration role**
  - Acts as a deterministic golden input for regression tests: libvirt parses this transcript to derive supported machine types, device properties, feature flags, and architecture-specific absence/presence.
  - Bridges raw QMP surface (`qom-list-types`, `device-list-properties`, `qom-list-properties`) to libvirt’s internal capability model.

- **Risks / fragility**
  - **High churn surface**: `x-*` experimental fields, `deprecated`/`unstable` tags, and long property lists can change across QEMU minors.
  - **Ordering sensitivity**: numeric QAPI type IDs and long enumerations are brittle if test logic assumes stable ordering.
  - **Build/arch variance**: fixture encodes x86 assumptions (e.g., no CCW devices); using it outside matching target/build can cause false failures.
  - **Partial capture boundaries**: this is mid-file; full probe sequencing/context is not visible in this chunk alone.

- **Study notes**
  - Compare shared virtio PCI property patterns (`disable-legacy`, `packed`, `event_idx`, `indirect_desc`, `iommu_platform`) across blk/net/scsi/balloon/gpu/iommu.
  - Track memory backend deltas: `memory-backend-file` (`mem-path`, `pmem`, `discard-data`) vs `memory-backend-memfd` (`hugetlb`, `hugetlbsize`, `seal`).
  - For capability logic, treat `DeviceNotFound` and “not collected for this tuple” as distinct outcomes (absence vs fixture coverage gap).

### Chunk 3: `chunk-62b06ff717ef-00003-of-00003`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.replies` (chunk `62b06ff717ef-00003-of-00003`)

### Purpose
This chunk captures late-stage QMP reply fixtures used by libvirt capability tests for QEMU `7.2.0` on `x86_64`. It records expected responses for machine discovery, CPU model catalogs/expansions, option surfaces, and platform security capability probes.

### Important symbols/configuration
- Large CPU property/feature map (`libvirt-41`) with many x86 flags (`vmx-*`, `svm`, `avx*`, `sgx*`, `hv-*`, `kvm-*`, mitigation flags like `spec-ctrl`, `mds-no`, `taa-no`).
- `query-machines` (`libvirt-42`, later again as `libvirt-5`):
  - Includes many `pc-i440fx-*` and `pc-q35-*` versions, plus `microvm`, `none`, `isapc`, `x-remote`.
  - `pc-i440fx-7.2` marked default with alias `pc`; `pc-q35-7.2` alias `q35`.
- `qom-list-properties`:
  - `none-machine` (`libvirt-43`) baseline machine properties.
  - `generic-pc-machine` (`libvirt-44`) adds PC-specific knobs (`smm`, `acpi`, `pit`, `pic`, `vmport`, `hpet`, `sata`, SMBIOS/firmware size controls, SGX EPC property).
- `query-cpu-definitions` (`libvirt-45`, later `libvirt-2`): extensive CPU model list with `alias-of`, `migration-safe`, `deprecated`, and `unavailable-features`.
- `query-command-line-options` (`libvirt-46`): option schemas for `machine`, `drive`, `chardev`, `spice`, `vnc`, `fsdev`, `virtfs`, etc.
- Security capability probes:
  - `query-sev-capabilities` fails: `/dev/sev` missing.
  - `query-sgx-capabilities` fails: SGX not enabled in KVM.
- CPU expansions:
  - Host expansions (`libvirt-49/50/51`) show real host signature (`vendor: AuthenticAMD`, Ryzen 9 3900X model-id).
  - Later `max` expansion (`libvirt-3/4`) reflects TCG-like synthetic CPU (`model-id: QEMU TCG CPU version 2.5+`).

### Dependencies
- QEMU QMP command/reply schema and x86 CPU model database.
- Host acceleration/security environment (KVM, `/dev/sev`, SGX enablement) materially changes returned capabilities.
- Libvirt test parser relies on `id`-keyed request/response pairing and stable JSON structure.

### Integration role
This fixture is a golden snapshot for libvirt’s qemu-capabilities detection logic. It validates:
- machine type support matrix,
- CPU model filtering and migration-safety metadata,
- feature normalization/mapping,
- handling of expected error replies for unavailable hardware security features,
- behavior differences across execution contexts (host/KVM-like vs TCG-like sections).

### Risks
- Highly version-sensitive: minor QEMU updates can reorder/add/remove models/features and break fixture-based tests.
- Mixed feature naming styles (`sse4.1`, `sse4_1`, `sse4-1`, `lahf-lm` vs `lahf_lm`) can cause normalization bugs.
- Duplicate/near-duplicate unavailable-feature entries in some models can trip strict dedupe/compare logic.
- Expected error text (`/dev/sev`, SGX message) is environment/string-fragile.

### Study notes
- Treat this as raw capability truth, not a normalized API contract.
- When debugging test drift, first diff:
  1. `query-cpu-definitions` unavailable-features arrays,
  2. `query-machines` defaults/aliases,
  3. host vs max CPU expansion deltas,
  4. security probe error payloads.
- The ID sequence restart (`libvirt-49..51` then `libvirt-1..5`) suggests multiple capture phases in one fixture; consumers must not assume globally monotonic IDs.
