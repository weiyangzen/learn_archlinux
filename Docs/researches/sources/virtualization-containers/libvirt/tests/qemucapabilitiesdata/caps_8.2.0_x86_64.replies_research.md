# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies/chunk-2d10db534bff-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies/chunk-2d10db534bff-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies/chunk-2d10db534bff-00003-of-00004_research.md` |
| 4 | 786432-838243 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies/chunk-2d10db534bff-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2d10db534bff-00001-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies` (chunk `chunk-2d10db534bff-00001-of-00004`)

**Purpose**
- Test fixture capturing a QMP session used by libvirt capability detection for QEMU `8.2.0` on `x86_64`.
- Encodes deterministic request/response pairs (`qmp_capabilities`, `query-version`, `query-target`, `query-qmp-schema`) so tests can validate parsing logic without launching real QEMU.

**Important symbols / configuration in this chunk**
- Handshake IDs (`libvirt-1`, `libvirt-2`, etc.) show expected command ordering.
- Version anchor:
  - `qemu.major=8`, `minor=2`, `micro=0`
  - `package="v8.2.0"`
  - `arch="x86_64"`
- Core payload is the large `query-qmp-schema` return:
  - `meta-type` entries: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Numeric type indirection (`"arg-type": "58"`, `"ret-type": "176"`) with later definitions.
  - Feature markers (`deprecated`, `unstable`, `allow-oob`, command feature flags like `json-cli`).
- Capability surface spans many subsystems already in this chunk: block layer, migration, netdev/chardev, device hotplug, memory/NUMA, security (`sev`, `sgx`), display (`vnc`, `spice`), tracing, stats, CXL injection, etc.

**Dependencies**
- Depends on QMP schema format stability and libvirt’s schema parser/normalizer logic.
- Depends on libvirt test harness that replays `.replies` files in `qemucapabilitiesdata`.
- Implicit dependency on architecture/version-specific QEMU command availability.

**Integration role**
- Serves as ground truth input for libvirt’s capability matrix generation for one QEMU/arch tuple.
- Helps gate regressions in how libvirt infers support, deprecations, unstable knobs, and command signatures.

**Risks / pitfalls**
- High drift risk: QMP schema changes between QEMU releases; fixture can become outdated.
- Numeric type references are brittle for manual review and easy to mismatch if regenerated incorrectly.
- `deprecated`/`unstable` features can cause false assumptions if tests treat presence as stable support.
- This is only chunk 1/4; schema is truncated here (ends mid-definition around enum `437`), so conclusions must remain partial.

**Study notes**
- Best read strategy: first map command/event names by subsystem, then resolve referenced type IDs only where libvirt capability logic actually consumes them.
- Track fields that usually affect capability gating: command presence, enum values, feature tags, and arch/version markers.
- For follow-up chunks, verify continuation of type table and whether any late definitions alter interpretation of early commands.

### Chunk 2: `chunk-2d10db534bff-00002-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies` (chunk `2d10db534bff-00002-of-00004`)

### Purpose
This chunk is a **recorded QMP transcript fixture** for libvirt capability tests against **QEMU 8.2.0 (x86_64)**.  
It captures expected introspection outputs so libvirt can parse and validate supported features deterministically in tests.

### Important symbols / configuration seen in this chunk
- Large QAPI schema segment (`meta-type` = `enum|object|array|alternate|builtin`) with numeric type IDs (`438`…`774`), including:
  - Block/job schemas (`blockdev-*`, dirty bitmaps, backup/snapshot variants).
  - Object/backend enums (`authz-*`, `memory-backend-*`, `tls-creds-*`, `rng-*`, `sev-guest`, `thread-context`, etc.).
  - Many `features: ["deprecated"]` and `features: ["unstable"]` markers.
- Capability probes and replies:
  - `query-kvm` → `{ enabled: true, present: true }`.
  - `qom-list-types` → long x86_64-centric type inventory (machines, CPU models, virtio/vhost/vfio, buses, backend objects).
  - `device-list-properties` for key devices:
    - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`
    - `vfio-pci`
    - `scsi-hd`, `ide-hd`
    - `PIIX4_PM`
    - `usb-redir`, `usb-storage`
    - `kvm-pit`
    - `VGA` (chunk ends while starting `vmware-svga`)
