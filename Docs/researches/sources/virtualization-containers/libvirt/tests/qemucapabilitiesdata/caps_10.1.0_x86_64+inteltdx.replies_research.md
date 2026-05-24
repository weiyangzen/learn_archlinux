# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies/chunk-9ce454d4c738-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies/chunk-9ce454d4c738-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies/chunk-9ce454d4c738-00003-of-00004_research.md` |
| 4 | 786432-900674 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies/chunk-9ce454d4c738-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9ce454d4c738-00001-of-00004`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies` (CHUNK `00001/00004`)

**Purpose**
- Captured QMP conversation fixture used by libvirt capability tests.
- Establishes a deterministic baseline for QEMU `v10.1.0` on `x86_64` (Intel TDX variant) by recording `qmp_capabilities`, `query-version`, `query-target`, and a large `query-qmp-schema` response.

**Important symbols / configuration seen in this chunk**
- Version/target identity:
  - `package: "v10.1.0"`
  - `qemu.major/minor/micro: 10.1.0`
  - `arch: "x86_64"`
- Massive QMP schema inventory:
  - `meta-type` entries for `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Feature annotations include `unstable`, `deprecated`, `allow-oob`.
- Confidential-computing-related markers visible here:
  - `qom-type` includes `tdx-guest` (object-add schema variants).
  - `GUEST_PANICKED` info alternate includes `type: "tdx"`.
  - Also includes `sev-*` and `sgx-*` queries, showing cross-technology capability surface.

**Dependencies**
- Depends on QEMU QMP protocol/schema shape for 10.1.0.
- Consumed by libvirt test machinery that parses `.replies` fixtures to infer/validate qemu capabilities.
- Indirectly tied to libvirt qemu capability probing logic and feature gating tables.

**Integration role**
- Acts as a golden input for regression tests: if libvirt capability parsing changes, this fixture verifies expected behavior for this exact QEMU/arch/security-profile combination.
- Helps ensure libvirt handles mixed stable/unstable/deprecated QMP items consistently.

**Risks / fragility**
- High churn risk: QMP schema evolves frequently; fixture can become stale across QEMU updates.
- Numeric type IDs (`"1"`, `"184"`, etc.) are dense and brittle for manual review; semantic meaning comes from cross-references.
- Presence of `unstable` and `deprecated` features can cause ambiguous expectations if parser policy changes.
- This is only chunk 1/4; conclusions about full capability coverage are incomplete until remaining chunks are read.

**Study notes**
- Treat this file as a protocol snapshot, not source logic.
- For analysis, focus on:
  - command/event presence,
  - feature tags (`unstable`/`deprecated`),
  - security-related object/enum variants (`tdx-guest`, panic info types),
  - migration/block/network capability surfaces.
- Next chunks are needed to confirm full schema tail and any additional TDX-specific indicators.

### Chunk 2: `chunk-9ce454d4c738-00002-of-00004`

### CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies` (chunk 2/4)

- **Purpose**
  - Captured QMP reply fixture used by libvirt capability tests for a QEMU 10.1.0 `x86_64` environment with Intel TDX context.
  - This chunk is mainly the middle of a large `query-qmp-schema` result (`id: libvirt-4`), followed by targeted probes (`query-kvm`, `qom-list-types`, `device-list-properties`).

