# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.replies/chunk-778681d1be15-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.replies/chunk-778681d1be15-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.replies/chunk-778681d1be15-00003-of-00004_research.md` |
| 4 | 786432-894439 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.replies/chunk-778681d1be15-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-778681d1be15-00001-of-00004`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.replies` (chunk `00001/00004`)

### Purpose
This chunk is a recorded QMP reply fixture for libvirt tests, representing a QEMU `10.0.0` (`package: v10.0.0`) `x86_64` target.  
It captures:
- QMP session bootstrap (`qmp_capabilities`)
- Version/target probes (`query-version`, `query-target`)
- A very large `query-qmp-schema` response used as the capability source of truth for parsing logic.

### Important symbols / configuration
- Session IDs: `libvirt-1..4` indicate deterministic command-response ordering.
- Core identity fields:
  - `qemu.major/minor/micro = 10.0.0`
  - `arch = x86_64`
- `query-qmp-schema` content is the key payload:
  - `meta-type` categories: `command`, `event`, `object`, `enum`, `array`, `builtin`, `alternate`.
  - Dense numeric type references (`"arg-type": "58"`, `"ret-type": "[182]"`) define the schema graph.
  - Feature flags mark stability:
    - `"deprecated"` on legacy interfaces (e.g., `drive-backup`, some net/migration fields).
    - `"unstable"` on `x-*` commands and experimental options.
  - Large command domains present in this chunk: block layer, migration, device/qom, memory/NUMA, display, networking, security (`SEV`/`SGX`), CXL, stats, virtio introspection.

### Dependencies
- Consumed by libvirt’s test harness for QEMU capability parsing (golden-data style fixture behavior).
- Semantically depends on QMP schema conventions from QEMU (command/event/type modeling, feature annotations).

### Integration role
- Acts as deterministic input for tests that convert raw QMP schema into libvirt internal capability flags/feature matrices.
- Validates behavior without requiring a live QEMU process, especially around:
  - command availability detection,
  - feature gating (`deprecated`/`unstable`),
  - typed argument/return handling.

### Risks
- Schema drift risk: any QEMU schema change can invalidate expectations in capability parsers/tests.
- Fragility from numeric type indirection: parser bugs can silently mis-map capabilities.
- Stability filtering risk: mishandling `unstable`/`deprecated` flags can produce false capability exposure.
- This is only chunk `1/4`; interpretations are partial until full file is reviewed.

### Study notes
- For follow-up chunks, track completion of type tables and any tail-end enum/object closures.
- Useful focus areas for parser verification:
  - block job and blockdev variants,
  - migration capability/parameter objects,
  - machine/CPU query objects,
  - security feature objects (`query-sev*`, `query-sgx*`),
  - unstable `x-*` command handling policy.

### Chunk 2: `chunk-778681d1be15-00002-of-00004`

## CHUNK Research Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.replies` (chunk `00002/00004`)

### Purpose
- This chunk is a mid-file slice of a **recorded QMP reply fixture** used by libvirt capability tests for QEMU `10.0.0` on `x86_64`.
- It captures two layers: a large `query-qmp-schema` type catalog (numeric type IDs) and concrete probe replies (`query-kvm`, `qom-list-types`, `device-list-properties`).

