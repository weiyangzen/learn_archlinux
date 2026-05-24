# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies/chunk-9c475ddddeea-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies/chunk-9c475ddddeea-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies/chunk-9c475ddddeea-00003-of-00004_research.md` |
| 4 | 786432-957803 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies/chunk-9c475ddddeea-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9c475ddddeea-00001-of-00004`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies` (chunk `00001/00004`, bytes `0-262144`)

**Purpose**
- Captured QMP conversation fixture for libvirt capability probing against **QEMU 11.0.0** on **x86_64**.
- Early handshake (`qmp_capabilities`) plus a very large `query-qmp-schema` dump used to validate libvirt’s capability parser and feature gating logic.

**Important symbols / configuration in this chunk**
- Session bootstrap:
  - `query-version` => `major:11, minor:0, micro:0`, `package:"v11.0.0"`.
  - `query-target` => `arch:"x86_64"`.
- Core schema mechanism:
  - `query-qmp-schema` returns mixed `meta-type` entries: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Type references are numeric/indirect (`arg-type: "62"`, `ret-type: "182"`), so semantic meaning comes from later object/enum definitions.
- Feature markers present in schema entries:
  - `features: ["unstable"]`, `["deprecated"]`, `["allow-write-only-overlay"]`, `["json-cli"]`, `["json-cli-hotplug"]`, etc.
- Broad command families represented (partial list from this chunk):
  - Block layer (`blockdev-*`, `block-job-*`, dirty bitmaps, exports)
  - Migration (`migrate*`, capabilities/parameters, dirty-rate controls)
  - Device/QOM (`device_add/del`, `qom-*`, `object-add/del`)
  - CPU/memory/machine queries
  - Netdev/chardev/display (VNC/SPICE)
  - Security/attestation (`sev*`, `sgx*`)
  - Newer subsystems (`cxl-*`, `vfio migration`, virtio debug `x-query-*`)

**Dependencies**
- Depends on QEMU QMP schema shape and naming for v11.0.0 x86_64.
- Consumed by libvirt test code that parses recorded replies (not shown in this chunk).
- Implicit dependency on stable interpretation of `features` annotations and enum/object definitions.

**Integration role**
- Acts as a golden input for regression tests in `qemucapabilitiesdata`.
- Lets libvirt validate:
  - command/event availability detection,
  - deprecation/unstable filtering,
  - type resolution across nested schema objects.

**Risks / fragility**
- Highly version- and arch-specific; schema churn in QEMU can invalidate expectations.
- Numeric type IDs are opaque and easy to mis-handle if parser assumptions drift.
- Presence of many `unstable`/`deprecated` APIs increases maintenance burden.
- This chunk is truncated mid-schema (ends inside enum `425`), so full type graph validation requires chunks `00002-00004`.

**Study notes**
- For analysis, first map command names -> feature flags -> type definitions.
- Track deprecated vs replacement APIs (`drive-backup` vs `blockdev-backup`, old `block-job-*` vs job APIs).
- In follow-up chunks, complete enum/object closures and confirm whether any command availability differs from prior capability snapshots.

### Chunk 2: `chunk-9c475ddddeea-00002-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies` (chunk `00002/00004`)

**Purpose**
- Captures a large QMP capability/introspection snapshot used by libvirt tests to emulate/verify behavior against QEMU 11.0.0 on `x86_64`.
- This chunk is mostly schema metadata (`meta-type` enums/objects/alternates with numeric type IDs) plus concrete probe replies (`query-accelerators`, `qom-list-types`, and `device-list-properties`).

**Important symbols / configuration observed**
- Extensive QAPI schema fragments: migration states/features, memory backends, TLS/auth objects, block format/encryption models, char device backends, audio backend options, input event encodings, NUMA/HMAT/topology objects, and crypto enums.
- Frequent feature markers:
- `features: ["unstable"]` for experimental fields (`x-*` style and selected migration knobs).
- `features: ["deprecated"]` for legacy compatibility fields.
- Accelerator probe reply shows `enabled: "kvm"` with present accelerators `kvm`, `mshv`, `qtest`, `tcg`.
- `qom-list-types` includes machine types (`pc-i440fx-*`, `pc-q35-*`, `microvm`, `nitro-machine`), many CPU model variants (Intel/AMD generations), and broad device classes (virtio/vhost/vfio/xen/cxl/tpm/audio/etc.).
- `device-list-properties` for `virtio-blk-pci` shows many transport/feature toggles and defaults (`disable-legacy=auto`, queue/vector sizing, discard/write-zeroes, iothread mappings, error policies, PCIe `x-*` knobs).

