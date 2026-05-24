# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.replies/chunk-214399e709a8-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.replies/chunk-214399e709a8-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.replies/chunk-214399e709a8-00003-of-00004_research.md` |
| 4 | 786432-872748 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.replies/chunk-214399e709a8-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-214399e709a8-00001-of-00004`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.replies` (chunk 1/4)

### Purpose
This chunk is a captured QMP reply fixture used by libvirt capability tests. It records:
- QMP session bootstrap (`qmp_capabilities`)
- QEMU identity (`query-version` => `9.2.0`, `query-target` => `x86_64`)
- A very large `query-qmp-schema` dump that defines commands/events/types for this QEMU build (with AMD SEV support signals present).

### Important symbols / configuration signals
- Session IDs are deterministic (`libvirt-1..4`), useful for replay-style tests.
- Version tuple and package string are explicit (`major=9, minor=2, micro=0`, `package=v9.2.0`).
- Arch is explicit: `x86_64`.
- Capability surface is inferred from schema presence:
  - SEV/attestation flow: `query-sev`, `query-sev-capabilities`, `query-sev-launch-measure`, `sev-inject-launch-secret`, `query-sev-attestation-report`.
  - SEV object model includes `sev-guest` and `sev-snp-guest` QOM types.
- Schema entries carry stability markers:
  - `features: ["deprecated"]` on legacy commands/types.
  - `features: ["unstable"]` on experimental/x- prefixed surfaces.

### Dependencies
- Depends on QEMU QMP JSON schema format and command naming.
- Consumed by libvirt test logic that parses QMP replies into internal capability flags.
- Tied to specific QEMU build/version; schema shape and numeric type IDs are version-specific.

### Integration role in repo
- Acts as a golden input for `qemucapabilitiesdata` tests.
- Validates that libvirt’s capability detection handles:
  - modern block/migration/net/device APIs,
  - deprecations/unstable flags,
  - security-related features (notably AMD SEV/SNP exposure in schema).

### Risks / caveats
- This is only chunk 1/4 and ends mid-schema; full capability conclusions require remaining chunks.
- Numeric type references (`"arg-type": "247"`, etc.) are opaque without complete schema resolution.
- Presence in schema != usable at runtime (depends on machine type, launch args, host support).
- Test fragility risk when upstream QEMU reorders/renumbers schema internals or changes feature flags.

### Study notes
- Read this file as a protocol trace + schema catalog, not as executable logic.
- For auditing capability detection, prioritize:
  - command names,
  - `features` metadata (`deprecated`/`unstable`),
  - security/migration/block command families.
- When comparing versions, focus on added/removed command names and feature tags rather than numeric type IDs.

### Chunk 2: `chunk-214399e709a8-00002-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.replies` (chunk `00002/00004`)

- **Purpose**
  - Captured QMP reply fixture for libvirt capability parsing tests against QEMU 9.2 on `x86_64` with AMD SEV context.
  - This chunk is mostly schema/type metadata plus runtime capability probes (`query-kvm`, `qom-list-types`, `device-list-properties`).

- **Important symbols / configuration observed**
  - Massive `query-qmp-schema` style type table (`meta-type`: `enum/object/array/alternate`) with numeric type IDs (`"458"`, `"507"`, etc.).
  - Security/confidential guest related types are present: `sev-guest`, `sev-snp-guest`, encryption/LUKS variants, policy enums.
  - `query-kvm` result: `"enabled": true`, `"present": true`.
  - `qom-list-types` includes many x86 machine/CPU/device classes, including `pc-q35-9.2-machine`, many `EPYC-*`, and objects like `iommufd`, `throttle-group`, `secret_keyring`.
  - `device-list-properties` shown for `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `scsi-hd` (truncated at end of chunk).
  - Architecture signal: `virtio-net-ccw` and `virtio-scsi-ccw` return `DeviceNotFound` (expected for x86/non-s390).

- **Dependencies**
  - Depends on QEMU QMP command contracts and exact property names/defaults.
  - Consumed by libvirt test logic that infers supported features from these replies.

- **Integration role in repo/tests**
  - Serves as a golden input for capability detection/regression tests.
  - Validates libvirt behavior across virtio/vfio/block/network/scsi feature surfaces and x86-specific device availability.

- **Risks / fragility**
  - Numeric schema IDs are opaque and version-fragile; small upstream QEMU schema changes can invalidate fixture comparisons.
  - Many `x-` prefixed/unstable options appear in properties; parsers must avoid overfitting to experimental fields.
  - Large enum/type surfaces increase churn risk across QEMU releases.
  - Chunk is partial; some structures (e.g., `scsi-hd` property list) are incomplete here.

- **Study notes**
  - Track capability inference from command outcomes, not just presence of type names.
  - Use this chunk to map architecture gating (`ccw` missing) and accelerator state (`KVM on`) to libvirt decisions.
  - For future diffs, focus first on: machine type set, SEV/SNP object presence, and per-device property default changes.

### Chunk 3: `chunk-214399e709a8-00003-of-00004`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.replies` (bytes 524288–786432)

