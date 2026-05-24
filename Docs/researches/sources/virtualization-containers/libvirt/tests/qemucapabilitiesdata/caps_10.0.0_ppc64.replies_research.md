# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.replies/chunk-eff75a06eb7e-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.replies/chunk-eff75a06eb7e-00002-of-00003_research.md` |
| 3 | 524288-758242 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.replies/chunk-eff75a06eb7e-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-eff75a06eb7e-00001-of-00003`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.replies` (chunk 1/3)

### Purpose
- This is a **recorded QMP reply fixture** used by libvirt tests to emulate a QEMU 10.0.0 monitor session for `ppc64`.
- It captures early capability probing flow: `qmp_capabilities` -> `query-version` -> `query-target` -> `query-qmp-schema`.
- Main value is deterministic capability discovery without launching real QEMU during tests.

### Important symbols/configuration in this chunk
- Version/target identity:
  - `qemu.major=10`, `minor=0`, `micro=0`, `package="v10.0.0"`
  - `arch="ppc64"`
- Schema backbone:
  - Large `query-qmp-schema` response with `meta-type` entries: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Numeric type indirection (`"arg-type": "58"`, `"ret-type": "[182]"`, etc.) defines cross-linked schema graph.
- Feature annotations used by capability logic:
  - `"unstable"`, `"deprecated"`, `"allow-oob"`, `"json-cli"`, `"json-cli-hotplug"`, etc.
- Broad subsystem coverage appears in this chunk:
  - Block layer/job APIs, migration, object/QOM, device hotplug, network, VNC/display, memory/NUMA, tracing, TPM, stats, virtio debug, CXL injection commands.

### Dependencies
- Depends on QEMU QMP schema conventions and command naming/feature tagging.
- Consumed by libvirt’s qemu capability test framework (fixture reader + capability parser).
- Implicitly tied to architecture-specific QEMU build surface (`ppc64` command/type availability).

### Integration role
- Acts as a **golden input** for regression tests in `libvirt/tests/qemucapabilitiesdata`.
- Lets libvirt validate:
  - capability detection,
  - command availability gating,
  - handling of deprecated/unstable features,
  - architecture/version-specific behavior.
- Helps prevent unintended parser regressions when libvirt or QEMU schema handling changes.

### Risks / fragility
- Highly brittle to QEMU schema drift (new/removed commands, changed feature tags, reordered/generated type IDs).
- Numeric type IDs are opaque and order-sensitive; parser assumptions can silently break.
- Deprecated/unstable flags can change between QEMU releases, affecting test expectations.
- This is only chunk 1/3 and ends mid-definition, so conclusions about full schema coverage must wait for later chunks.

### Study notes
- Treat this file as protocol data, not hand-authored logic.
- For analysis, prioritize:
  - top-level command/event presence,
  - feature flags,
  - architecture/version markers,
  - key domains (block/migration/device/memory/network).
- When reviewing subsequent chunks, verify completion of type graph and any ppc64-specific machine/CPU capability details.

### Chunk 2: `chunk-eff75a06eb7e-00002-of-00003`

### CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.replies` (bytes 262144–524288)

**Purpose**
- This chunk is part of a captured QMP transcript fixture used by libvirt tests to emulate QEMU 10.0.0 capability probing on `ppc64`.
- It primarily contains:
  - A large `query-qmp-schema`-style type catalog (`meta-type` objects/enums/arrays/alternates with numeric type IDs),
  - `query-kvm` result (`enabled: true`, `present: true`),
  - `qom-list-types` output (huge class/type inventory),
  - `device-list-properties` output for `virtio-blk-pci` and start of `virtio-net-pci`.

**Important symbols / configuration surfaced in this chunk**
- Object/type capability enums include security, memory, migration, TLS, crypto, and backend objects (`memory-backend-*`, `tls-creds-*`, `secret`, `sev-*`, `s390-pv-guest`, `pef-guest`, `iothread`, `main-loop`, etc.).
- Unstable/experimental flags are explicitly present (`features: ["unstable"]`, many `x-*` fields).
- Deprecated API fields are visible (e.g., deprecated `opened`, `drive-backup`, some reconnect fields), relevant for compatibility code paths.
- Architecture and machine/type breadth confirms multi-arch schema plus strong POWER focus (many `powerpc64` CPU model variants; `pseries-*`, `powernv*` types).
- `virtio-blk-pci` properties expose many tunables libvirt typically maps/filters:
  - PCIe/transport flags (`disable-modern`, `disable-legacy`, `iommu_platform`, `ats`, `aer`, `packed`),
  - queueing/perf (`queue-size`, `num-queues`, `iothread`, `iothread-vq-mapping`),
  - block semantics (`werror`, `rerror`, `write-cache`, discard/write-zeroes limits),
  - many `x-*` internal/compat properties.