- **Important symbols/configuration observed**
  - **QAPI schema type catalog**: many numbered meta-types (`enum/object/array/alternate`) defining migration, block, memory-backend, TLS, crypto, audio, PCI, input, and char device interfaces.
  - **Confidential guest objects/types present**: `tdx-guest`, `sev-guest`, `sev-snp-guest`, plus related policy/config objects.
  - **Migration/dirty tracking features**: enums/objects for postcopy, multifd, dirty bitmaps/rate, switchover, compression, throttling.
  - **`query-kvm`**: `enabled: true`, `present: true`.
  - **`qom-list-types`**: very large x86-focused type universe; includes machine versions (`pc-q35-*`, `pc-i440fx-*`), virtio variants, vfio, vhost-user, CXL, iommufd, TDX-related objects.
  - **Device property probes**
    - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`: extensive PCI/virtio feature flags and defaults (legacy/modern toggles, queue sizing, iommu flags, in-order/packed/event_idx, iothread mapping).
    - `virtio-net-ccw` and `virtio-scsi-ccw`: `DeviceNotFound` (expected on x86; ccw is s390-centric).
    - `vfio-pci`: migration/debug and PCI override controls appear (including `enable-migration`, dirty page tracking toggles, display/vGPU knobs).

- **Dependencies**
  - Depends on QEMU QMP command surface and QAPI schema stability.
  - Consumed by libvirt `qemucapabilities` test logic that parses these replies into capability bits/feature gates.
  - Tied to architecture/machine-type availability in this specific emulator build.

- **Integration role in libvirt**
  - Acts as a golden snapshot to verify libvirt correctly detects capabilities from raw QMP data.
  - Validates per-device feature extraction and architecture-specific behavior (e.g., PCI virtio present, ccw missing on x86).

- **Risks / maintenance concerns**
  - **High churn fixture**: QAPI numeric IDs and long type/property lists can change frequently between QEMU releases.
  - **Unstable/deprecated fields**: many `x-*`, `unstable`, and `deprecated` markers can break strict expectations.
  - **Default-value drift**: property default changes may silently alter capability detection behavior.
  - **Arch coupling**: relying on this data for non-x86 assumptions would be incorrect.

- **Study notes**
  - Treat numbered QAPI entries as schema graph nodes; names and cross-references matter more than numeric IDs.
  - Capability inference here is driven by three signals: schema presence, QOM type presence, and per-device property availability/defaults.
  - The `DeviceNotFound` negatives are meaningful test signals, not errors to ignore.

### Chunk 3: `chunk-9ce454d4c738-00003-of-00004`

## CHUNK Research Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies` (bytes 524288–786432)

- **Purpose**
  - This chunk is a captured QMP reply transcript used by libvirt tests to model QEMU 10.1.0 capability probing on `x86_64` with an `inteltdx`-named fixture.
  - It records expected outputs for commands like `device-list-properties`, `qom-list-properties`, `query-machines`, `query-cpu-definitions`, `query-command-line-options`, `query-sgx-capabilities`, and `query-cpu-model-expansion`.

- **Important symbols/configuration in this chunk**
  - **Device/property probes**: IDs `libvirt-13`..`libvirt-36` include storage (`scsi-hd`, `ide-hd`, `usb-storage`), chipset (`PIIX4_PM`, `ICH9-LPC`, `mch`), graphics (`VGA`, `vmware-svga`, `virtio-gpu-pci`, `virtio-gpu-device`), memory (`nvdimm`, `virtio-mem-pci`), IOMMU (`intel-iommu`, `amd-iommu`, `virtio-iommu-pci`), PCIe topology (`pcie-root-port`), balloon (`virtio-balloon-pci/device`), and fs (`vhost-user-fs-device`).
  - **Negative capability signals**: explicit `DeviceNotFound` / missing tuple errors for `virtio-balloon-ccw`, `usb-host`, `scsi-block`, `scsi-generic`.
  - **Machine inventory** (`libvirt-40`): broad `pc-i440fx-*` and `pc-q35-*` version matrix, default machine marked as `pc-i440fx-10.1`, `q35` alias on `pc-q35-10.1`.
  - **Machine/QOM property surfaces** (`libvirt-41`, `libvirt-42`): generic machine options plus PC-specific toggles (`smm`, `acpi`, `pit`, `pic`, `sata`, `vmport`, `max-ram-below-4g`, SMBIOS knobs, etc.).
  - **CPU model catalog** (`libvirt-43`): large list of named Intel/AMD generations and aliases with `migration-safe` flags and `unavailable-features`.
  - **CPU expansion snapshots** (`libvirt-47`..`50`): concrete host model property maps, including deltas when `migratable=false` and `hv-passthrough=true` (notably Hyper-V feature flags turning on).
  - **Security capability probes**: `query-sev-capabilities` returns error “SEV is not enabled in KVM”; `query-sgx-capabilities` returns SGX/SGX1/SGX2/FLC true with EPC sections across NUMA nodes.

- **Dependencies implied by the data**
  - Depends on QEMU QMP schema and runtime device registry for this build.
  - Depends on host/KVM state (e.g., SGX enabled, SEV disabled) and CPU feature exposure.
  - Consumed by libvirt capability parsing logic and its regression tests; IDs and payload shapes are part of expected fixture semantics.

