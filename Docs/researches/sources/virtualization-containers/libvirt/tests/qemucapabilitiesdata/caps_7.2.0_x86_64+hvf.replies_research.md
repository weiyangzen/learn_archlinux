# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies/chunk-fd45befed705-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies/chunk-fd45befed705-00002-of-00003_research.md` |
| 3 | 524288-756434 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies/chunk-fd45befed705-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fd45befed705-00001-of-00003`

## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies` (00001/00003)

### Purpose
This chunk is a captured QMP conversation fixture used by libvirt tests to model capabilities for a specific QEMU build (`v7.2.0`, `x86_64`, `+hvf` in filename).  
It includes:
- QMP handshake (`qmp_capabilities`)
- Basic identity queries (`query-version`, `query-target`)
- A very large `query-qmp-schema` reply that defines supported commands/events/types.

### Important symbols / configuration
- Early concrete identity data:
  - `qemu`: `major=7`, `minor=2`, `micro=0`
  - `package`: `v7.2.0`
  - target `arch`: `x86_64`
- Schema is type-indexed (stringified numeric IDs like `"175"`, `"291"`) and uses `meta-type` values:
  - `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`
- Capability markers in schema entries:
  - `"features": ["unstable"]`
  - `"features": ["deprecated"]`
  - command flags like `"allow-oob": true` (e.g., migration/yank-related commands)
- Broad command surface appears in this chunk: block layer, migration, chardev, netdev, display/VNC/SPICE, memory/NUMA, TPM/SEV/SGX, object/QOM APIs.

### Dependencies
- Depends on QEMU’s QMP schema shape and naming for 7.2.0.
- Consumed by libvirt test code that parses QMP replies into internal capability flags.
- Implies JSON parsing and schema-walking logic that interprets:
  - command presence/absence
  - feature annotations (`deprecated`/`unstable`)
  - enum/object/alternate type links.

### Integration role
- Acts as a regression fixture in `qemucapabilitiesdata`: libvirt can validate capability detection without launching real QEMU.
- Enables deterministic tests for platform/version-specific capability matrices (here: `x86_64 + hvf` variant).

### Risks
- Fixture drift risk: QEMU schema evolves; stale fixtures can hide parser regressions or cause false failures.
- Numeric type-ID indirection increases parser fragility if assumptions about ordering/ID stability leak into logic.
- This is only chunk 1/3 and ends mid-structure; conclusions must avoid assuming full-file completeness.
- Presence of commands in schema does not equal runtime usability in every launch/configuration.

### Study notes
- Focus review on how libvirt maps:
  - command names + feature flags to capability bits
  - migration-related enums/capabilities (`query-migrate*`, migration status/capability enums)
  - block job/status models (rich set of block/job commands/events)
- Validate test expectations around `deprecated` vs replacement commands (`drive-*` vs `blockdev-*` patterns).
- In later chunks, confirm whether additional schema sections/events alter feature inference for this fixture.

### Chunk 2: `chunk-fd45befed705-00002-of-00003`

## Chunk Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies` (chunk 2/3)

### Purpose
This chunk is a recorded QMP reply fixture used by libvirt capability tests for `qemu 7.2.0` on `x86_64` with `hvf`. It captures:
- QAPI type metadata (many object/enum/alternate definitions),
- runtime capability probes (`query-kvm`, `qom-list-types`),
- per-device property inventories (`device-list-properties`),
- selected QOM class property dumps (`qom-list-properties`).

### Important Symbols / Configuration
- Numeric QAPI type IDs (`445`..`704`) define structured schemas for memory backends, block/image formats, chardev backends, input enums, PCI topology, etc.
- Feature markers appear in schema:
- `deprecated` fields (e.g., several `opened`/`loaded` flags),
- `unstable` throttling fields (`x-iops-*`, `x-bps-*`).
- `query-kvm` result:
- `enabled: false`, `present: false` (critical for HVF profile behavior).
- `qom-list-types` contains extensive device/type universe (machine types, CPU models, virtio/vhost/vfio, PCI bridges, IOMMU, memory backends, etc.).
- `device-list-properties` coverage includes:
- virtio (`blk/net/scsi/gpu/balloon/mem/iommu`),
- storage (`scsi-hd`, `ide-hd`, `usb-storage`),
- platform devices (`PIIX4_PM`, `ICH9-LPC`, `mch`, `pcie-root-port`),
- passthrough (`vfio-pci`),
- USB (`usb-redir`, `usb-host`),
- IOMMU (`intel-iommu`, `amd-iommu`).
- Negative probes:
- `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw` => `DeviceNotFound`,
- `scsi-block` / `scsi-generic` => explicit “device dump was not collected” error string.

