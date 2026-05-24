# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies/chunk-947ea541ef7e-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies/chunk-947ea541ef7e-00002-of-00003_research.md` |
| 3 | 524288-755008 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies/chunk-947ea541ef7e-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-947ea541ef7e-00001-of-00003`

## CHUNK Notes: [`caps_11.0.0_aarch64.replies`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies)

### Purpose
This chunk is a captured QMP conversation fixture used by libvirt tests for QEMU capability detection on `aarch64`, specifically QEMU `11.0.0` (`package: v11.0.0`).  
It includes:
1. QMP handshake (`qmp_capabilities`)
2. Version/target probes (`query-version`, `query-target`)
3. A very large `query-qmp-schema` response (commands/events/types)

### Important Symbols / Configuration
- Version identity:
  - `qemu.major=11`, `minor=0`, `micro=0`
  - `arch="aarch64"`
- Schema structure:
  - Top-level command/event entries with `name`, `meta-type`, `arg-type`, `ret-type`
  - Type graph includes builtins (`str`, `int`, `bool`, `any`) plus many numeric type IDs (`"0"`, `"1"`, …)
- Feature annotations to track:
  - `"deprecated"` (e.g., some block job and NBD commands)
  - `"unstable"` (many `x-*` commands/features)
  - Command flags like `allow-oob`, and features like `json-cli`, `json-cli-hotplug`
- Capability-heavy domains visible in this chunk:
  - Block layer (`blockdev-*`, snapshot/backup/mirror/bitmap)
  - Migration (`migrate*`, `query-migrate*`, dirty-rate controls)
  - Device/QOM/object management (`device_add`, `object-add`, `qom-*`)
  - Network/display/input/TPM/SEV/SGX/CXL/virtio debug query families

### Dependencies
- Depends on QEMU’s QMP schema output format and naming.
- Consumed by libvirt test logic that parses replies under `tests/qemucapabilitiesdata`.
- Implicit dependency on deterministic fixture content (ordering and exact fields matter for tests).

### Integration Role
Acts as a golden test dataset for validating libvirt’s understanding of QEMU 11.0.0 capabilities on `aarch64`.  
When libvirt capability parsing changes, this fixture helps catch regressions in:
- Feature detection
- Command availability handling
- Deprecated/unstable feature treatment

### Risks
- Fixture staleness vs upstream QEMU schema changes can cause false test failures or missed new capabilities.
- Numeric type IDs are dense/opaque; parser assumptions on ID mapping or ordering can be brittle.
- Presence of unstable/deprecated features requires careful filtering logic in tests.
- This is only chunk `1/3`; conclusions about full schema coverage should be deferred until remaining chunks are reviewed.

### Study Notes
- Prioritize tracing how libvirt maps:
  - `query-version` + `query-target` identity
  - `query-qmp-schema` entries into internal capability flags
- Pay attention to architecture-relevant commands (`query-gic-capabilities`, `aarch64` branches in typed unions).
- In later chunks, verify schema completion and look for:
  - Tail of enum/type definitions
  - Any machine-type or accelerator-specific details not present yet.

### Chunk 2: `chunk-947ea541ef7e-00002-of-00003`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies` (CHUNK `chunk-947ea541ef7e-00002-of-00003`)

**Purpose**
- Mid-file capture of QMP reply fixtures for libvirt capability probing against QEMU `11.0.0` on `aarch64`.
- Primarily includes a large `query-qmp-schema` type table, plus replies for `query-accelerators` and the start of `qom-list-types`.

**Important symbols / configuration in this chunk**
- **Schema type graph (numeric IDs `431`..`817`)**: dense set of QAPI enums/objects/alternates used by libvirt’s parser.
- **Migration-related schema**:
  - State enum (`442`), stats objects (`443`..`445`), migration capabilities enum (`446`), multifd/compression (`447`), channels (`453`, `676`, `677`), dirty-rate and block migration action structures (`455`..`459`, `678`..`688`).
- **Object model / backend capability surface**:
  - Object-type enum (`472`) includes `iommufd`, `iothread`, memory backends, TLS creds, `secret`, `dbus-vmstate`, and unstable `x-*` entries.
- **Confidential guest / security**:
  - SEV/SEV-SNP/TDX-related objects (`508`..`510`, `547`..`550`, `589`, `592`) and crypto/keyslot/block encryption schema (`612`..`767`, `798`..`808`).
- **Memory and NUMA**:
  - Memory backend option structs (`496`..`500`), NUMA/HMAT/cache/topology structures (`523`..`529`, `707`..`711`).
- **Chardev/audio/input**:
  - Chardev backend enum (`643`) and backend config objects (`768`..`782`);
  - Audio backend enum (`553`) and per-backend params (`554`..`565`, `713`..`720`);
  - Input/key/button/touch enums (`785`, `809`..`811`).
