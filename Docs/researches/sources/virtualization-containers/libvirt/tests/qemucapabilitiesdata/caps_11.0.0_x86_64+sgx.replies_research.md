# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies/chunk-3c52ce4ed60e-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies/chunk-3c52ce4ed60e-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies/chunk-3c52ce4ed60e-00003-of-00004_research.md` |
| 4 | 786432-957953 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies/chunk-3c52ce4ed60e-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3c52ce4ed60e-00001-of-00004`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies` (bytes 0–262144)

### Purpose
- Test fixture capturing a **QMP session transcript** for `qemu-system-x86_64` version **11.0.0** (`package: v11.0.0`) with target arch `x86_64`.
- Used by libvirt capability tests to validate how libvirt parses QEMU-exposed capabilities, commands, events, and schema types without requiring a live QEMU instance.

### Important symbols / configuration in this chunk
- Initial handshake commands and replies:
  - `qmp_capabilities`
  - `query-version` → `{major: 11, minor: 0, micro: 0}`
  - `query-target` → `x86_64`
  - `query-qmp-schema` → massive schema array
- Schema structure is type-indexed (e.g., `"ret-type": "262"`, `"arg-type": "181"`) and mixes:
  - `meta-type: command | event | object | enum | array | builtin | alternate`
- Capability-relevant commands visible here include:
  - `query-sgx`, `query-sgx-capabilities` (type `262`)
  - `query-sev*` family
  - migration/block/net/device/QOM/memory/cpu query and control commands
- Feature flags embedded in schema:
  - `"unstable"` and `"deprecated"` markers (important for libvirt filtering/compat logic).
- SGX-related evidence in this chunk:
  - SGX query commands present.
  - SGX-related memory device variant appears (`"sgx-epc"` in `query-memory-devices` type variants).

### Dependencies
- Depends on QEMU QMP schema format and naming conventions for 11.0.0.
- Consumed by libvirt test code that parses `.replies` fixtures in `tests/qemucapabilitiesdata`.
- Implicit dependency on libvirt’s capability inference rules (which commands/events/types imply support bits).

### Integration role
- Acts as a **golden snapshot** for regression testing of capability detection on a specific QEMU+arch profile (`11.0.0`, `x86_64`, SGX-capable schema).
- Lets libvirt compare parser output against expected capabilities across releases.

### Risks
- **Schema drift risk**: any upstream QEMU rename/retype/order change can invalidate assumptions in parser/tests.
- **Readability/maintainability risk**: numeric type indirection (`"262"`, `"425"`, etc.) is hard to review manually.
- **Feature-state risk**: unstable/deprecated commands may be accidentally treated as stable capabilities if parser logic is loose.
- **Partial-view risk**: this chunk ends mid-schema (truncated at enum `425`), so conclusions must be limited to visible portion.

### Study notes
- For analysis, prioritize command names over numeric type IDs; IDs are schema-local wiring.
- SGX detection path should be cross-checked against:
  - presence of `query-sgx*` commands,
  - SGX-related memory device variants (`sgx-epc`),
  - returned SGX capability object shape (`sgx`, `sgx1`, `sgx2`, `flc`, `sections`).
- Build a quick command/feature extraction pass (name + feature tags) to compare fixtures across QEMU versions.

### Chunk 2: `chunk-3c52ce4ed60e-00002-of-00004`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies` (chunk `00002/00004`)

**Purpose**  
This chunk is a recorded QMP transcript used by libvirt tests to emulate a QEMU 11.0.0 x86_64 host (with SGX-related capability coverage). It feeds deterministic capability parsing in `qemucapabilities` tests without running live QEMU.

**Important symbols / configuration observed**  
- Massive `query-qmp-schema` payload (IDs/types ~`426`–`817`) defining enums, objects, alternates, variants, feature flags (`deprecated`, `unstable`, `confidential-guest-reset`), and block/network/audio/chardev/migration/confidential-guest structures.
- `query-accelerators` result:
  - `enabled: "kvm"`
  - `present: ["kvm","mshv","qtest","tcg"]`
- `qom-list-types` result includes a broad device/type inventory:
  - machine types (`pc-i440fx-*`, `pc-q35-*`, `microvm-machine`, `none-machine`, etc.)
  - CPU models (many Intel/AMD generations)
  - confidential guest objects (`sev-guest`, `sev-snp-guest`, `tdx-guest`)
  - SGX-relevant presence: `sgx-epc`
  - storage/network/virtio/vhost/tls/authz/chardev object families.
- `device-list-properties` for `virtio-blk-pci` and start of `virtio-net-pci` show property defaults and tunables (PCIe flags, modern/legacy toggles, queue settings, iothread mapping, discard/write-zeroes, error policy, etc.).

**Dependencies and integration role**  
- Depends on libvirt test harness that replays `.replies` files as fake monitor responses.  
- Closely coupled to libvirt’s QMP schema parsing and capability detection logic: accelerator support, QOM type discovery, per-device property probing, feature gating.

**Risks / maintenance concerns**  
- Very version-sensitive: QEMU schema/type/property drift can break tests if fixtures are stale.
- Numeric schema type IDs are opaque and hard to diff/review semantically.
- Truncated/partial chunk context means cross-references to earlier/later IDs are unresolved here.
- Unstable/deprecated markers require careful handling to avoid false positives in capability checks.

**Study notes**  
- Treat this file as a golden capture, not hand-authored spec.
- For understanding libvirt behavior, correlate:
  1. QMP command IDs (`libvirt-4`..`libvirt-8`)  
  2. parsed capability flags in libvirt test expectations  
  3. specific device/property probes (`virtio-blk-pci`, `virtio-net-pci`) that drive XML/QEMU command-line decisions.