- **Integration role in libvirt tests**
  - Acts as a golden input for libvirt’s QEMU capability detection pipeline.
  - Validates that libvirt correctly interprets available devices/properties, handles missing devices gracefully, maps machine types/defaults, and derives CPU/security feature support from QMP replies.
  - Supports migration/compat decisions via machine deprecation flags and CPU model `migration-safe` metadata.

- **Risks / fragility**
  - Extremely version-sensitive: any QEMU property rename/default change can break fixture-based tests.
  - Host-dependent probes in captured data (SGX sections, CPU props) may drift from other environments; replay logic must treat this as fixture truth, not universal runtime truth.
  - Duplicate/near-duplicate CPU feature aliases (`sse4.1`/`sse4-1`/`sse4_1`, etc.) increase parser edge-case risk.
  - Presence of expected error responses means tests must assert both positive and negative capability paths.

- **Study notes**
  - This chunk starts mid-object (truncated head) and later wraps from IDs `47`..`50` back to `1`..`2`, so ordering is file-chunk order, not strict chronological session order.
  - For understanding behavior, focus on transitions:
    - `query-cpu-definitions` vs `query-cpu-model-expansion` (`static` vs `full`).
    - host model with default vs `migratable=false` vs `hv-passthrough=true`.
    - capability presence vs explicit `DeviceNotFound`/`GenericError`.

### Chunk 4: `chunk-9ce454d4c738-00004-of-00004`

## CHUNK Notes — `caps_10.1.0_x86_64+inteltdx.replies` (chunk 4/4)

### Purpose
This chunk is the tail of a QMP replies fixture used by libvirt capability-parsing tests. It captures expected outputs for:
- CPU model catalog entries (name/version/alias metadata with `unavailable-features`)
- `query-cpu-model-expansion` for `max` (`static` and `full`)
- `query-machines` platform inventory for x86 machine types

### Important Symbols / Configuration
- CPU model entries consistently include: `name`, `typename`, `unavailable-features`, optional `alias-of`, `migration-safe`, `deprecated`.
- Alias/version structure is heavily exercised (examples: `Skylake-*`, `Icelake-*`, `EPYC-*`, `SapphireRapids-*`, `GraniteRapids-*`, `ClearwaterForest-*`).
- Security and migration-relevant flags appear repeatedly in unavailable sets: `spec-ctrl`, `arch-capabilities`, `ssbd`, `ibpb`, `stibp`, `xsavec`, `xsaves`, etc.
- `query-cpu-model-expansion`:
  - `type: static, model: max` returns `name: base` with a large boolean/integer `props` map.
  - `type: static` with `props.migratable=false` returns effectively the same expanded `props` in this fixture.
  - `type: full` adds non-CPUID/object fields (`phys-bits`, `socket-id`, `core-id`, Hyper-V toggles, aliases like `sse4.1`/`sse4-1`/`sse4_1`, and defaults like `migratable: true`, `check: true`).
- `query-machines` enumerates i440fx/q35 generations with `deprecated`, `cpu-max`, `default-cpu-type`, and aliases (`pc` -> `pc-i440fx-10.1`, `q35` -> `pc-q35-10.1`).

### Dependencies
- Depends on stable QMP schema/field names and QEMU’s machine/CPU model naming conventions.
- Consumed by libvirt test harness that compares parsed capability data against this fixture.

### Integration Role
- Acts as a regression oracle for libvirt’s QEMU capability detection logic.
- Validates that libvirt correctly handles:
  - CPU model alias/version chains
  - feature-availability lists
  - expansion behavior for `max`
  - machine-type default/deprecation metadata

### Risks
- High churn risk: upstream QEMU frequently changes CPU model versions, feature flags, and machine deprecation states; fixture can become stale quickly.
- Large boolean maps are brittle to small key/value drift (especially with synonym keys).
- Potential confusion risk: filename suggests `inteltdx`, but expanded `max` reports `vendor: AuthenticAMD` and TCG-like model id; this may be intentional for this test context but is easy to misread.

### Study Notes
- Compare `static` vs `full` expansion output shape to understand what libvirt should persist vs ignore.
- Track alias patterns (`*-IBRS`, `*-noTSX`, bare model names aliasing `-v1`) since they directly affect migration compatibility logic.
- Machine defaults matter for domain creation fallback behavior (`pc`/`q35` alias resolution and `cpu-max` limits).
