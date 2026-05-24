# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies/chunk-4df49abcdc86-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies/chunk-4df49abcdc86-00002-of-00003_research.md` |
| 3 | 524288-694220 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies/chunk-4df49abcdc86-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4df49abcdc86-00001-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies` (chunk 1/3)

**Purpose**
- Test fixture capturing a QMP session used by libvirt capability probing tests for QEMU `v8.2.0` on `aarch64`.
- Encodes deterministic request/response pairs (`qmp_capabilities`, `query-version`, `query-target`, `query-qmp-schema`) so libvirt can parse capabilities without launching a real QEMU during tests.

**Important symbols/configuration in this chunk**
- Handshake and identity:
- `query-version` returns `major=8, minor=2, micro=0`, package `v8.2.0`.
- `query-target` returns `arch: aarch64`.
- Core payload is `query-qmp-schema`:
- Large catalog of QMP `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
- Uses numeric type names (`"0"`, `"1"`, …) as internal schema IDs; commands/events reference them via `arg-type`/`ret-type`.
- Capability semantics exposed via flags:
- `features: ["deprecated"]` and `features: ["unstable"]` mark API stability.
- `allow-oob: true` appears on selected commands (`migrate-recover`, `migrate-pause`, `yank`, `query-yank`), relevant for out-of-band handling.
- Domain coverage visible in this chunk: block layer, migration, device hotplug, CPU/memory, network, VNC/display, chardev, QOM/object model, stats, CXL injection, dirty-rate controls, etc.

**Dependencies**
- Depends on QEMU’s QMP schema format and command namespace at 8.2.0.
- Consumed by libvirt test code that parses `.replies` fixtures (likely qemu capability detection/parsing logic).
- Implicit dependency on stable ordering/content of schema entries for test expectations.

**Integration role**
- Serves as golden input for regression tests: verifies libvirt maps QMP schema into internal capability flags and behavior gates for `aarch64`.
- Helps ensure architecture/version-specific behavior is preserved across parser changes.

**Risks**
- High churn surface: QMP schema changes between QEMU versions can invalidate fixture-based assertions.
- Numeric type IDs are opaque and order-sensitive; parser bugs can hide if tests overfit to specific ID positions.
- `deprecated`/`unstable` features can cause fragile assumptions if treated as hard capabilities.
- This is partial data (`chunk 1/3`): conclusions about full capability set are incomplete until remaining chunks are reviewed.

**Study notes**
- Treat this file as protocol evidence, not hand-authored logic.
- When comparing versions, focus on:
- Added/removed commands/events.
- Feature-tag changes (`deprecated`, `unstable`).
- Argument/return type shape changes for migration/block/hotplug paths most likely to affect libvirt behavior.

### Chunk 2: `chunk-4df49abcdc86-00002-of-00003`

### CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies` (bytes 262144–524288)

**Purpose**
- This chunk is a mid-file slice of a libvirt QEMU capability fixture (`.replies`) for QEMU 8.2 on `aarch64`.
- It records raw QMP command/response transcripts used by libvirt tests to validate capability detection and feature gating.

**Important symbols/configuration observed**
- Large `query-qmp-schema` payload section with many numbered schema types (`458`–`774`), including:
  - `meta-type`: `object`, `enum`, `array`, `alternate`, `builtin`.
  - Feature flags like `deprecated` and `unstable` on fields/options.
  - High-impact enums: architecture list (`493`), NUMA policy (`495`), chardev backend types (`605`), block format/encryption families (`691`/`702`/`706`/`717`/`720`), audio backend/options (`522`+), virtqueue/virtio-related config.
- `query-kvm` returns `enabled: true`, `present: true`.
- `qom-list-types` returns a very large object model inventory (machines, devices, backends), including `virt-8.2-machine`.
- `device-list-properties` responses present detailed property matrices for:
  - `virtio-blk-pci`
  - `virtio-net-pci`
  - `virtio-scsi-pci`