### Purpose
This chunk is a mid/late segment of a captured QMP reply transcript used as test fixture data for libvirt capability probing on `x86_64` with AMD SEV context. It records what QEMU reported for device properties, machine types, CPU models/features, command-line option schemas, and confidential-computing capabilities.

### Important symbols and configuration surfaced
- QMP command/reply IDs such as `libvirt-13` through `libvirt-51`, then a restart at `libvirt-1` indicates multiple probe phases/sessions in one fixture.
- `device-list-properties` coverage includes storage, chipset, graphics, virtio, IOMMU, memory-hotplug, passthrough-related devices:
  - `ide-hd`, `usb-storage`, `usb-host`, `usb-redir`
  - `PIIX4_PM`, `ICH9-LPC`, `mch`, `pcie-root-port`
  - `VGA`, `vmware-svga`, `qxl`, `virtio-gpu-pci`, `virtio-gpu-device`
  - `virtio-balloon-pci`, `virtio-balloon-device`, `virtio-mem-pci`, `virtio-iommu-pci`
  - `intel-iommu`, `amd-iommu`, `nvdimm`, `vhost-user-fs-device`
- Expected negative probes are present:
  - `virtio-balloon-ccw` -> `DeviceNotFound`
  - `scsi-block` and `scsi-generic` -> fixture explicitly says dump not collected
- `qom-list-properties` includes:
  - `memory-backend-file`, `memory-backend-memfd`
  - machine classes `none-machine`, `generic-pc-machine`
  - very large `max-x86_64-cpu` property surface (feature flags, Hyper-V toggles, topology IDs, migration-related flags)
- `query-machines` lists many versioned `pc-i440fx-*` and `pc-q35-*` types; aliases/defaults appear (`pc-i440fx-9.2` alias `pc`, `pc-q35-9.2` alias `q35`).
- `query-cpu-definitions` enumerates many named models and versioned aliases with `unavailable-features`, `migration-safe`, `deprecated`.
- `query-command-line-options` captures CLI schema for options like `machine`, `drive`, `chardev`, `spice`, `vnc`, etc.
- Confidential compute probes:
  - `query-sev-capabilities` succeeds and includes `reduced-phys-bits`, `cbitpos`, `cert-chain`, `pdh`, `cpu0-id`.
  - `query-sgx-capabilities` fails with missing `/dev/sgx_vepc` (host/env dependent).
- `query-cpu-model-expansion` (`static` and `full`) for host model shows a concrete AMD EPYC host feature map and differences when `migratable=false` and `hv-passthrough=true`.

### Dependencies and integration role
- Depends on QEMU QMP schema/behavior for the tested version (`9.2.0`) and host capabilities (KVM, SEV, SGX presence/absence).
- Consumed by libvirt test code that parses capability replies and derives internal support flags, compatibility logic, and XML/QEMU translation behavior.
- Acts as regression lock for command/property presence, default values, error-class handling, and model-expansion semantics.