- Negative capability checks:
  - `virtio-net-ccw` and `virtio-scsi-ccw` return `DeviceNotFound` (expected for this target build/arch).

### Dependencies
- Depends on QEMU QMP command surface and QAPI schema shape for 8.2.0.
- Consumed by libvirt test code that parses:
  - Type availability (`qom-list-types`)
  - Property-level feature flags/defaults (`device-list-properties`)
  - KVM presence/enabled state.

### Integration role
This fixture anchors libvirt’s **qemu capability detection logic**:
- Determines which devices/properties are considered available.
- Verifies handling of arch/build-specific absence (`*-ccw` not found on this x86_64 sample).
- Validates parsing of unstable/deprecated schema annotations without runtime QEMU dependency.

### Risks
- **High churn risk**: schema IDs/order and property lists can change between QEMU releases.
- **Brittleness risk**: tests may fail on harmless upstream output reordering or renamed `x-*` experimental properties.
- **Semantics risk**: deprecated/unstable fields present in fixture may be removed later, requiring parser resilience.
- **Partial-chunk caution**: this excerpt is mid-file and ends mid-reply, so conclusions must be scoped to visible commands only.

### Study notes
- Treat this as generated protocol data, not hand-authored logic.
- For analysis, group by probe type:
  1. QAPI schema definitions
  2. global capability probes (`query-kvm`, `qom-list-types`)
  3. per-device property matrices.
- Pay attention to:
  - `default-value` behavior (libvirt feature defaults).
  - `type` hints like `OnOffAuto`, `BlockdevOnError`, `link<iothread>`, `child<...>`.
  - Expected error paths (`DeviceNotFound`) as first-class capability signals.

### Chunk 3: `chunk-2d10db534bff-00003-of-00004`

## Chunk Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies` (chunk-2d10db534bff-00003-of-00004)

### Purpose
This chunk is a QMP reply fixture segment for libvirt capability tests on QEMU 8.2.0 (x86_64). It records command/reply pairs used to validate how libvirt detects devices, machine types, CPU models, and feature flags.

### Important symbols/configuration
- Repeated `device-list-properties` probes for key devices: `qxl`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `pcie-root-port`, `usb-host`, `vhost-user-fs-device`, `intel-iommu`, `amd-iommu`, `ICH9-LPC`, `mch`, `nvdimm`.
- Rich use of `x-*` properties (internal/compat knobs), migration toggles (`migrate-extra`, `x-early-migration`, `x-migrate-msix`), and virtio transport flags (`disable-legacy`, `packed`, `event_idx`, `indirect_desc`, `iommu_platform`).
- Machine inventory from `query-machines` includes many versioned `pc-i440fx-*` and `pc-q35-*`; default is `pc-i440fx-8.2` (`alias: pc`), and `pc-q35-8.2` has `alias: q35`.
- Large `query-cpu-definitions` and `query-cpu-model-expansion` payloads capture CPU model taxonomy, aliases, migration-safe flags, and unavailable features.
- Host expansion data shows AMD host context (`model-id` contains Ryzen 9 3900X) and hypervisor-related properties (`hv-*`, `kvm-*`, `migratable`, `hv-passthrough`).

### Dependencies
- Depends on QEMU QMP schema/behavior for 8.2.0 and x86_64.
- Depends on host/KVM runtime state for some responses (e.g., SEV/SGX errors, host CPU expansion details).
- Consumed by libvirt test logic that parses capability replies and error objects.

### Integration role
- Acts as deterministic test input for libvirt’s qemu capabilities parser.
- Verifies both success and failure parsing paths via explicit errors:
  - `DeviceNotFound` for `virtio-balloon-ccw`.
  - Missing dump marker for `scsi-block`/`scsi-generic`.
  - Runtime capability failures (`query-sev-capabilities`, `query-sgx-capabilities`).
- Supports validation of machine/cpu selection behavior and migration-related feature handling.

