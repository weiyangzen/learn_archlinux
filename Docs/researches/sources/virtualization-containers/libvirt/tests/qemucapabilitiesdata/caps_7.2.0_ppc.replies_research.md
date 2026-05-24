# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_ppc.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_ppc.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_ppc.replies/chunk-0d7d3e577ce2-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_ppc.replies/chunk-0d7d3e577ce2-00002-of-00003_research.md` |
| 3 | 524288-593442 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_ppc.replies/chunk-0d7d3e577ce2-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0d7d3e577ce2-00001-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_ppc.replies` (chunk `chunk-0d7d3e577ce2-00001-of-00003`)

### Purpose
Captured QMP conversation fixture for libvirt capability detection tests against **QEMU 7.2.0** on **`ppc`**.  
This chunk shows the handshake (`qmp_capabilities`) plus a large `query-qmp-schema` response used to validate/parsing feature support.

### Important symbols / configuration
- Version identity:
  - `query-version` returns `major=7, minor=2, micro=0`
  - package string: `qemu-7.2.0-6.fc37`
- Target identity:
  - `query-target` returns `arch: "ppc"`
- QMP schema structure:
  - Commands/events are listed with `meta-type` and numeric `arg-type`/`ret-type` references.
  - Numeric type table maps into objects/enums/arrays/alternates (e.g., `"49"` blockdev-add options union, `"175"` schema entry type).
- Capability markers explicitly present in schema:
  - `features: ["deprecated"]` on legacy APIs (`drive-backup`, old `nbd-server-*` forms, etc.).
  - `features: ["unstable"]` on many `x-*` commands/types.
  - `allow-oob: true` for selected commands (e.g., `migrate-recover`, `migrate-pause`, `yank`, `query-yank`).

### Dependencies
- Depends on QEMU QMP protocol/schema format.
- Consumed by libvirt test code that parses reply fixtures to derive `qemucapabilities`.
- Tied to architecture-specific and build-specific availability (ppc + Fedora package build).

### Integration role
Acts as a regression baseline: libvirt can replay this reply stream and ensure its capability probing logic recognizes command availability, deprecated paths, unstable extensions, migration/block/network/display feature surfaces, and type-shape decoding.

### Risks
- Fixture staleness: QMP schema evolves frequently; command names/features may drift.
- Build variance: package/build options can alter exposed schema, so this snapshot may not generalize to non-Fedora or differently configured QEMU.
- Parsing fragility: heavy use of numeric type indirection and alternates makes parser bugs likely.
- This chunk is partial (cuts off mid-type definition around object `449`), so full-file conclusions require later chunks.

### Study notes
- When reviewing libvirt capability logic, focus on:
  - feature gating of `deprecated` vs `unstable` interfaces,
  - architecture-sensitive checks (`ppc`),
  - recursive decoding of object/enum/alternate type references from `query-qmp-schema`.

### Chunk 2: `chunk-0d7d3e577ce2-00002-of-00003`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_ppc.replies` (bytes 262144–524288)

### Purpose
This chunk is a captured QMP reply fixture for libvirt capability probing on **QEMU 7.2.0 (ppc target)**. It records schema/type metadata plus command responses that libvirt later parses in tests.

### Important symbols and configuration in this slice
- Large QAPI type table segment (`"name": "450"` through `"704"`) with:
  - Object members, enums, alternates, tagged unions, arrays.
  - Many block/image/crypto/network/input/chardev-related types.
  - Feature flags like `"deprecated"` and `"unstable"` on specific fields.