- **`query-accelerators` result**:
  - `enabled: "kvm"`, `present: ["kvm","qtest","tcg"]`.
- **`qom-list-types` (partial, very long)**:
  - Large runtime type inventory including many ARM/aarch64 machine/device types, virt machine versions (e.g. `virt-11.0-machine`), vfio/virtio/vhost families, memory backends, and object helpers.

**Dependencies**
- Depends on QEMU build-time feature set and runtime QMP introspection commands:
  - `query-qmp-schema`
  - `query-accelerators`
  - `qom-list-types`
- Consumed by libvirt test code that parses capability fixtures under `qemucapabilitiesdata`.

**Integration role**
- Acts as a golden fixture for regression tests of libvirt’s QEMU capability detection logic on aarch64.
- Bridges raw QMP schema/type inventory to libvirt feature flags (migration modes, memory backends, confidential guest support, device/object availability).

**Risks / fragility**
- Numeric schema IDs are opaque and cross-reference many types outside this chunk (e.g., `0`, `62`), so partial analysis can miss full semantics.
- Contains **`unstable`** and **`deprecated`** feature markers; parser behavior must avoid overcommitting to unstable fields.
- `qom-list-types` is highly build/config dependent and very large; fixture drift likely when QEMU config/options change.
- Chunk is truncated mid-list, so end-state of `qom-list-types` reply is not visible here.

**Study notes**
- Best read as capability domains, not raw numeric order: migration, block, memory/NUMA, security, chardev/audio/input.
- Use `query-accelerators` + `qom-list-types` together: accelerator availability plus concrete object/type presence.
- For follow-up chunks, resolve unresolved type references and confirm any libvirt feature flags derived from `x-*` or deprecated entries.

### Chunk 3: `chunk-947ea541ef7e-00003-of-00003`

## CHUNK Notes — [caps_11.0.0_aarch64.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_aarch64.replies)

**Purpose**
- This chunk captures late-stage QMP/QOM probe replies for the `aarch64` capability fixture (`libvirt-*` request/response IDs).
- It encodes what QEMU 11.0 exposes on ARM for device properties, machine types, CPU models, memory backends, and CLI options.
- In tests, this acts as a golden input for libvirt capability parsing and feature gating.

**Important symbols/configuration surfaced**
- `device-list-properties` coverage for key devices: `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `VGA`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `usb-host`, `usb-storage`, `usb-redir`, `scsi-hd/block/generic`, `pcie-root-port`, `nvdimm`.
- Architecture-negative probes returning `DeviceNotFound`: `virtio-*-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit` (expected non-s390/x86 style absence on this target).
- `qom-list-properties` for `memory-backend-file`/`memfd` and machine objects (`virt-11.0-machine`, `none-machine`) shows tunables for NUMA policy, prealloc, memory sharing, ACPI/DT knobs, IOMMU, CXL/NVDIMM, GIC, TrustZone, MTE.
- `query-machines` reveals large ARM board matrix, with `virt-11.0` aliased as `virt`, multiple deprecated `virt-*` versions, and board-specific CPU defaults.
- `query-cpu-definitions` + `query-cpu-model-expansion` for `host` and `max` expose SVE/PAUTH/PMU feature vectors.
- `query-gic-capabilities`: emulated GICv3 (no kernel accel) and GICv2 with kernel support.
- `query-command-line-options` includes broad option metadata (`machine`, `drive`, `chardev`, `spice`, `vnc`, etc.), used for compatibility interpretation.

**Dependencies**
- Depends on QEMU QMP command schema stability and object/property names.
- Depends on ARM target build composition (which machine boards/devices are compiled in).
- Consumed by libvirt qemu capability parsing tests and downstream feature filters.

**Integration role**
- Validates that libvirt interprets ARM-specific capability surfaces correctly: virtio feature flags, memory backend support, machine selection/deprecation, CPU model expansion, and unsupported device handling.
- Helps ensure domain XML translation only enables features present in this exact QEMU/arch profile.

**Risks**
- Highly brittle to QEMU default/property churn (`x-*` debug/internal properties are especially volatile).
- Repeated command blocks (`libvirt-1..5` appear again) can hide parser assumptions about uniqueness/order.
- Partial chunk boundaries may omit context on setup/teardown and earlier probe rationale.

**Study notes**
- Treat `DeviceNotFound` entries as intentional negative capability signals, not failures.
- For libvirt mapping work, prioritize: `virtio-*` feature toggles, `vfio-pci` migration-related flags, `virt-11.0-machine` ACPI/IOMMU/GIC knobs, and CPU `host` vs `max` model deltas.
