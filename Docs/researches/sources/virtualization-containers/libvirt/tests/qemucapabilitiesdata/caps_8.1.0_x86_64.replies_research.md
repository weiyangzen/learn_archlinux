# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies/chunk-cee6eb1df0ae-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies/chunk-cee6eb1df0ae-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies/chunk-cee6eb1df0ae-00003-of-00004_research.md` |
| 4 | 786432-826049 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies/chunk-cee6eb1df0ae-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cee6eb1df0ae-00001-of-00004`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies` (bytes 0–262144)

### Purpose
- Test fixture capturing a QMP conversation for QEMU `8.1.0` on `x86_64`.
- Starts with protocol bootstrap (`qmp_capabilities`) and then dumps capability metadata via `query-version`, `query-target`, and especially `query-qmp-schema`.

### Important symbols / configuration visible in this chunk
- QMP handshake flow:
  - request `qmp_capabilities` → empty success return.
  - `query-version` → `{ major: 8, minor: 1, micro: 0, package: "v8.1.0" }`.
  - `query-target` → `{ arch: "x86_64" }`.
- Main schema payload (`query-qmp-schema`) contains:
  - `command`/`event` entries with `arg-type`, `ret-type`, optional `features`, optional `allow-oob`.
  - Large type graph with numeric type names (`"0"`, `"1"`, …), arrays (`"[17]"`), enums, alternates, objects, tagged unions.
- Feature annotations that matter for capability logic:
  - `deprecated`, `unstable`, command feature tags (e.g., `json-cli`, `json-cli-hotplug`), and OOB support (`allow-oob`).

### Dependencies
- Depends on QEMU’s QMP schema format and naming for this exact version/arch.
- Consumed by libvirt test code that parses QMP replies to derive `qemu` capability flags (not shown in this chunk).

### Integration role
- Acts as a golden-input dataset for libvirt capability-detection tests.
- Provides version-pinned, reproducible schema data so parser behavior can be regression-tested without live QEMU.

### Risks / gotchas
- Numeric type IDs are opaque and version-specific; parser assumptions about stable numbering are risky.
- `deprecated`/`unstable` markers require careful gating in capability logic.
- Schema drift between QEMU versions can silently alter command/type presence and break expectations.
- This is only chunk `1/4`; conclusions about full schema coverage must be deferred until remaining chunks are reviewed.

### Study notes
- For understanding libvirt capability extraction, prioritize:
  - how commands/events are mapped to feature flags,
  - handling of optional fields/defaults,
  - handling of unstable/deprecated markers,
  - OOB-capable commands.
- Next step for full analysis: inspect chunks `2/4`–`4/4` and correlate with the test parser assertions.

### Chunk 2: `chunk-cee6eb1df0ae-00002-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies` (chunk `00002/00004`)

### Purpose
This chunk is a recorded QMP reply fixture used by libvirt capability parsing tests for QEMU `8.1.0` on `x86_64`. It captures introspection outputs (schema/type metadata and device/property capabilities) so tests run deterministically without a live QEMU process.

### Important symbols / configuration seen
- Large QAPI-like type catalog with numeric type IDs (`441`..`752` in this slice), including:
  - `meta-type`: `object`, `enum`, `array`, `alternate`, `builtin`.
  - capability-relevant enums: memory policy (`default|preferred|bind|interleave`), backend modes, encryption formats, block/image format options, audio/chardev/socket types, etc.
- Object/feature markers:
  - `features: ["unstable"]` on `x-*` items.
  - `features: ["deprecated"]` on some fields (`opened`, `loaded`, legacy commands).