### Dependencies
- Depends on QEMU QMP command surface and QAPI schema as serialized in this run.
- Consumed by libvirt test code that parses capability replies and device property sets.
- Tied to accelerator/arch tuple (`x86_64+hvf`), not a generic KVM/Linux profile.

### Integration Role
This fixture is effectively a contract for libvirt’s capability-detection logic:
- determines which devices/properties should be considered available,
- validates handling of absent/unsupported devices and special error forms,
- validates memory backend and CPU feature introspection paths.

### Risks / Fragility
- Numeric schema IDs are order-sensitive; upstream QAPI regeneration can shift IDs and break strict fixture comparisons.
- `x-*` properties are implementation/internal knobs and may drift between QEMU builds.
- Mixed negative outcomes (`DeviceNotFound` vs “not collected”) require parser/tests to distinguish semantic absence from fixture incompleteness.
- HVF run reporting no KVM may expose code paths that incorrectly assume KVM-based features.

### Study Notes
- Cross-map these numeric types with chunk 1/3 and 3/3 to recover full semantic names and command contexts.
- Pay special attention to:
- memory backend structs (`memory-backend-file`, `memory-backend-memfd`) and NUMA policy fields,
- virtio feature toggles (`packed`, `event_idx`, `indirect_desc`, `iommu_platform`, `disable-legacy`),
- accelerator-dependent differences (`query-kvm` false while many KVM-related types still listed in QOM).

### Chunk 3: `chunk-fd45befed705-00003-of-00003`

### CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies` (chunk `fd45befed705-00003-of-00003`)

**Purpose**
- This chunk is a recorded QMP reply fixture used by libvirt capability tests.
- It captures late-stage capability probing outputs for a QEMU 7.2.0 x86_64 target (including machine models, CPU models, CPU expansion, and CLI option schema).

**Important symbols / configuration seen**
- Request/response IDs like `libvirt-41`…`libvirt-51`, then another sequence restarting at `libvirt-1`…`libvirt-5`.
- Large CPU property/type map (bool/int/string/enum-like types) including virtualization/security flags (`vmx-*`, `svm`, `spec-ctrl`, `ssbd`, `taa-no`, `arch-capabilities`, Hyper-V flags, etc.).
- `query-machines` output with many `pc-i440fx-*` and `pc-q35-*` variants, `microvm`, `none`, aliases (`pc`, `q35`), `is-default`, `cpu-max`, and NUMA support flags.
- `qom-list-properties` for `none-machine` and `generic-pc-machine`, exposing machine tunables (`acpi`, `smm`, `vmport`, `hpet`, firmware/memory/kernel params, SGX EPC field, etc.).
- `query-cpu-definitions` returns model catalog with `alias-of`, `migration-safe`, `deprecated`, and `unavailable-features`.
- `query-command-line-options` returns per-option parameter schema (`machine`, `drive`, `spice`, `vnc`, `chardev`, `fsdev`, etc.).
- Capability error paths are explicitly recorded:
  - `query-sev-capabilities` -> `/dev/sev` missing.
  - `query-sgx-capabilities` -> SGX not enabled in KVM.
- CPU expansion probes for `host`/`max` with detailed resolved `props`, including `migratable` toggles and `hv-passthrough`.

**Dependencies**
- Depends on QEMU QMP command set and its exact JSON shape for this version.
- Depends on libvirt test harness logic that replays/parses `.replies` files by command ID.
- Implicitly depends on accelerator/host context reflected in expansion and feature availability (e.g., many `vmx-*` false, AMD vendor string, KVM/SGX/SEV error outputs).

**Integration role in libvirt**
- Serves as deterministic input for qemu capability detection tests.
- Validates libvirt handling of:
  - machine-type enumeration and defaults,
  - CPU model aliasing and migration safety metadata,
  - CPU feature expansion semantics,
  - unsupported capability probing (SEV/SGX failures),
  - command-line option discovery surface.

**Risks / fragility**
- Highly version-sensitive: field names, option schemas, feature lists, and ordering can change across QEMU releases.
- Host-influenced CPU expansion snapshots can drift and cause fixture mismatch.
- Duplicate/variant feature naming (`sse4.2`, `sse4_2`, `sse4-2`, etc.) increases parser normalization risk.
- Error-string assertions are brittle if upstream wording changes.

**Study notes**
- Compare this chunk’s `query-cpu-definitions` blocks (`libvirt-45` vs later `libvirt-2`) to understand multi-pass probing differences.
- Track where libvirt normalizes feature aliases and filters `unavailable-features`.
- Verify how tests key responses when IDs restart (`libvirt-1`) within the same fixture file.
