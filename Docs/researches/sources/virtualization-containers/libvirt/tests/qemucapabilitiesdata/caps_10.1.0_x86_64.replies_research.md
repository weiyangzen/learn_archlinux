# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies/chunk-5381d727feb6-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies/chunk-5381d727feb6-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies/chunk-5381d727feb6-00003-of-00004_research.md` |
| 4 | 786432-944440 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies/chunk-5381d727feb6-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5381d727feb6-00001-of-00004`

### CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies` (0-262144)

**Purpose**
- Captures a recorded QMP session fixture for libvirt tests against QEMU `10.1.0` on `x86_64`.
- Establishes baseline capability discovery flow: `qmp_capabilities` -> `query-version` -> `query-target` -> `query-qmp-schema`.
- Provides a large schema snapshot that libvirt can parse to derive feature/capability support.

**Important symbols/configuration**
- Session IDs (`libvirt-1..4`) show deterministic request/response ordering used by tests.
- Version/arch anchors:
  - `qemu.major=10, minor=1, micro=0`, `package="v10.1.0"`
  - `arch="x86_64"`
- `query-qmp-schema` return is the core payload:
  - `meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`
  - Heavy use of numeric type aliases (`"arg-type": "60"`, `"ret-type": "182"`, etc.) that cross-reference later schema entries.
- Feature annotations in commands/types are important for capability logic:
  - `"deprecated"` (e.g., `drive-backup`, some `block-job-*`)
  - `"unstable"` (many `x-*` commands)
  - `"allow-oob": true` on selected commands (`migrate-recover`, `yank`, etc.)

**Dependencies**
- QMP JSON protocol semantics and QEMU’s schema format.
- libvirt test/parser code that consumes this fixture (capability extraction logic).
- Cross-chunk continuity: this chunk ends mid-schema (truncated at type `423`), so type resolution depends on later chunks.

**Integration role**
- Acts as golden input for regression tests of libvirt’s QEMU capability detection layer.
- Helps verify handling of modern QEMU surfaces: block graph, migration knobs, confidential computing (`SEV`/`SGX`), CXL, virtio debug/status, etc.
- Encodes compatibility pressure points (deprecated vs newer commands) that libvirt must map correctly.

**Risks**
- Large, dense fixture is fragile to upstream QEMU schema churn.
- Numeric type indirection makes manual review/error detection difficult.
- Mis-handling `deprecated`/`unstable` markers can cause incorrect capability gating.
- Partial-chunk reading risk: conclusions about full type graph are incomplete until chunks 2-4 are reviewed.

**Study notes**
- Prioritize tracing how libvirt maps:
  - block APIs (`drive-backup` vs `blockdev-backup`, block job lifecycle commands/events),
  - migration parameters/capabilities,
  - security/confidential-guest queries (`query-sev*`, `query-sgx*`).
- Validate whether parser logic depends on command presence only, or also on per-command feature flags.
- When reviewing next chunks, complete unresolved type chains starting at late entries (cutoff at `423`).

### Chunk 2: `chunk-5381d727feb6-00002-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies` (chunk `00002/00004`)

### Purpose
This chunk is a mid-file segment of a **captured QMP reply fixture** used by libvirt capability tests. It records what QEMU 10.1.0 on x86_64 reports for schema/types and selected runtime capability probes.

### Important symbols / configuration surfaced in this chunk
- Large portion of `query-qmp-schema` type table (`name` IDs in ~`424..810` range), including:
  - Core meta-types: `enum`, `object`, `array`, `alternate`, `builtin`.
  - Migration-related enums/objects (`437`, `441`, `575`, etc.).
  - Object model exposure for backend/device classes (e.g., `memory-backend-*`, TLS creds, authz, cryptodev, SEV/SNP/TDX).
  - Block/image format and crypto schema (qcow2/vmdk/luks/rbd/file, encryption option objects, hash/cipher enums).
  - Chardev/socket/address and transport schema (`630`, `654`, `655`, `670`, `784`, etc.).
- Explicit command/reply pairs:
  - `query-kvm` → `{ enabled: true, present: true }`.
  - `qom-list-types` → very large type inventory (CPU models, machine types, buses, devices, backends).
  - `device-list-properties` for `virtio-blk-pci` and `virtio-net-pci` with default values and feature toggles.

### Dependencies and linkages
- Depends on QEMU’s QMP command set and QAPI schema shape for this exact build/version/arch.
- Consumed by libvirt test logic that parses fixture replies to infer capabilities and regression-check parser behavior.
- Cross-links internally through numeric type IDs (`type: "NNN"`), meaning validity depends on full-file consistency across chunks.

### Integration role in the repo
- Acts as a **golden snapshot** for capability detection paths (machine types, CPU models, virtio properties, migration/block/chardev semantics).
- Supports deterministic testing without requiring live QEMU during unit/fixture-driven test runs.

### Risks / fragility
- Highly version-sensitive: small upstream QEMU schema/property changes can break expectations.
- Includes deprecated/unstable-feature markers (`features: ["deprecated"]`, `["unstable"]`), which are likely churn points.
- Numeric ID indirection makes manual diff review error-prone; semantic changes can hide in ID remapping.
- Truncated chunk view means some referenced types are outside this slice; local interpretation must avoid full-schema assumptions.

### Study notes
- Best read by grouping into domains: migration, block/encryption, memory-backends, chardev/net, and QOM inventory.
- For capability evolution tracking, compare:
  1. `qom-list-types` deltas (new/removed models/devices),
  2. `device-list-properties` defaults/toggles (notably virtio feature flags),
  3. schema feature annotations (`deprecated`/`unstable`).

### Chunk 3: `chunk-5381d727feb6-00003-of-00004`

## `caps_10.1.0_x86_64.replies` (chunk `00003/00004`) Research Notes