- Executed probes and replies:
  - `query-kvm` -> `{enabled: true, present: true}`.
  - `qom-list-types` -> extensive type graph (machine types, CPU models, virtio/vhost/vfio devices, memory backends, TLS/authz/secret objects).
  - `device-list-properties` for key devices (`virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `scsi-hd`, `ide-hd`, `PIIX4_PM`, `usb-redir`, `usb-storage`, `kvm-pit`, `VGA`, `vmware-svga`, `qxl`, `virtio-gpu-pci`, `virtio-gpu-device`).
  - Missing on this arch: `virtio-net-ccw`, `virtio-scsi-ccw` -> `DeviceNotFound`.

### Dependencies
- Depends on QEMU QMP command surface and QAPI schema shape for 8.1.0.
- Consumed by libvirt test code that parses:
  - object model (`qom-list-types`),
  - per-device tunables (`device-list-properties`),
  - accelerator state (`query-kvm`).

### Integration role
- Acts as a golden snapshot for regression tests in libvirt’s qemu capability detection.
- Encodes x86_64-specific availability and defaults (for machine types, virtio/vfio/display/storage properties), which libvirt maps into internal feature flags and XML behavior.

### Risks
- High churn risk from `x-*` and `unstable` properties; snapshots can stale quickly across QEMU minor releases.
- Numeric type IDs are opaque and order-sensitive; parser assumptions tied to numbering/order can be brittle.
- Deprecated fields still present; parser must tolerate both old/new forms.
- Arch-specific negatives (`*-ccw` not found) must not be generalized to non-x86 targets.

### Study notes
- Capability modeling in this fixture is largely “presence + defaults” driven.
- Virtio devices expose many common transport toggles (`packed`, `event_idx`, `indirect_desc`, `iommu_platform`, `disable-modern/legacy`), useful for comparing libvirt feature gating logic.
- Block/storage sections include rich error-policy and geometry knobs, important for mapping XML to safe defaults.
- Display stack coverage (`VGA`, `qxl`, `virtio-gpu*`, `vmware-svga`) is broad in this chunk; good anchor for GPU capability extraction tests.

### Chunk 3: `chunk-cee6eb1df0ae-00003-of-00004`

### CHUNK Notes — `caps_8.1.0_x86_64.replies` (chunk `00003/00004`)

**Purpose**
- This chunk is a recorded QMP reply stream used by libvirt capability tests for QEMU 8.1.0 on x86_64.
- It captures how libvirt probes device properties, machine types, CPU models, CLI options, and host feature availability.

**Important symbols / configuration observed**
- Repeated `execute` / `return` pairs keyed by `"id": "libvirt-*"` (probe transaction IDs).
- `device-list-properties` for key device types: `ICH9-LPC`, `virtio-balloon-pci`, `virtio-balloon-device`, `intel-iommu`, `amd-iommu`, `pcie-root-port`, `usb-host`, `vhost-user-fs-device`, `virtio-mem-pci`, `virtio-iommu-pci`, `nvdimm`.
- Expected negative probes:
  - `virtio-balloon-ccw` → `DeviceNotFound`.
  - `scsi-block` / `scsi-generic` → “device dump was not collected”.
- `qom-list-properties` for `memory-backend-file`, `memory-backend-memfd`, `none-machine`, `generic-pc-machine`, `max-x86_64-cpu`.
- `query-machines` shows broad pc/q35 matrix; notable defaults/aliases:
  - `pc-i440fx-8.1` marked default (`alias: "pc"`).
  - `pc-q35-8.1` alias `q35`, `cpu-max: 1024`.
- `query-cpu-definitions` includes many aliases/versioned models and migration metadata (`migration-safe`, `deprecated`, `alias-of`).
- `query-command-line-options` includes rich option schemas (`machine`, `drive`, `chardev`, `vnc`, `spice`, etc.).
- `query-sev-capabilities` and `query-sgx-capabilities` return host errors (SEV device missing, SGX not enabled in KVM).
- `query-cpu-model-expansion` (`static` and `full`) resolves `host` model; `full` expansion with `hv-passthrough=true` exposes many `hv-*` and CPU feature booleans; host model string indicates AMD Ryzen 9 3900X.

**Dependencies**
- Depends on QEMU QMP/QOM schema stability for 8.1.0.
- Depends on host runtime context (KVM availability, CPU vendor/features, SGX/SEV kernel exposure), which affects returned capability sets and errors.
- Consumed by libvirt test parsers that match exact property names/types/defaults.

**Integration role**
- Acts as fixture truth data for libvirt’s capability detection logic.
- Validates feature gating and XML/domain construction decisions for devices, machine types, CPU models, and memory backends.
- Encodes both positive detections and expected failures, which are equally important for compatibility logic.

**Risks**
- Very high churn surface: tiny QEMU property/name/default changes can break fixture-based tests.
- Host-sensitive results (especially CPU expansion and security features) risk non-determinism if capture environment differs.
- Duplicate/variant naming (`sse4.1`, `sse4_1`, `sse4-1`, etc.) can cause normalization bugs.
- This chunk is partial (starts/ends mid-stream), so interpretation must avoid assumptions about earlier/later probe context.

**Study notes**
- Treat this as protocol fixture data, not hand-authored config.
- When debugging capability regressions, compare by probe family:
  1. device property diffs,
  2. machine list/default alias diffs,
  3. CPU definition/model-expansion diffs,
  4. command-line option schema diffs.
- Pay attention to ID reset (`libvirt-51` then `libvirt-1`), which suggests a new probe session or mode transition within the same fixture file.

### Chunk 4: `chunk-cee6eb1df0ae-00004-of-00004`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies` (chunk `00004/00004`)

### Purpose
This chunk captures late-stage QMP reply fixture data used by libvirt capability tests for QEMU 8.1.0 on x86_64. It records:
- CPU model listings/aliases (tail end, e.g., Broadwell variants, `486`).
- Two `query-cpu-model-expansion` replies for `max` (with and without `migratable: false`).
- A large `query-machines` reply enumerating supported machine types and metadata.

### Important symbols/configuration
- CPU model entries:
  - `name`, `typename`, `unavailable-features`, `alias-of`, `static`, `migration-safe`, `deprecated`.
  - Alias chains are explicit (e.g., `Broadwell` -> `Broadwell-v1`, `Broadwell-IBRS` -> `Broadwell-v3`).
- CPU expansion request/response:
  - Request keys: `execute`, `arguments.type=static`, `model.name=max`, optional `model.props.migratable=false`.
  - Response keys: `return.model.name=base`, very large `props` map of boolean CPU feature flags plus fields like `vendor`, `model-id`, `min-level`, `min-xlevel`.
- Machine inventory:
  - Per-machine keys: `name`, `hotpluggable-cpus`, `numa-mem-supported`, `default-cpu-type`, `acpi`, `cpu-max`, `deprecated`, `default-ram-id`, optional `alias`, `is-default`.
  - Notable entries: `pc-i440fx-8.1` (`is-default`, alias `pc`), `pc-q35-8.1` (alias `q35`, `cpu-max: 1024`), plus `microvm`, `none`, `x-remote`, `isapc`.

### Dependencies
- Depends on QEMU QMP command/reply schema (`query-cpu-model-expansion`, `query-machines`).
- Consumed by libvirt test logic that parses machine/cpu capabilities and compares against expected fixture JSON.
- Semantics depend on x86 CPU model taxonomy and QEMU machine-version naming.

### Integration role
- Acts as a golden snapshot for regression testing libvirt capability detection/parsing against a specific QEMU version/arch profile.
- Validates handling of:
  - CPU model aliases and unavailable feature sets.
  - Expanded `max` CPU feature map normalization.
  - Machine list parsing, defaults, aliases, deprecation flags, and topology limits (`cpu-max`).

### Risks
- High churn risk: upstream QEMU capability/feature/machine metadata changes can make fixture diffs noisy and break strict comparisons.
- Alias/deprecation drift can cause subtle test failures if libvirt logic assumes stable mapping.
- Large flat `props` map is easy to misread; parser bugs may hide in uncommon flags.
- `migratable: false` expansion appears identical here; tests must avoid assuming this always produces differences.

### Study notes
- Track feature families rather than individual bits first: virtualization (`vmx*`, `svm`), mitigations (`spec-ctrl`, `ibpb`, `ssbd`), SIMD (`avx*`, `avx512*`), platform (`pcid`, `x2apic`, `tsc-deadline`).
- For machine-type behavior, focus on:
  - default selection (`pc-i440fx-8.1`),
  - alias behavior (`pc`, `q35`),
  - max CPU variance (`q35-8.1` vs earlier q35/i440fx),
  - deprecated legacy versions (`1.4`/`1.5`/`1.6`/`1.7`).