### Risks and fragility points
- Host-sensitive data embedded in fixture (`model-id`, SEV cert blobs, detailed host CPU flags) can become stale if probe methodology changes.
- Very large feature/property sets increase parser brittleness risk (missing/renamed flags, enum/default changes across QEMU releases).
- Error replies are part of expected behavior; tests must distinguish “expected unsupported” from real regression.
- Mixed/duplicated probe sequences (ID reset and repeated `query-cpu-definitions`) can break simplistic parsers that assume one linear session.
- Opaque binary-like strings (`cert-chain`, `pdh`) are high-noise and easy to mishandle in diff/review tooling.

### Study notes
- Treat this as a snapshot of observed capability surface, not normative API docs.
- Pay attention to patterns across virtio PCI/device pairs (`virtio-*-pci` vs `virtio-*-device`) and migration/modern/legacy toggles.
- Compare `query-cpu-definitions` and `query-cpu-model-expansion` together to understand static model catalog vs resolved host model realization.
- In adjacent chunks, verify transcript boundaries and whether two full capability passes are intentionally concatenated.

### Chunk 4: `chunk-214399e709a8-00004-of-00004`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.replies` (`chunk-214399e709a8-00004-of-00004`)

### Purpose
- Captures the tail of a recorded QMP capability probe for QEMU `9.2.0` on `x86_64` in libvirt tests.
- This chunk specifically covers:
  - Large `query-cpu-definitions` result continuation (`id: libvirt-2`).
  - Two `query-cpu-model-expansion` calls for `model=max` (`id: libvirt-3`, `id: libvirt-4`).
  - Full `query-machines` inventory (`id: libvirt-5`).

### Important symbols / configuration
- CPU definition fields repeatedly used: `name`, `typename`, `unavailable-features`, `alias-of`, `static`, `migration-safe`, `deprecated`.
- Model versioning and aliases are explicit (examples: `Haswell-v*`, `Icelake-Server-v*`, `EPYC-*`, aliases like `Haswell -> Haswell-v1`).
- `query-cpu-model-expansion` output (`name: base`) shows a very large `props` map:
  - `vendor: "AuthenticAMD"`.
  - `model-id: "QEMU TCG CPU version 2.5+"`.
  - Many advanced features disabled (`false`), including most AVX-512/AMX/security-control flags.
- `migratable=false` in `libvirt-4` produces effectively the same expanded `props` set as `libvirt-3` in this fixture.
- `query-machines` includes many versioned `pc-i440fx-*` and `pc-q35-*` machine types with `deprecated` markers.
- Default machine in this sample: `pc-i440fx-9.2` (`is-default: true`, alias `pc`); `pc-q35-9.2` has alias `q35`.

### Dependencies
- Depends on QEMU QMP schema/commands: `query-cpu-definitions`, `query-cpu-model-expansion`, `query-machines`.
- Consumed by libvirt test code that parses `.replies` fixtures to derive host/guest capability behavior.
- Tied to machine type catalogs and CPU model catalogs shipped by the tested QEMU build.

### Integration role
- Provides deterministic input for libvirt capability parsing/regression tests.
- Validates handling of:
  - CPU model aliases/version families.
  - Feature availability matrices.
  - Machine-type deprecation and default selection logic.
- Helps ensure libvirt’s computed domain capabilities remain stable across QEMU updates.

### Risks
- High churn surface: CPU feature lists and machine catalogs change across QEMU releases; fixture drift can break tests.
- Alias/version chains are long and easy to mis-handle in parser logic.
- Identical `libvirt-3` vs `libvirt-4` expansion here may hide migratability-delta bugs if tests assume meaningful difference.
- Default machine assumptions (`pc-i440fx-9.2`) can become stale when QEMU default advances.

### Study notes
- Treat this as a snapshot-driven contract, not semantic truth for all hosts.
- The `unavailable-features` lists are central for compatibility/migration checks; compare by model generation (`v1/v2/...`) to understand policy evolution.
- Machine metadata (`cpu-max`, `numa-mem-supported`, `deprecated`, aliases) is key for domain XML defaults and compatibility modes.
- Since this is the final chunk, cross-read earlier chunks for the opening commands and AMD SEV-specific probes to complete end-to-end understanding.