### Important symbols / configuration observed
- `query-qmp-schema` section defines many `meta-type` entries (`enum`, `object`, `array`, `alternate`) with numeric names (`437`…`802`), indicating schema-driven capability parsing.
- Migration-related schema features appear heavily (`postcopy-*`, `multifd`, `dirty-bitmaps`, `zero-copy-send`, `dirty-limit`, etc.), suggesting migration capability coverage is part of this fixture.
- Object model exposure via `qom-list-types` includes many machine versions (`pc-i440fx-*`, `pc-q35-*`), CPU models, virtio/vfio devices, and object backends (`memory-backend-*`, `iothread`, `secret`, `tls-*`, `sev-*`).
- `query-kvm` reply: `enabled: true`, `present: true` (KVM available in this test scenario).
- `device-list-properties` captured for `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, and `vfio-pci` (partial), including many `x-*`/debug/unstable toggles and migration/iommu/queue controls.
- Negative probes: `virtio-net-ccw` and `virtio-scsi-ccw` return `DeviceNotFound` (consistent with x86 test environment, not s390x/ccw).

### Dependencies and integration role
- Depends on QEMU QMP command semantics and libvirt’s qemu capability probing logic.
- Integrated as deterministic test input under `qemucapabilitiesdata`; libvirt tests likely replay/parse these JSON replies to validate capability detection and feature gating decisions.
- Coupled to architecture and build-time QEMU feature set (`x86_64`, KVM enabled, specific devices/types present).

### Risks / maintenance concerns
- Numeric schema IDs are opaque and version-sensitive; parser/tests can become brittle if QMP schema ordering changes across QEMU versions.
- Presence of deprecated/unstable fields (`features: deprecated`, many `x-*`) increases churn risk in expected outputs.
- Very large `qom-list-types` output can cause high-noise diffs and fragile fixture updates.
- Device property defaults can change between minor QEMU versions, causing false test failures if fixtures are not version-pinned.

### Study notes
- To fully reason about capability extraction, correlate this chunk with earlier/later chunks where the schema starts/ends and where probe sequence boundaries are defined.
- Build a quick map from probe ID (`libvirt-5`, `libvirt-6`, etc.) to expected libvirt capability flags in test assertions.
- Treat `DeviceNotFound` replies as intentional negative capability signals, not test errors.

### Chunk 3: `chunk-778681d1be15-00003-of-00004`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.replies` (bytes 524288–786432)

### Purpose
This chunk is a mid-file segment of a QMP reply fixture used by libvirt capability tests. It captures expected responses for many `device-list-properties`, `qom-list-properties`, and capability queries against QEMU 10.0.0 on x86_64.

### Important symbols / configuration observed
- Probe IDs: `libvirt-12` through `libvirt-51` (sequential request/response pairs).
- Device property dumps for:
  - Storage: `scsi-hd`, `ide-hd`, `usb-storage`
  - Graphics: `VGA`, `vmware-svga`, `qxl`, `virtio-gpu-pci`, `virtio-gpu-device`
  - Core chipset/PCI: `PIIX4_PM`, `ICH9-LPC`, `mch`, `pcie-root-port`
  - Memory/virtio: `virtio-balloon-pci`, `virtio-balloon-device`, `virtio-mem-pci`, `nvdimm`
  - IOMMU: `intel-iommu`, `amd-iommu`, `virtio-iommu-pci`
  - USB/FS: `usb-host`, `usb-redir`, `vhost-user-fs-device`
- Explicit error cases included in fixture:
  - `virtio-balloon-ccw` not found
  - `scsi-block` / `scsi-generic` not collected for this version+tuple
  - `query-sev-capabilities` failed (`/dev/sev` missing)
  - `query-sgx-capabilities` failed (`/dev/sgx_vepc` missing)
- Machine catalog via `query-machines` includes many historical `pc-i440fx-*` and `pc-q35-*`; shows aliases (`pc`, `q35`) and default machine (`pc-i440fx-10.0`).
- CPU/model introspection:
  - Huge `qom-list-properties` for `max-x86_64-cpu` (feature toggles, Hyper-V flags, mitigations).
  - `query-cpu-definitions` with many named models and `unavailable-features`.
  - `query-cpu-model-expansion` for `host`/`base`; includes host-specific values (e.g., AMD vendor/model string).

### Dependencies
- Depends on QEMU QMP schema/output shape for:
  - `device-list-properties`
  - `qom-list-properties`
  - `query-machines`
  - `query-cpu-definitions`
  - `query-cpu-model-expansion`
  - `query-command-line-options`
- Consumed by libvirt test code that parses capability replies and maps them into libvirt’s internal capability model.

### Integration role
- Acts as a golden fixture for regression tests in libvirt’s QEMU capability detection path.
- Validates parsing of:
  - Device option surfaces (including `x-` experimental/debug knobs),
  - Machine/version availability and defaults,
  - CPU model availability and feature masks,
  - Expected failure paths for optional platform features (SEV/SGX) and missing devices.

