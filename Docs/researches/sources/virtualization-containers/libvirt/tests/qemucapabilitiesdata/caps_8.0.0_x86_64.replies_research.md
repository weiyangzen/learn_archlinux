# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies/chunk-692fcb8824b7-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies/chunk-692fcb8824b7-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies/chunk-692fcb8824b7-00003-of-00004_research.md` |
| 4 | 786432-796375 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies/chunk-692fcb8824b7-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-692fcb8824b7-00001-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies` (chunk 1/4)

### Purpose
This chunk is a recorded QMP conversation fixture for libvirt tests, targeting **QEMU 8.0.0** on **x86_64**. It captures:
- session setup (`qmp_capabilities`)
- version/target probing (`query-version`, `query-target`)
- a large `query-qmp-schema` response used for capability introspection.

### Important symbols / configuration seen
- Version identity:
  - `qemu.major=8`, `minor=0`, `micro=0`
  - `package="v8.0.0"`
  - `arch="x86_64"`
- QMP schema model:
  - entries with `meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`
  - command/event signatures via `arg-type` and `ret-type` numeric IDs (e.g., `"ret-type": "174"` for `query-version`)
- Feature markers present in schema:
  - `deprecated` (e.g., `drive-backup`, old args like `device` in some blockdev commands)
  - `unstable` (many `x-*` commands)
  - `allow-oob` on selected commands (`migrate-recover`, `migrate-pause`, `yank`, `query-yank`)
- Large capability surface visible: block layer, jobs, migration, networking, chardev, display, crypto/SEV/SGX, memory hotplug, tracing, QOM/object model, stats, etc.

### Dependencies
- Depends on QEMU QMP protocol semantics and exact schema shape for v8.0.0 x86_64.
- Consumed by libvirt’s qemu capability parsing/tests (inferred from directory and fixture format).
- Implicitly tied to JSON parser behavior and stable command/event/type naming in QMP.

### Integration role
- Acts as a deterministic offline test input so capability detection logic can run without launching real QEMU.
- Bridges raw QMP schema to libvirt internal feature flags/behavior gates (e.g., migration/block feature availability, deprecated-path handling).

### Risks
- High churn risk: QMP schema changes across QEMU versions can invalidate expectations.
- `unstable` and `deprecated` features are especially fragile for long-term test stability.
- Numeric type indirection (`"176"`, `"299"`, etc.) is hard to review manually and easy to mis-map.
- This is only chunk 1/4; conclusions about full fixture coverage must remain provisional.

### Study notes
- Read this as a graph:
  1. command/event entry → `arg-type`/`ret-type` ID
  2. ID resolved in later `object`/`enum` definitions
- Prioritize command families most relevant to libvirt capability gates:
  - migration (`migrate-*`, `query-migrate-*`)
  - block/job APIs (`blockdev-*`, `query-block*`, `job-*`)
  - machine/CPU/memory topology queries.
- Track `features` arrays (`deprecated`, `unstable`, special flags) since they often drive conditional logic in capability code.

### Chunk 2: `chunk-692fcb8824b7-00002-of-00004`

## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies` (bytes 262144–524288)

### Purpose
This chunk is captured QMP reply data used by libvirt capability tests for a QEMU 8.0.0 x86_64 environment. It records:
- QAPI schema fragments (`meta-type` objects/enums/alternates with numeric type IDs).
- Runtime probe results (`query-kvm`, `qom-list-types`).
- Per-device property surfaces via `device-list-properties`.

### Important symbols / configuration
- Numeric schema types (`447`…`742`) define many command/property structures and enums; common patterns:
  - `meta-type: object/enum/alternate/array`
  - optional fields via `"default": null`
  - feature tags like `"deprecated"` and `"unstable"`.
- Notable enum/config families in this chunk:
  - Memory backends / NUMA / HMAT (`479`, `480`, `484`, `485`, `486`).
  - Chardev/socket/audio backends (`578`+, `584`, `599`–`652`).
  - Block/image format and encryption options (`539`, `664`–`699`, `724`–`742`).
  - Input/key/button/axis enums (`610`, `715`, `735`, `736`).
- Probe outcomes:
  - `query-kvm` reports `enabled: true`, `present: true`.
  - `qom-list-types` returns a very large x86_64-oriented type graph (machines, CPUs, buses, devices).
  - `device-list-properties` includes `virtio-*`, `vfio-pci`, `VGA`, `qxl`, `intel-iommu`, etc.
  - Expected negatives for this arch: `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw` => `DeviceNotFound`.

### Dependencies
- Depends on QEMU QMP/QAPI behavior and exact output shape for version/arch.
- Consumed by libvirt test code that parses capability replies and derives feature support.
- Implicit dependency on deterministic ordering/content of returned type/property lists in fixtures.

### Integration role
- Acts as a golden fixture backing libvirt’s qemu capability detection regression tests.
- Encodes what libvirt should “see” on x86_64 QEMU 8.0.0:
  - available device models,
  - accepted properties/defaults,
  - unsupported architecture-specific devices (ccw family),
  - feature flags (`x-*`, deprecated/unstable markers).

### Risks
- High drift risk across QEMU versions: property defaults, names, and lists can change and break fixture comparisons.
- `x-*` properties are internal/unstable by convention; relying on them in detection logic is brittle.
- Deprecated fields/features remain present; parsers must not treat them as stable forward contracts.
- Numeric type IDs are hard to reason about in isolation; mapping errors are easy if parser assumptions shift.
- This chunk is partial and ends mid-entry (`"extended-tseg-mbytes"` type string is truncated), so conclusions must be limited to visible content.

