# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_loongarch64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_loongarch64.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_loongarch64.replies/chunk-5114c01209df-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_loongarch64.replies/chunk-5114c01209df-00002-of-00003_research.md` |
| 3 | 524288-559067 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_loongarch64.replies/chunk-5114c01209df-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5114c01209df-00001-of-00003`

## CHUNK Notes: `caps_8.2.0_loongarch64.replies` (bytes 0-262144)

### Purpose
- Captured QMP conversation fixture for libvirt tests, representing QEMU `v8.2.0` on target arch `loongarch64`.
- Used to let libvirt parse and validate QEMU capabilities deterministically without launching a real QEMU binary in each test path.

### Important Symbols / Configuration Seen
- Initial probe flow is explicit:
  - `qmp_capabilities`
  - `query-version` → `8.2.0`
  - `query-target` → `loongarch64`
  - `query-qmp-schema` → very large schema dump
- `query-qmp-schema` dominates this chunk and defines:
  - `command`/`event` entries (e.g., migration, block, netdev, display, QOM/object, CPU/machine, memory hotplug, stats, virtio debug, CXL injection).
  - Object/enum/array/alternate type graph using numeric IDs (`"name": "58"`, etc.).
  - Feature tags like `"deprecated"` and `"unstable"` that are important for capability gating.
- Architecture-aware typing is visible (e.g., `query-cpus-fast` target variants include `loongarch64`).

### Dependencies
- Depends on QMP schema semantics from QEMU 8.2.0.
- Consumed by libvirt’s qemu-capabilities test/parsing layer (fixture-driven tests under `tests/qemucapabilitiesdata`).
- Implicit dependency on stable mapping between QMP names/features and libvirt capability flags.

### Integration Role
- Acts as a golden input for regression tests when libvirt updates capability detection logic.
- Helps ensure libvirt behavior remains correct for:
  - New commands/events.
  - Deprecated/unstable feature handling.
  - Arch-specific capability differences (`loongarch64` here).

### Risks / Maintenance Concerns
- High drift risk when QEMU schema evolves; fixtures can become stale and silently miss new capability edges.
- Numeric type IDs are opaque and easy to misread in reviews; semantic meaning requires cross-referencing names.
- Deprecated/unstable markers can change across versions, causing false positives/negatives in capability tests.
- This is chunk `1/3`; schema and replies are incomplete in this view, so conclusions about full capability surface are partial.

### Study Notes
- In next chunks, focus on:
  - Completion of the schema (this chunk ends mid-type list).
  - Any follow-up QMP replies beyond schema dump that libvirt may parse for concrete flags.
  - LoongArch-specific machine/CPU definitions and migration/block feature deltas versus other arch fixtures.
- For comparative research, diff this fixture against neighboring versions (e.g., 8.1/8.3) and other arch files to isolate arch-only vs version-only changes.

### Chunk 2: `chunk-5114c01209df-00002-of-00003`

## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_loongarch64.replies` (bytes 262144–524288)

### Purpose
This chunk is a serialized QMP/QOM capability snapshot used by libvirt tests for QEMU 8.2 on `loongarch64`. It captures both schema metadata and live probe replies (`query-kvm`, `qom-list-types`, `device-list-properties`, `qom-list-properties`, `query-machines`).

### Important symbols / configuration seen
- Large QAPI schema segment (`meta-type: enum/object/array/alternate`) with numeric type IDs (`453`…`774`), including:
  - object model entities (`memory-backend-*`, `tls-creds-*`, `cryptodev-*`, `thread-context`, `throttle-group`)
  - feature markers like `"unstable"` and `"deprecated"` on fields/options
  - many block/image/network/audio/input enums (e.g., qcow2/luks/vmdk/rbd/file, TLS modes, HostMemPolicy, virtio flags).
- `query-kvm` reports:
  - `enabled: true`, `present: true`.
- `qom-list-types` reports broad device/object inventory, including loongarch-specific classes:
  - `virt-machine`, `la464-loongarch-cpu`, `loongarch_*` interrupt/PCH devices.