**Dependencies**
- Depends on QEMU QMP/QAPI stability for the tested version; numeric type IDs and enum memberships reflect exact upstream schema at capture time.
- Consumed by libvirt test code that parses replay files and derives capability support from command/reply sequences.
- Implicit dependency on host build options, since `qom-list-types`/device property availability can vary by configured QEMU features.

**Integration role in libvirt tests**
- Acts as a golden input for qemu capability detection logic without launching real VMs during unit/regression tests.
- Validates libvirt handling of:
- Accelerator detection.
- Device/property probing for virtio and PCI features.
- Feature gating for unstable/deprecated QMP members.
- Ensures compatibility logic tracks high-cardinality CPU model catalogs and object type trees.

**Risks / maintenance concerns**
- Very high churn surface: upstream QEMU adds/removes enum values, properties, and types frequently; stale snapshots can cause false regressions.
- Numeric type names (`"472"`, `"599"`, etc.) are opaque and brittle for human review; semantic meaning requires cross-referencing surrounding schema entries.
- Presence of unstable/deprecated fields increases parsing fragility if code assumes permanence.
- Chunk is truncated (`virtio-net-pci` property list cut at `ctrl_vla...`), so conclusions here are partial.

**Study notes**
- Map this chunk to libvirt capability parser paths for:
- QAPI introspection handling.
- `query-accelerators` parsing.
- `qom-list-types` and `device-list-properties` normalization.
- Compare with adjacent chunks to reconstruct full command sequence boundaries and ensure no missed command/reply pairs.
- Pay special attention to how libvirt treats `x-*` properties and `features: ["unstable"]`/`["deprecated"]` markers in generated capabilities.

### Chunk 3: `chunk-9c475ddddeea-00003-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies` (chunk `00003/00004`)

**Purpose**
- Captures recorded QMP replies for a QEMU 11.0.0 x86_64 capability probe run used by libvirt tests.
- This chunk is mostly mid/late probe data: device property introspection, machine/cpu inventory, CLI option surface, and host CPU expansion.

**Important symbols/configuration seen**
- Request/response IDs: sequential `libvirt-8` through `libvirt-50`, mapping specific probe commands to expected replies.
- Heavy `device-list-properties` coverage for:
  - Virtio families (`virtio-net-*`, `virtio-scsi-pci`, `virtio-gpu-pci/device`, `virtio-balloon-pci/device`, `virtio-mem-pci`, `virtio-iommu-pci`)
  - Passthrough/host devices (`vfio-pci`, `usb-host`, `usb-redir`, `usb-storage`)
  - Storage (`scsi-hd`, `ide-hd`, `scsi-block`, `scsi-generic`)
  - Chipset/platform (`PIIX4_PM`, `ICH9-LPC`, `mch`, `pcie-root-port`, `intel-iommu`, `amd-iommu`)
- Architecture-negative capability checks:
  - `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw` return `DeviceNotFound` (expected on x86_64).
- `query-machines` snapshot:
  - `pc-i440fx-11.0` is default (`alias: "pc"`), `pc-q35-11.0` available (`alias: "q35"`), many older machine types marked deprecated.
- `query-cpu-definitions`:
  - Large x86 CPU model catalog with versioned aliases and `unavailable-features`; `host`/`max` not migration-safe, many static models migration-safe.
- `query-command-line-options`:
  - Enumerates option schemas (notably `machine`, `spice`, `drive`, `chardev`, etc.) and accepted parameter names/types.
- Security capability probes:
  - `query-sev-capabilities` fails: `SEV is not enabled in KVM`.
  - `query-sgx-capabilities` fails: missing `/dev/sgx_vepc`.
- `query-cpu-model-expansion` for `host`:
  - Expands to `base` with extensive feature map; identifies host vendor/model (`AuthenticAMD`, Ryzen 9 9950X in this capture).

**Dependencies**
- Depends on QEMU QMP schema and runtime host state (kernel/KVM config, SGX device node availability, CPU flags).
- Depends on libvirt capability parsing logic that consumes these fixed replies in tests.