### Chunk 3: `chunk-3c52ce4ed60e-00003-of-00004`

### CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies` (chunk 3/4)

**Purpose**
- This chunk is a QMP reply fixture segment used to model QEMU `11.0.0` capabilities on `x86_64` with SGX-related probing enabled.
- It captures command/response pairs (`id: libvirt-8` through partial `libvirt-50`) for device properties, machine types, CPU models, SGX/SEV queries, and command-line option schemas.

**Important symbols / configuration surfaced**
- Repeated `device-list-properties` blocks for many devices: `virtio-scsi-pci`, `vfio-pci`, `scsi-hd`, `ide-hd`, `VGA`, `qxl`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `usb-*`, `vhost-user-fs-device`, etc.
- Explicit unsupported-device signals via `DeviceNotFound` for `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw`.
- `query-machines` includes versioned `pc-i440fx-*` and `pc-q35-*`; default machine shown as `pc-i440fx-11.0` (`alias: pc`), with `q35` alias also present.
- `qom-list-properties` for `memory-backend-file`/`memory-backend-memfd` and `max-x86_64-cpu` (very large feature/property surface).
- `query-cpu-definitions` lists many CPU models, aliases, `migration-safe`, and `unavailable-features`.
- Security capability probes:
  - `query-sev-capabilities` returns error (`SEV is not enabled in KVM`).
  - `query-sgx-capabilities` returns SGX enabled with two EPC sections (node 0 and 1).
- `query-cpu-model-expansion` (`host`, static) shows a large normalized feature map (partial in this chunk).

**Dependencies and data contracts**
- Depends on stable QMP schema/type names (`OnOffAuto`, `size`, `link<...>`, `child<...>`, enum-like string domains).
- Depends on libvirt test parsers correctly interpreting:
  - per-device property defaults/types,
  - machine deprecation/default flags,
  - CPU model aliasing and unavailable feature lists,
  - capability query errors vs successful returns.

**Integration role**
- Acts as golden input for libvirt capability-detection tests, especially around:
  - device support matrix,
  - machine type enumeration,
  - CPU model compatibility/migration logic,
  - SGX/SEV feature detection behavior.

**Risks / edge cases**
- Many `x-*`/debug properties are unstable across QEMU revisions and can make fixtures brittle.
- Presence of both legacy and modern/alias feature names in CPU properties increases normalization risk.
- SGX capability response and host CPU expansion properties can diverge semantically; parser logic must handle layered capability sources carefully.
- Unsupported-device errors are architecture/machine dependent; overgeneralizing these results would be unsafe.
- Chunk is truncated mid-`libvirt-50`, so final conclusions for that expansion entry require chunk 4.

**Study notes**
- Track recurring virtio feature flags (`packed`, `in_order`, `event_idx`, `iommu_platform`, `queue_reset`) across device classes.
- Compare PCI vs non-PCI variants and explicit `DeviceNotFound` results to infer arch-specific exposure.
- For CPU work, separate:
  - model catalog (`query-cpu-definitions`),
  - property universe (`qom-list-properties max-x86_64-cpu`),
  - resolved host profile (`query-cpu-model-expansion`).

### Chunk 4: `chunk-3c52ce4ed60e-00004-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies` (chunk 4/4)

**Purpose**
- This chunk is QMP reply fixture data used by libvirt capability tests for QEMU `11.0.0` on `x86_64`.
- It captures CPU/machine capability snapshots and model-expansion behavior, including host passthrough and migratability toggles.

**Important symbols/configuration**
- QMP commands present: `qmp_capabilities`, `query-cpu-definitions`, `query-cpu-model-expansion`, `query-machines`.
- `query-cpu-model-expansion` variants shown:
  - `model=host`, `type=full`
  - `model=host` with `props: {migratable:false, hv-passthrough:true}`
  - `model=max`, `type=static` and `type=full`
- CPU feature surface is very large; includes security/mitigation flags (`spec-ctrl`, `ibpb`, `stibp`, `ssbd`, etc.), virtualization flags (`svm`, `npt`, many `vmx-*` false), and vector/ISA flags (AVX/AVX512 subsets).
- Host identity in this chunk: `vendor=AuthenticAMD`, `model-id="AMD Ryzen 9 9950X 16-Core Processor"`.

**Dependencies**
- Tied to QEMU’s QMP schema and x86 CPU model database for this version.
- Consumed by libvirt test logic that parses CPU feature maps, aliases, and machine-type metadata.

**Integration role**
- Provides deterministic “known-good” replies for libvirt’s capability detection path.
- Validates how libvirt interprets:
  - model aliases and `unavailable-features` from `query-cpu-definitions`
  - host/max expansion semantics
  - machine-type defaults/deprecation (`pc-i440fx-*`, `pc-q35-*`, aliases `pc`/`q35`, `cpu-max`).

**Risks / fragility**
- High brittleness: massive generated maps and long feature lists are easy to drift when QEMU updates.
- Ordering/ID assumptions can break tests if command/reply ordering changes.
- Feature-state deltas across expansions (for example around `invtsc` and Hyper-V flags when `hv-passthrough` is enabled) can cause subtle regression if assertions are too strict.
- Filename includes `+sgx`, but SGX-related flags are largely false in this chunk; tests must avoid over-assuming SGX availability from filename alone.

**Study notes**
- Compare `libvirt-51` vs `libvirt-52` to isolate exact effect of `hv-passthrough=true` and `migratable=false`.
- Compare `max` static/full expansions to understand which properties are synthetic/defaulted versus runtime/host-shaped.
- Treat `query-cpu-definitions` as the compatibility baseline (aliases + unavailable feature contracts) and `query-machines` as machine-policy context.