- `device-list-properties` includes detailed defaults/flags for key devices:
  - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-iommu-pci`, `vfio-pci`, `pcie-root-port`, `usb-*`, `nvdimm`, etc.
- Explicit negative probes (`DeviceNotFound`) for unsupported types in this target:
  - `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`.
  - Also fixture-specific missing dumps for `scsi-block`/`scsi-generic` (“not collected”).
- `query-machines` shows:
  - default machine `virt` (`acpi: true`, `numa-mem-supported: true`, `default-cpu-type: la464-loongarch-cpu`, `cpu-max: 256`),
  - plus `none` and `x-remote`.

### Dependencies
- Depends on QEMU QMP command surface and QOM type/property naming stability.
- Consumed by libvirt’s capability parsing/tests under `qemucapabilitiesdata` fixtures.
- Tied to architecture (`loongarch64`) and QEMU version (`8.2.0`).

### Integration role
This chunk provides the middle portion of a golden capability dataset that libvirt uses to validate:
- feature detection,
- per-device property parsing/default handling,
- architecture-specific support/absence paths (positive + negative probes).

### Risks
- High churn risk: QAPI numeric type IDs and property defaults can shift between QEMU releases.
- Fragility around `x-*` experimental knobs and deprecated fields.
- Negative probe expectations (`DeviceNotFound`) are architecture/version-sensitive and can invalidate tests when support changes.
- As a partial chunk, some cross-references/types are outside view and must be resolved against other chunks.

### Study notes
- Treat this file as a deterministic fixture, not hand-authored API docs.
- For analysis, group by probe command (`qom-list-types`, `device-list-properties`, etc.) rather than by raw type ID.
- Use the `virt` machine + loongarch CPU defaults as the architectural baseline; interpret missing `*-ccw` and chipset devices as expected platform differences.

### Chunk 3: `chunk-5114c01209df-00003-of-00003`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_loongarch64.replies` (chunk `5114c01209df-00003-of-00003`)

**Purpose**
- Captured QMP/CLI introspection replies used by libvirt tests to validate QEMU 8.2.0 capability detection on `loongarch64`.
- This chunk is the tail of the fixture (starts mid-response at `libvirt-36`), then includes another probe sequence restarting at `libvirt-1`.

**Important symbols / configuration surfaced**
- `qom-list-properties` for `none-machine` (`libvirt-37`): machine properties like `kernel`, `initrd`, `dtb`, `firmware`, `graphics`, `usb`, `memory-backend`, `smp`, `mem-merge`, `suppress-vmdesc`.
- `query-cpu-definitions` (`libvirt-38`, `libvirt-2`): LoongArch CPU models `la132`, `la464`, `max`.
- `query-command-line-options` (`libvirt-39`): broad option matrix (`machine`, `spice`, `sandbox`, `virtfs`, `fsdev`, `vnc`, `chardev`, `drive`, etc.), including many typed params and throttling knobs.
- `query-cpu-model-expansion`:
  - `model=host` fails (`libvirt-40`) with `GenericError` (“not a recognized LoongArch CPU type”).
  - `model=max` succeeds (`libvirt-3`) with props `lasx=true`, `lsx=true`.
- `query-machines` (`libvirt-4`): `virt` is default, `cpu-max=256`, `acpi=true`, `numa-mem-supported=true`; `x-remote` and `none` are minimal/non-ACPI.

**Dependencies**
- QEMU QMP command set and option schema for version/arch.
- libvirt qemu capabilities parser and test harness that consumes this static `.replies` fixture.

**Integration role**
- Acts as golden input for regression tests ensuring libvirt maps LoongArch machine/CPU/CLI features correctly and handles architecture-specific errors (notably `host` CPU expansion).

**Risks / fragility**
- Highly version-sensitive: upstream QEMU option/property additions, removals, or type changes can break tests.
- Ordering/ID continuity may matter for strict fixture comparisons.
- Duplicate-looking keys in `drive` option set (e.g., repeated `werror`) can expose parser dedup/last-write behavior issues.

**Study notes**
- Cross-check with neighboring expected capability outputs in the same test data directory to see which fields are asserted vs ignored.
- Pay special attention to LoongArch-specific CPU handling (`host` unsupported vs `max` expansion) when interpreting failures.