### Risks / fragility
- High churn risk: property lists and defaults change across QEMU versions.
- Host/environment leakage risk: expanded host CPU data and missing `/dev/sev`/`/dev/sgx_vepc` can differ by build/test host.
- Ordering/enum drift risk: list order or option aliasing changes can break strict fixture comparisons.
- Experimental `x-*` properties are especially unstable and may cause noisy diffs.

### Study notes
- Treat this as a **partial view**: starts mid-property block and ends mid-`libvirt-51` response.
- IDs are useful anchors for cross-checking parser expectations in test harness logic.
- For later review, correlate:
  - `query-machines` defaults/aliases with libvirt machine-type selection,
  - CPU feature keys (including duplicate synonym forms like `sse4.1`, `sse4-1`, `sse4_1`) with normalization logic,
  - Expected error replies with negative-test assertions.

### Chunk 4: `chunk-778681d1be15-00004-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.replies` (chunk `00004/00004`)

### Purpose
Tail of a recorded QMP transcript used by libvirt capability tests for QEMU 10.0.0 on `x86_64`.  
This chunk captures CPU capability surfaces and machine-type inventory that libvirt parses into its internal QEMU capabilities model.

### Important symbols / configuration seen
- QMP flow: `qmp_capabilities` → `query-cpu-definitions` → `query-cpu-model-expansion` (twice) → `query-machines`.
- CPU definitions include:
  - special models: `max`, `host`, `base`
  - large matrix of versioned models (`Skylake-*`, `Icelake-*`, `SapphireRapids-*`, `EPYC-*`, etc.)
  - `alias-of`, `migration-safe`, `static`, `deprecated`, `unavailable-features`.
- Notable feature taxonomy in props:
  - mitigation/security flags: `spec-ctrl`, `ssbd`, `ibpb`, `amd-stibp`, `md-clear`, etc.
  - vector/ISA flags: `avx*`, `avx512*`, `amx*`, `gfni`, `vpclmulqdq`.
  - virtualization flags: `svm`, many `vmx-*`, many `kvm-*`, Hyper-V flags (`hv-*`) in earlier object tail.
- `query-cpu-model-expansion` for `max` returns `name: "base"` with a large `props` map; `model-id` is `QEMU TCG CPU version 2.5+`.
- `query-cpu-model-expansion` with `props: { "migratable": false }` appears identical in this chunk to the prior expansion.
- Machine inventory includes many deprecated compat machine types plus current ones:
  - aliases: `pc` -> `pc-i440fx-10.0`, `q35` -> `pc-q35-10.0`
  - `pc-q35-10.0` has `cpu-max: 4096`
  - `pc-i440fx-10.0` has `cpu-max: 255` and is default in this reply set.

### Dependencies
- QEMU QMP schema and x86 CPU model database.
- libvirt test parser for capability replies (`qemucapabilitiesdata` fixtures).
- Semantics of migration safety/deprecation from QEMU’s machine and CPU model metadata.

### Integration role
Fixture input for regression tests that verify libvirt correctly:
- detects available CPU models/features,
- handles alias/versioned CPU models and unavailable-feature sets,
- maps machine-type capabilities (hotplug, NUMA mem support, cpu-max, default machine).

### Risks / fragility
- Highly version-sensitive: new QEMU releases add/remove flags and models, causing fixture drift.
- Large duplicated/near-duplicated feature names (`sse4.2`/`sse4-2`/`sse4_2`, etc.) increase parser edge-case risk.
- Host-vs-TCG ambiguity: this sample shows TCG-style expansion and `host` unavailable `kvm`; tests may not represent KVM-accelerated behavior.
- Deprecated machine entries are numerous; filtering/selection logic can regress quietly.

### Study notes
- Verify why `query-cpu-model-expansion(max)` resolves to `base` in this environment and how libvirt interprets it.
- Compare this chunk with earlier chunks in the same file for full context of `libvirt-51` (cut here mid-object).
- For parser work, prioritize robustness on:
  - `alias-of` chains,
  - long `unavailable-features` arrays,
  - mixed boolean/integer/string props,
  - machine alias/default selection (`pc`, `q35`).