- **Purpose**
  - This chunk is a recorded QMP reply fixture used by libvirt tests to model QEMU 10.1.0 capability discovery on `x86_64`.
  - It captures management-plane introspection, not runtime guest execution.

- **Important symbols / configuration captured**
  - Repeated `device-list-properties` responses for many device types: `virtio-scsi-pci`, `vfio-pci`, `scsi-hd`, `ide-hd`, `VGA`, `vmware-svga`, `qxl`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `pcie-root-port`, `usb-host`, `vhost-user-fs-device`, etc.
  - Architecture absence signals via errors: `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw` => `DeviceNotFound` (expected for this x86_64 profile).
  - IOMMU knobs: `intel-iommu` (`pt`, `device-iotlb`, `intremap`, `aw-bits`, etc.) and `amd-iommu` (`pt`, `device-iotlb`, `xtsup`).
  - Machine inventory (`query-machines`): default machine is `pc-i440fx-10.1` (alias `pc`), `pc-q35-10.1` present (alias `q35`), many legacy machine types marked deprecated.
  - CPU model catalog (`query-cpu-definitions`): large set of named Intel/AMD generations with `migration-safe` and `unavailable-features`.
  - Host expansion (`query-cpu-model-expansion`): expanded `host` CPU props show `vendor: AuthenticAMD`, model string consistent with Ryzen-era host, and a very large feature bit map.
  - Capability negatives: `query-sev-capabilities` and `query-sgx-capabilities` fail due to missing `/dev/sev` and `/dev/sgx_vepc`.
  - CLI schema coverage (`query-command-line-options`): options like `machine`, `spice`, `iscsi`, `virtfs`, `fsdev`, `drive`, etc., with typed parameters.

- **Dependencies implied**
  - Depends on QEMU QMP schema/version behavior for 10.1.0.
  - Depends on host environment at capture time (CPU features, kernel device nodes for SEV/SGX, enabled accelerators/backends).
  - Consumed by libvirt test parsers that map these replies to internal capability flags.

- **Integration role in libvirt**
  - Serves as a regression fixture for capability probing logic (device support, machine types, CPU model handling, memory backend properties, CLI option parsing).
  - Validates translation from raw QMP data into libvirt’s domain XML and compatibility decisions.

- **Risks / fragility**
  - Highly brittle to upstream QEMU property churn (new/removed fields, default changes, renamed types).
  - Error-path fixtures (`DeviceNotFound`, missing SEV/SGX devices) are environment-sensitive and may differ across builders.
  - Very large CPU-property matrices can cause subtle parser regressions and noisy diffs.
  - This is a partial chunk ending mid-object, so conclusions must be limited to visible records.

- **Study notes**
  - Focus first on high-signal commands for capability logic: `query-machines`, `query-cpu-definitions`, `query-cpu-model-expansion`, and selected `device-list-properties`.
  - Track “default-value” fields carefully; libvirt often keys behavior off defaults vs explicit toggles.
  - Treat negative capability replies (missing devices/features) as first-class test inputs, not incidental failures.

### Chunk 4: `chunk-5381d727feb6-00004-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies` (chunk `5381d727feb6-00004-of-00004`)

- **Purpose:** Fixture data for libvirt’s QEMU capability parsing tests, encoded as QMP command/response exchanges. This chunk focuses on CPU model expansion, CPU definition catalogs, and machine-type catalogs for x86_64 on QEMU 10.1.0.
- **Important symbols/configuration:**
- QMP calls: `qmp_capabilities`, `query-cpu-definitions`, `query-cpu-model-expansion` (`static`/`full`), `query-machines`.
- Request IDs (`libvirt-50`..`libvirt-6`) are stable anchors for test matching.
- Host CPU expansion (`name: host`) shows AMD host (`vendor: AuthenticAMD`, Ryzen 9 3900X), `svm: true`, `vmx: false`, many AVX-512/AMX features disabled.
- Critical variant: `host` with props `{migratable:false, hv-passthrough:true}` flips many `hv-*` flags on, sets `hv-vendor-id: "Linux KVM Hv"`, changes `hv-spinlocks`, `x-hv-max-vps`, and exposes a less migration-safe feature set.
- `query-cpu-definitions` returns a large CPU-model matrix with `alias-of`, `unavailable-features`, `migration-safe`, `deprecated`.
- `query-machines` lists many pc/q35/i440fx versions; defaults indicate `pc-i440fx-10.1` (`alias: pc`) and `pc-q35-10.1` (`alias: q35`), with newer q35 supporting high `cpu-max` (4096).
- **Dependencies:** Depends on QEMU’s QMP schema/behavior, accelerator/backend behavior (KVM vs TCG traits appear in returned props), and host CPU exposure. Consumed by libvirt test code that validates capability parsing and normalization.
- **Integration role:** Acts as a golden snapshot for regression tests of libvirt capability detection, CPU feature translation, migration-safety logic, and machine-type handling.
- **Risks:**
- Highly environment/version-sensitive (`host` expansion is especially fragile across hardware/kernel/QEMU changes).
- Feature-name duplication conventions (`foo`, `foo_bar`, `foo-bar`) can cause parser/normalizer edge cases.
- `migratable`/`hv-passthrough` deltas are easy to regress and directly impact live-migration compatibility.
- Large CPU definition tables are prone to churn (new models, deprecations, unavailable feature changes).
- **Study notes:**
- Best comparison target in this chunk is `libvirt-51` vs `libvirt-52` to understand Hyper-V passthrough and migration tradeoffs.
- Distinguish `static` vs `full` expansion semantics (`max` static resolves to a base-style feature set; `full` includes richer runtime props).
- Use `query-cpu-definitions` as the authoritative compatibility matrix in tests, not ad-hoc model assumptions.