- Capability probes and notable outcomes:
  - `query-kvm` → `enabled: false`, `present: false` (no KVM acceleration in this capture).
  - `qom-list-types` → very large ppc-heavy type universe (machines, CPUs, virtio/vhost, buses, devices).
  - `device-list-properties` for key devices (`virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `VGA`, `virtio-gpu-pci`, `virtio-balloon-pci`, `pcie-root-port`, `usb-*`, `vhost-user-fs-device`, `virtio-iommu-pci`, etc.).
  - Expected `DeviceNotFound` for unsupported/absent types (`virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw`, `kvm-pit`, `ICH9-LPC`).
  - Special error form for missing collected tuples: `scsi-block`, `scsi-generic` (“libvirt device dump was not collected…”).
  - `qom-list-properties` for `memory-backend-file` and `memory-backend-memfd`, including NUMA/prealloc/hugetlb knobs.
  - `query-machines` lists ppc machine set (`g3beige` default, `mac99`, `ppce500`, etc.).
  - `query-cpu-definitions` lists many ppc CPU aliases/model mappings (response truncated in this chunk).

### Dependencies
- Depends on QEMU’s QMP/QOM introspection surface and exact response schema for 7.2.0 ppc.
- Consumed by libvirt test code that parses:
  - type graph IDs,
  - device property lists,
  - machine/cpu availability,
  - error classes/messages.

### Integration role
- Acts as a golden input for libvirt’s qemu capability detection tests.
- Encodes architecture-specific behavior (ppc device set, missing ccw classes, non-KVM environment).
- Supports regression detection when parser logic or expected capabilities change.

### Risks
- Numeric type IDs are opaque and brittle across QEMU versions; easy to mis-diff semantically.
- Presence of `x-*`, deprecated, and unstable properties can cause churn and fragile expectations.
- Distinct error semantics (`DeviceNotFound` vs “not collected for tuple”) may be mishandled if tests assume one form.
- Very large fixture size raises maintenance cost and increases chance of accidental drift.

### Study notes
- Treat this as a **partial fixture slice**, not full source truth.
- For capability logic, compare common virtio PCI properties across `virtio-blk/net/scsi/gpu/balloon/iommu` to identify shared vs device-specific flags.
- Memory backend probing here is important for hostmem XML/QEMU mapping (`mem-path`, `pmem`, `hugetlb`, NUMA policy, prealloc context).
- Ppc machine defaults (`is-default`, `default-cpu-type`, `cpu-max`, `default-ram-id`) are critical for domain defaulting paths in libvirt.

### Chunk 3: `chunk-0d7d3e577ce2-00003-of-00003`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_ppc.replies` (chunk `00003/00003`)

- **Purpose (observed in this chunk)**: Captured QEMU capability replies used by libvirt tests for a PPC-targeted QEMU 7.2 data set. This tail chunk contains:
  - The end of a large CPU definition list (`name`, `typename`, `static`, `deprecated`).
  - A `query-command-line-options` request/response (`id: "libvirt-38"`) enumerating supported CLI options and parameter schemas.

- **Important symbols / configuration**
  - CPU entries map user-facing CPU aliases to QEMU type names (examples: `e500`, `mpc8548`, `405gp`, `powerquicc-ii`), with many flags set `static: false`, `deprecated: false`.
  - Many later CPU entries have empty `typename: ""`; these are notable edge cases in fixture parsing/normalization.
  - Option schema includes major option groups: `machine`, `spice`, `iscsi`, `sandbox`, `virtfs`, `fsdev`, `vnc`, `fw_cfg`, `icount`, `smp-opts`, `memory`, `chardev`, `drive`, etc.
  - `machine` includes PPC-relevant knobs (`loadparm`, `dtb`, `initrd`, `kernel`) plus generic ones.
  - `drive` includes extensive throttling keys and cache/aio/discard controls; duplicate key names appear (e.g., `werror` appears more than once in the shown list).
  - There is an entry with `option: ""` and no parameters, which is a parser edge case.

- **Dependencies**
  - Depends on QEMU monitor/introspection output format (JSON-like reply records with request IDs).
  - Consumed by libvirt test logic that parses command-line option capability matrices and CPU model catalogs.

- **Integration role**
  - Acts as a golden fixture for regression testing capability detection on PPC.
  - Supports libvirt code paths that translate guest/domain XML into valid QEMU CLI based on discovered option support and CPU model availability.

- **Risks**
  - Empty `typename` values can cause mismatches if code assumes non-empty type mapping.
  - Duplicate parameter names in an option block may break strict map/dict-based parsers.
  - Mixed architecture wording in help text (e.g., Intel IOMMU mention under a PPC fixture) could mislead tests if help strings are treated semantically.
  - The empty option name (`""`) may trigger corner-case failures in validators.

- **Study notes**
  - Treat this file as authoritative fixture data, not curated documentation.
  - When analyzing failures, compare by request `id` blocks and option/parameter presence rather than relying on help text wording.
  - For parser robustness, explicitly test: empty strings, duplicate keys, and very large option/CPU lists.