- `device-list-properties` for `virtio-net-ccw` and `virtio-scsi-ccw` returns `DeviceNotFound` (expected for this target profile).

**Dependencies / integration role**
- Depends on QEMU QMP introspection commands (`query-qmp-schema`, `qom-list-types`, `device-list-properties`, `query-kvm`).
- Consumed by libvirt test code that parses these replies to set capability bits and validate per-arch device/property availability.

**Risks**
- Numbered schema type IDs are dense and hard to diff manually; brittle for human review.
- Capability expectations can shift with QEMU build options (compiled devices/backends change `qom-list-types` and property availability).
- `deprecated`/`unstable` fields may cause false assumptions if tests treat them as stable.
- This is a partial chunk; some referenced types/contexts are outside this slice.

**Study notes**
- Treat this file as canonical snapshot data, not normative API docs.
- For analysis, focus on semantic signals: enum values, property names/defaults, and error classes.
- Cross-chunk stitching should map numbered type IDs to full schema coverage before deriving conclusions.

### Chunk 3: `chunk-4df49abcdc86-00003-of-00003`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies` (chunk `00003/00003`)

### Purpose
This tail chunk is a captured QMP reply fixture for libvirt capability detection tests on QEMU `8.2.0` for `aarch64`. It encodes what features/devices/properties libvirt should “see” during probing.

### Important symbols/configuration in this chunk
- Heavy use of `device-list-properties` for ARM-relevant devices:
  - Storage/USB/graphics/virtio: `scsi-hd`, `ide-hd`, `usb-redir`, `usb-storage`, `usb-host`, `VGA`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `vhost-user-fs-device`, `pcie-root-port`, `nvdimm`.
- Expected missing-device errors (`DeviceNotFound`) for unsupported tuples:
  - e.g. `PIIX4_PM`, `kvm-pit`, `ICH9-LPC`, `virtio-balloon-ccw`, and explicitly uncollected tuples (`scsi-block`, `scsi-generic`).
- QOM property discovery for:
  - `memory-backend-file`, `memory-backend-memfd`, `max-arm-cpu`, `virt-8.2-machine`, `none-machine`.
- Platform-level capability queries:
  - `query-machines` (large ARM board list; `virt-8.2` has alias `virt`).
  - `query-cpu-definitions` and `query-cpu-model-expansion` (`host`, `max`).
  - `query-gic-capabilities` (GICv3 kernel-backed + emulated, GICv2 emulated only).
  - `query-command-line-options` with broad option surfaces (`machine`, `drive`, `chardev`, etc.).
- Notable compatibility signal:
  - `query-cpu-model-expansion` with `hv-passthrough` fails as unexpected parameter (important negative capability).

### Dependencies and integration role
- Depends on QEMU QMP schema/behavior for 8.2 ARM.
- Consumed by libvirt test code under `qemucapabilitiesdata` to verify:
  - Feature gating,
  - Device/property parsing,
  - Handling of absent devices and unsupported params.
- Acts as a regression lockfile: libvirt parser changes are validated against this snapshot.

### Risks / fragility
- Very sensitive to QEMU minor changes (property defaults, added/removed fields, option help text).
- Large number of `x-` internal/experimental properties (`x-*`) can churn and cause fixture drift.
- Negative-path expectations (`DeviceNotFound`, unexpected parameter) are essential; accidental normalization could hide real regressions.
- Chunk shows repeated early-sequence probes near end (`libvirt-1..4`), which may indicate multi-pass capture; parsers/tests must tolerate ordering/repetition as captured.

### Study notes
- Treat this as architecture-specific (`aarch64`) behavior, not generic across x86/s390x.
- Cross-check earlier chunks for full probe order and any setup context for repeated IDs.
- Pay attention to machine-type evolution (`virt-2.x` … `virt-8.2`) and defaults (`acpi`, `numa-mem-supported`, `cpu-max`) when reasoning about libvirt capability decisions.
