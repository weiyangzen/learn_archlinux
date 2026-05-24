# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies/chunk-3b82173edfd2-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies/chunk-3b82173edfd2-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies/chunk-3b82173edfd2-00003-of-00004_research.md` |
| 4 | 786432-890906 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies/chunk-3b82173edfd2-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3b82173edfd2-00001-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies` (chunk `0-262144`)

### Purpose
Captured QMP conversation fixture for libvirt capability detection tests against **QEMU 10.0.0**, target **x86_64**, with AMD SEV-related support in scope.  
This chunk shows startup probing (`qmp_capabilities`, `query-version`, `query-target`) and a very large `query-qmp-schema` response.

### Important symbols / configuration in this chunk
- Version/target identity:
  - `qemu.major=10`, `minor=0`, `micro=0`
  - `package="v10.0.0"`
  - `arch="x86_64"`
- Capability surface is represented via QMP schema entries (`meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`).
- Security/TEE-relevant commands/types present:
  - `query-sev`, `query-sev-capabilities`, `query-sev-launch-measure`
  - `sev-inject-launch-secret`, `query-sev-attestation-report`
  - `query-sgx`, `query-sgx-capabilities`
  - `object-add` variants include `sev-guest` and `sev-snp-guest`
- Schema includes `features` flags such as `deprecated`, `unstable`, and command attributes like `allow-oob`.
- Heavy use of numeric type indirection (`"arg-type": "253"`, `"ret-type": "250"`, etc.) linking commands/events to later object/enum definitions.

### Dependencies
- Depends on QMP schema shape and naming conventions used by QEMU.
- Consumed by libvirt test code that parses these canned replies to derive capability flags.
- Implicitly tied to the `qemucapabilitiesdata` test framework and expected parser behavior for command/event/type metadata.

### Integration role
- Acts as a golden input for regression tests of libvirt’s QEMU capability probing logic.
- Validates that libvirt maps available QMP commands/types/features to internal capabilities for this specific QEMU+arch profile (notably SEV/SNP-related paths).

### Risks / caveats
- Fixture drift risk: QEMU schema changes can break tests even if runtime behavior is acceptable.
- Numeric type IDs are dense and fragile for manual review; easy to misread cross-references.
- `deprecated`/`unstable` features are present; tests must avoid treating them as stable guarantees.
- This is a **partial chunk** and ends mid-schema (truncated near migration capability enum), so conclusions must exclude unseen tail content.

### Study notes
- Read this fixture as a probe transcript, not as executable config.
- Best review order:
  1. Handshake/version/arch lines.
  2. Command list for feature presence.
  3. Type definitions for argument/return semantics.
- For SEV-focused analysis, prioritize type chain around:
  - `query-sev*` command entries
  - object `250/252/253/255` structures
  - `object-add` QOM variants containing `sev-guest` and `sev-snp-guest`.

### Chunk 2: `chunk-3b82173edfd2-00002-of-00004`

### CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies` (chunk 2/4)

**Purpose**
- This chunk is a recorded QMP reply fixture used by libvirt capability-probing tests for a QEMU 10.0.0 `x86_64` + AMD SEV environment.
- It captures mid-stream capability surfaces: QAPI schema fragments, accelerator presence, QOM type inventory, and per-device property maps.

**Important symbols / configuration surfaced**
- Large QAPI schema segment (`meta-type`: `enum`, `object`, `array`, `alternate`) with numeric type IDs (`437`…`802`) including:
  - Migration and block job control enums/objects.
  - Confidential guest types (`sev-guest`, `sev-snp-guest`) and related policy/state structs.
  - Memory backend schemas (`memory-backend-file`, `memfd`, `ram`, `shm`) and NUMA/HMAT/topology objects.
  - Chardev/network/audio/input/storage schema families.