**Dependencies and integration role**
- Depends on QMP command/reply structure (`execute`/`return` with command IDs like `libvirt-4..8`).
- Consumed by libvirt’s QEMU capability parser tests to validate:
  - schema parsing,
  - object/type discovery from QOM,
  - per-device property detection and XML feature gating.
- Acts as a regression snapshot tying libvirt behavior to a specific QEMU build/profile (`10.0.0`, `ppc64`).

**Risks / fragility**
- Numeric schema type IDs (`"462"`, `"685"`, etc.) are not self-describing and can shift across QEMU versions, making parser assumptions brittle.
- Heavy use of `x-*` and `unstable` fields risks false capability inference if tests treat them as stable.
- Deprecated fields still present may mask removal regressions if not version-guarded.
- This is a partial chunk (starts/ends mid-structure), so some references/types are unresolved here and must be validated against adjacent chunks.

**Study notes**
- Treat this as fixture data, not implementation logic; focus on what libvirt extracts from it.
- When reviewing parser behavior, group fields into: stable public properties, deprecated properties, and `x-*` internal/unstable properties.
- For feature mapping checks, prioritize `query-kvm`, `qom-list-types`, and `device-list-properties` sections, since those directly drive capability flags.

### Chunk 3: `chunk-eff75a06eb7e-00003-of-00003`

### CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.replies` (chunk 3/3)

- **Purpose**
  - This chunk is a captured QMP reply transcript used as a **golden test fixture** for libvirt capability detection on **QEMU 10.0.0 / ppc64**.
  - It records what properties/commands/devices exist (and their defaults/types), plus expected `DeviceNotFound` failures.

- **Important symbols/configuration surfaced**
  - **Device property probes** via `device-list-properties` for key devices:
    - virtio: `virtio-scsi-pci`, `virtio-gpu-pci`, `virtio-gpu-device`, `virtio-balloon-pci`, `virtio-balloon-device`, `virtio-iommu-pci`
    - passthrough: `vfio-pci`
    - platform/bus: `spapr-pci-host-bridge`, `pcie-root-port`
    - storage/display/usb: `scsi-hd`, `ide-hd`, `VGA`, `usb-redir`, `usb-storage`, `usb-host`, `vhost-user-fs-device`, `nvdimm`
  - **Expected missing devices** (ppc64-relevant): `virtio-*-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`.
  - **QOM probes**: `memory-backend-file`, `memory-backend-memfd`, `pseries-10.0-machine`, `none-machine`.
  - **Machine catalog** (`query-machines`): default is `pseries-10.0` (alias `pseries`), large CPU max on pseries, many deprecated versioned machine types retained.
  - **CPU catalog** (`query-cpu-definitions`): very large PPC model list; includes modern `power10`/`power11` and legacy families.
  - **CLI schema** (`query-command-line-options`): rich option metadata (`machine`, `drive`, `chardev`, `vnc`, etc.) used by capability parsing.

- **Dependencies and integration role**
  - Depends on QEMU’s QMP/QOM schema and libvirt’s capability-probing query sequence (`libvirt-*` IDs).
  - Consumed by libvirt test code that parses replies and maps them to internal capability flags/feature gates for domain XML generation/validation.
  - Acts as regression guard for ppc64-specific behavior (device availability, property defaults/types, machine/cpu exposure).

- **Risks / gotchas in this chunk**
  - **Volatile defaults/types**: many `x-*` debug/experimental properties and migration toggles can change across QEMU updates.
  - **Intentional negative cases**: `DeviceNotFound` entries are expected; treating them as failures would break tests.
  - **Incomplete collection markers**: `scsi-block` / `scsi-generic` return a synthetic “not collected” error, which is distinct from genuine QEMU absence.
  - **Multiple probe contexts in one fixture**: repeated `query-cpu-definitions` / `query-machines` blocks show differing defaults (e.g., host vs explicit power model), implying environment/accelerator-sensitive results captured in one file.

- **Study notes**
  - Focus on **schema shape stability** (property names/types) more than raw list size.
  - Separate analysis buckets: `device-list-properties` vs `qom-list-properties` vs `query-*` catalogs.
  - For future diffs, prioritize:
    - pseries machine defaults/aliases,
    - virtio/vfio migration+iommu-related flags,
    - device-not-found expectations on ppc64,
    - CPU model name/typename mapping changes.