### Risks
- Fixture brittleness: many host-sensitive fields (CPU props, unavailable-features lists) can drift across environments.
- Internal `x-*` knobs are unstable across QEMU releases; parser expectations can break on minor changes.
- Very large CPU feature lists increase risk of accidental truncation/ordering mismatches in tests.
- Chunk is partial and ends mid-structure (`EPYC-Milan-v2` entry cut), so conclusions about full file coverage are incomplete.

### Study notes
- Common virtio capability pattern repeats across `*-pci` and backend child devices; useful for mapping inheritance-like property exposure.
- Compare `query-cpu-definitions` blocks (`libvirt-45` vs later `libvirt-2`) to study how probe stage/order changes reported unavailable features.
- `query-cpu-model-expansion` (`static` vs `full`, with `migratable=false` and `hv-passthrough=true`) is key for understanding libvirt CPU baseline vs passthrough logic.

### Chunk 4: `chunk-2d10db534bff-00004-of-00004`

## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies` (chunk 4/4)

### Purpose
This tail chunk is a captured QMP conversation fixture for libvirt capability probing on QEMU 8.2 (x86_64). It records expected replies that libvirt tests use to validate CPU/model and machine-type capability parsing.

### Important symbols/configuration
- CPU definition records (continuation of `libvirt-2` reply):
  - Per-model fields: `name`, `typename`, `unavailable-features`, `alias-of`, `migration-safe`, `deprecated`, `static`.
  - Includes many versioned/aliased families (`EPYC-*`, `Dhyana*`, `Denverton*`, `Cooperlake*`, `Cascadelake-Server*`, `Broadwell*`, `486*`).
  - Pattern: unversioned names alias to `-v1` (or another explicit version); newer versions often add `xsaves`/mitigation-related feature differences.
- `query-cpu-model-expansion` (`libvirt-3` and `libvirt-4`):
  - Input model: `"max"`; second call adds `"migratable": false`.
  - Returned expanded `"base"` model has a large `props` map of CPU flags/booleans and metadata (e.g., `vendor: "AuthenticAMD"`, `model-id: "QEMU TCG CPU version 2.5+"`).
  - In this snapshot, outputs for migratable default vs `migratable=false` appear effectively identical.
- `query-machines` (`libvirt-5`):
  - Machine entries expose `name`, `hotpluggable-cpus`, `numa-mem-supported`, `default-cpu-type`, `acpi`, `cpu-max`, `deprecated`, `default-ram-id`, optional `alias`, `is-default`.
  - Default aliasing here: `pc-i440fx-8.2` is default (`alias: "pc"`), and `pc-q35-8.2` has `alias: "q35"`.
  - `cpu-max` varies significantly by machine family/version (`255`, `288`, `1024`).

### Dependencies
- Depends on QEMU QMP schema/behavior for:
  - CPU definition enumeration
  - CPU model expansion semantics
  - Machine-type inventory and defaults
- Consumed by libvirt test harness that replays/parses `.replies` fixtures.

### Integration role
- Serves as golden data for regression tests in libvirt’s QEMU capabilities pipeline.
- Anchors libvirt logic that maps QMP-reported CPU/machine capabilities into internal feature matrices and compatibility decisions.

### Risks
- Snapshot brittleness: ordering/content changes in QEMU replies can fail tests even when behavior is acceptable.
- Environment sensitivity: details like `vendor`/`model-id` and feature booleans (especially in TCG-like outputs) can drift across builds.
- Alias/default machine churn (`pc`/`q35`, deprecated flags, `cpu-max`) can cause broad downstream expectation updates.
- Near-duplicate expansion replies (`migratable` toggle) may mask intended semantic differences if future QEMU changes diverge.

### Study notes
- Cross-check earlier chunks for the beginning of `libvirt-2` and request ordering to reconstruct full probe flow.
- Compare with adjacent version fixtures (e.g., 8.1/8.3 when available) to isolate meaningful capability deltas vs noise.
- Focus review on fields libvirt likely keys on (`alias-of`, `deprecated`, `migration-safe`, machine `is-default`/`alias`, `cpu-max`).