- `query-kvm` reply shows `enabled: true`, `present: true` (KVM available and active).
- `qom-list-types` returns a very broad x86_64 device/type set, including `sev-guest`, `sev-snp-guest`, `iommufd`, `vfio-*`, many machine types (`pc-q35-*`, `pc-i440fx-*`), and virtio/vhost variants.
- `device-list-properties` snapshots for:
  - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci` with extensive tunables (legacy/modern toggles, packed rings, iommu, queue sizing, iothread mappings, offloads).
  - `vfio-pci` (partial in this chunk), including migration/debug toggles.
- Negative probes:
  - `virtio-net-ccw` and `virtio-scsi-ccw` return `DeviceNotFound` (expected for non-s390x context).

**Dependencies**
- Depends on QEMU QMP command behavior and schema stability (`query-qmp-schema`-style structures, `qom-list-types`, `device-list-properties`, `query-kvm`).
- Consumed by libvirt’s qemu capability parser and test harness under `tests/qemucapabilitiesdata`.

**Integration role in repository**
- Acts as a golden transcript for regression-testing how libvirt interprets QEMU 10.0.0 capabilities on this platform/profile.
- Validates both positive detection (KVM, SEV/SNP-related types, virtio/vfio properties) and architecture-specific absence (ccw devices).

**Risks / fragility**
- Numeric schema type IDs are opaque and can shift across QEMU builds, making fixtures sensitive to upstream schema churn.
- Presence of `unstable`/`deprecated` feature flags in schema means capability semantics may change without strict compatibility.
- Very large `qom-list-types` responses are prone to ordering/content drift between builds/configurations.
- Device property defaults (especially `x-*` internal/debug properties) can change and trigger test diffs.

**Study notes**
- Correlate this chunk with adjacent chunks to recover full command/reply boundaries (especially start/end of schema dump and full `vfio-pci` property list).
- When analyzing parser behavior, prioritize: SEV/SNP object detection, virtio feature toggle mapping, and handling of expected `DeviceNotFound` errors.
- Treat `x-*` properties as implementation detail unless tests explicitly require them.

### Chunk 3: `chunk-3b82173edfd2-00003-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies` (chunk `3b82173edfd2-00003-of-00004`)

- **Purpose**
  - Captured QMP/QOM reply fixture for libvirt capability probing against a QEMU `10.0.0` x86_64 environment with AMD SEV context.
  - This chunk is a mid-file slice focused on device/property discovery plus machine/CPU/security capability introspection.

- **Important symbols/configuration in this chunk**
  - Sequential probe IDs `libvirt-12` through `libvirt-51`.
  - `device-list-properties` for many devices: storage (`scsi-hd`, `ide-hd`, `usb-storage`), graphics (`VGA`, `qxl`, `virtio-gpu-*`), platform/chipset (`PIIX4_PM`, `ICH9-LPC`, `mch`, `pcie-root-port`), memory/IOMMU (`nvdimm`, `virtio-mem-pci`, `intel-iommu`, `amd-iommu`, `virtio-iommu-pci`), balloon (`virtio-balloon-*`), passthrough (`vfio`-style fields, `iommufd`).
  - `qom-list-properties` for memory backends (`memory-backend-file`, `memory-backend-memfd`) and machine classes (`none-machine`, `generic-pc-machine`).
  - `query-machines` shows broad compatibility matrix; defaults include `pc-i440fx-10.0` alias `pc` and `pc-q35-10.0` alias `q35`.
  - `query-cpu-definitions` lists many static/migration-safe CPU models and aliases.
  - `query-sev-capabilities` returns SEV data (`cbitpos`, `reduced-phys-bits`, cert-chain/PDH/CPU ID blobs).
  - `query-sgx-capabilities` returns expected error (`/dev/sgx_vepc` missing).
  - `query-cpu-model-expansion` for `host` (static/full) reveals host-derived AMD EPYC feature map and Hyper-V/KVM toggles.

- **Dependencies and coupling**
  - Depends on QEMU QMP schema stability (device names, property names/types, default values).
  - Consumed by libvirt test logic that parses these replies to derive capability flags and feature gates.
  - Strongly tied to host/arch conditions (x86_64, AMD EPYC, SEV-enabled host, SGX absent).

- **Integration role**
  - Acts as golden input for regression tests validating libvirt’s capability detection and XML/QEMU translation decisions.
  - Presence/absence/error patterns (for example `DeviceNotFound` and SGX error) are likely intentional assertions, not failures.

- **Risks**
  - High fixture brittleness: upstream QEMU property churn can break tests without functional regressions.
  - Environment leakage risk: host-specific CPU feature expansions and SEV cert blobs reduce portability.
  - Large embedded binary-like strings (SEV cert chain) increase diff noise and review difficulty.
  - Minor data-quality artifacts exist (for example typo `"Enale"` in a property description), so tests should avoid relying on prose text.

- **Study notes**
  - Treat IDs as probe timeline; useful for mapping which query populates which libvirt capability bucket.
  - Compare with adjacent chunks to see full request/reply pairing and any pre/post setup context.
  - For maintenance, prioritize assertions on stable structural facts (property existence/type) over volatile defaults.

### Chunk 4: `chunk-3b82173edfd2-00004-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies` (chunk `3b82173edfd2-00004-of-00004`)

- **Purpose:** Test fixture capturing QMP request/response transcripts for libvirt capability probing against QEMU `10.0.0` on `x86_64` with AMD/SEV-oriented host context. This chunk focuses on CPU capabilities, CPU model catalogs, model expansion, and machine type inventory.
- **Key symbols/config:** Uses QMP commands `qmp_capabilities`, `query-cpu-definitions`, `query-cpu-model-expansion`, and `query-machines`; responses are keyed by ids like `libvirt-1..5`.
- **CPU feature surface:** Shows dense `props` maps with booleans/ints/strings (e.g., `vendor: AuthenticAMD`, `model-id`, `arch-capabilities`, `ibpb`, `ibrs`, `hv-*`, `kvm-*`, `vmx-*`, `svm`, AVX/AVX512/AMX flags). Many Intel `vmx-*` flags are `false`, consistent with AMD-host modeling.
- **Model catalog semantics:** `query-cpu-definitions` includes many versioned models (`*-v1/v2/...`), alias models (`alias-of`), `migration-safe` flags, `deprecated` flags, and explicit `unavailable-features` lists used by libvirt for compatibility filtering.
- **Expansion behavior noted in chunk:** `query-cpu-model-expansion` for `max` and for `max` with `props.migratable=false` both return `name: "base"` with effectively identical `props` in this captured environment.
- **Machine-type inventory:** `query-machines` enumerates `pc-i440fx-*`, `pc-q35-*`, `microvm`, `isapc`, `none`, with per-machine fields like `hotpluggable-cpus`, `numa-mem-supported`, `acpi`, `cpu-max`, `deprecated`, aliases (`pc`, `q35`), and default marker (`pc-i440fx-10.0`).
- **Dependencies/integration role:** This data feeds libvirt’s QEMU capability parser/regression tests, validating stable interpretation of CPU feature bits, model aliases/versioning, migration-safety metadata, and machine compatibility matrix for domain XML generation and admission checks.
- **Risks:** Highly version-sensitive fixture; upstream QEMU changes in feature names/defaults/order, model aliasing, or machine deprecations can break tests. Mixed naming variants (e.g., hyphen/underscore forms) and very large response payloads increase parser edge-case risk.
- **Study notes:** Compare this chunk with earlier chunks for full host probe context; verify whether `migratable=false` is expected to be a no-op here; pay special attention to deprecated machine handling and `cpu-max` jumps (`255/288/1024/4096`) when reasoning about libvirt scheduling/placement constraints.