**Integration role in repo/tests**
- Serves as a golden fixture for regression tests validating libvirt’s QEMU capability detection and normalization for x86_64 on QEMU 11.0.0.
- Ensures libvirt behavior remains stable when interpreting:
  - device property defaults/types,
  - machine type deprecations/defaults,
  - CPU model inventory/feature availability,
  - expected error paths for unsupported features.

**Risks**
- High brittleness to QEMU drift: property names/defaults, machine lists, and CPU model sets change frequently between releases.
- Host-coupled portions (`host` CPU expansion, SEV/SGX probe errors) can mismatch if regenerated on different hardware/kernel configs.
- Very large feature maps increase maintenance overhead and make diffs noisy.
- Chunk is truncated at the end (`libvirt-50` response incomplete here), so full validation needs adjacent chunks.

**Study notes**
- Cross-check adjacent chunks for command context before `libvirt-8` and completion after truncated `libvirt-50`.
- When updating fixtures, treat expected errors (`DeviceNotFound`, SEV/SGX failures) as first-class assertions, not incidental output.
- Pay special attention to migration-related flags (`migration-safe`, `migratable`, CPU feature filtering), since they directly affect libvirt compatibility logic.

### Chunk 4: `chunk-9c475ddddeea-00004-of-00004`

## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies` (partial tail)

### Purpose
This chunk is a recorded QMP reply transcript used by libvirt tests to validate QEMU 11.0.0 x86_64 capability detection. It captures CPU model definitions/expansions and machine-type inventory.

### Important symbols / configuration captured
- QMP command-response IDs like `libvirt-1`..`libvirt-52`.
- `query-cpu-model-expansion` for:
  - `host` (full), including variants with `migratable=false` and `hv-passthrough=true`.
  - `max` (static/full), with static expansion resolving to `name: "base"` and full showing a TCG-style synthetic CPU.
- `query-cpu-definitions`:
  - Very large model catalog (Intel/AMD generations, aliases, per-model `unavailable-features`, migration-safe flags).
  - `host` model marked with `unavailable-features: ["kvm"]`.
- `query-machines`:
  - pc/q35 and i440fx versioned machine types up to `11.0`.
  - aliases: `q35 -> pc-q35-11.0`, `pc -> pc-i440fx-11.0` (default).
  - `cpu-max` differences (e.g., q35 up to 4096 vs i440fx 255).

### Dependencies and protocol surface
- Depends on QEMU QMP schema and command behavior (`qmp_capabilities`, `query-cpu-definitions`, `query-cpu-model-expansion`, `query-machines`).
- Consumed by libvirt’s qemu capabilities test parser and expected-data comparison logic.
- Encodes host/KVM/Hyper-V feature exposure conventions (e.g., `hv-*`, `kvm-*`, AMD SVM vs Intel VMX flags).

### Integration role in libvirt
- Acts as a golden fixture for regression tests: confirms libvirt correctly parses and normalizes QEMU’s advertised CPU/machine capabilities for a QEMU 11.0.0 environment.
- Helps guard CPU baseline/migration logic and machine compatibility selection against parser regressions.

### Risks / fragility
- Highly version-sensitive: CPU models/features change often across QEMU releases.
- Host-flavor sensitivity: `host` expansion includes real CPU signature (`AMD Ryzen 9 9950X`) and many feature toggles; mismatches can break strict comparisons.
- Feature alias duplication (`sse4.1`, `sse4-1`, `sse4_1`, etc.) increases normalization complexity.
- Behavior flags (`migratable`, `hv-passthrough`) materially alter exposed bits; tests can fail if semantics shift.

### Study notes
- AMD host profile is visible (`vendor: AuthenticAMD`, `svm: true`, `vmx: false`), with many modern AVX/AVX512 flags plus mitigation bits (`ibpb`, `ibrs`, `stibp`, `amd-ssbd`, etc.).
- `hv-passthrough=true` expansion enables many `hv-*` capabilities and adjusts values like spinlock/max-vps related fields.
- `max` full expansion in this transcript looks TCG-oriented (`model-id: "QEMU TCG CPU version 2.5+"`), distinct from host passthrough behavior.
- Machine inventory confirms both legacy (`i440fx`) and modern (`q35`) tracks retained in QEMU 11.0 test data.