### Study notes
- Track capabilities by semantic property names, not positional list order.
- Separate arch-specific expectations (x86_64 vs s390 ccw devices) in tests.
- Pay special attention to:
  - virtio transport/device variants (`-pci`, `-device`, `-non-transitional`, `-transitional`),
  - block/image encryption schema branches (LUKS/qcow variants),
  - deprecated/unstable feature annotations in schema-derived logic.

### Chunk 3: `chunk-692fcb8824b7-00003-of-00004`

### CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies` (bytes 524288–786432)

- **Purpose**
  - This chunk is a captured QMP reply fixture for libvirt capability probing against QEMU 8.0.0 on x86_64.
  - It records command/result pairs (`device-list-properties`, `qom-list-properties`, `query-machines`, `query-cpu-definitions`, `query-command-line-options`, `query-cpu-model-expansion`) that libvirt tests use to validate capability parsing and feature gating.

- **Important symbols/configuration in this chunk**
  - **Device property snapshots**: `nvdimm`, `pcie-root-port`, `usb-host`, `vhost-user-fs-device`, `virtio-mem-pci`, `virtio-iommu-pci`.
  - **Negative probes / expected errors**: `amd-iommu`, `scsi-block`, `scsi-generic` returning `DeviceNotFound`-style errors.
  - **QOM property inventories**: `memory-backend-file`, `memory-backend-memfd`, `none-machine`, `generic-pc-machine`, and large `max-x86_64-cpu` feature surface.
  - **Machine catalog**: many `pc-i440fx-*` and `pc-q35-*`; shows default aliases (`pc`, `q35`) and `is-default` machine.
  - **CPU model metadata**: large `query-cpu-definitions` list with aliases, migration-safety, and unavailable feature sets.
  - **CPU expansion variants**:
    - `host` static expansion.
    - `host` with `migratable=false` (notably changes like `invtsc` handling).
    - `host` full expansion with `hv-passthrough=true` (adds extensive Hyper-V/KVM-related props).
    - `max` static expansion (TCG-like profile appears later).
  - **Capability failure markers**:
    - `query-sev-capabilities` fails with missing `/dev/sev`.
    - `query-sgx-capabilities` fails with “SGX is not enabled in KVM”.

- **Dependencies / assumptions exposed**
  - Depends on QMP schema stability, exact property names/types, and precise error text.
  - Encodes host/accelerator-specific behavior (KVM/Hyper-V flags, CPU vendor/model string, SEV/SGX availability).
  - Ties to machine type/version lifecycle (`deprecated`, `is-default`, aliases).

- **Integration role in libvirt**
  - Acts as golden input for qemu capability detection tests.
  - Lets libvirt map:
    - device support and tunables,
    - machine-type defaults/deprecation,
    - CPU model/feature compatibility and migration behavior,
    - command-line option availability.
  - Error replies are part of expected behavior coverage (unsupported/missing features).

- **Risks / maintenance concerns**
  - **High brittleness**: huge enumerations make fixtures sensitive to upstream QEMU churn.
  - **Host leakage risk**: host CPU identity/features in captured replies can reduce portability.
  - **Duplicate/alias noise**: repeated feature names in `unavailable-features` lists can complicate normalization logic.
  - **Ordering sensitivity**: if tests compare raw JSON order, non-semantic ordering changes may fail tests.
  - **Chunk limits**: this view starts/ends mid-stream; full command sequence context is incomplete here.

- **Study notes**
  - Validate whether parsers normalize duplicated feature entries and alias chains correctly.
  - Check logic differences between `static` vs `full` CPU model expansion and impact of `migratable=false`.
  - Confirm error-path matching tolerates expected unsupported-feature replies (SEV/SGX/device probes) without overfitting exact wording.
  - Compare this chunk with neighboring chunks for session boundaries (IDs reset from `libvirt-51` back to `libvirt-1`).

### Chunk 4: `chunk-692fcb8824b7-00004-of-00004`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies` (chunk `00004/00004`)

- **Purpose**: This chunk is a test-fixture fragment of a QEMU capability reply (JSON-like) used by libvirt tests, specifically the machine-type capability list for an x86_64 QEMU 8.0 dataset (`"id": "libvirt-5"`).
- **Important symbols/config**: Repeated machine records expose `name`, `hotpluggable-cpus`, `numa-mem-supported`, `default-cpu-type`, `acpi`, `cpu-max`, `deprecated`, `default-ram-id`, plus occasional `alias` and `is-default`.
- **Notable data points in this chunk**: `pc-i440fx-8.0` is marked `is-default: true` with `alias: "pc"`; `pc-q35-8.0` has `alias: "q35"`; `microvm` differs with `hotpluggable-cpus: false` and `default-ram-id: "microvm.ram"`; legacy machine types show `deprecated: true` in some entries (`pc-i440fx-1.4`, `1.6`).
- **Dependencies**: Depends on QEMU machine-type schema/semantics and is consumed by libvirt qemucapabilities test code that parses/compares expected probe replies.
- **Integration role**: Acts as a regression snapshot so libvirt capability detection logic can be validated against stable expected machine metadata across many versioned machine types.
- **Risks**: High brittleness to upstream QEMU changes (added/removed machine types, field toggles, default alias/default-machine changes, `cpu-max` differences like 255 vs 288). Incorrect assumptions about hotplug/NUMA/deprecation in libvirt logic can silently regress compatibility.
- **Study notes**: Track boundary changes by machine family (`pc-i440fx-*` vs `pc-q35-*`), especially where `numa-mem-supported` flips across versions; verify how tests treat ordering vs set-membership, and how `alias`/`is-default` are normalized during comparison.
