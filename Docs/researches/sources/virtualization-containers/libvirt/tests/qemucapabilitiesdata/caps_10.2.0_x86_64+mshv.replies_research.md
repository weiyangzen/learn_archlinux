# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies/chunk-6e914a1748ac-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies/chunk-6e914a1748ac-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies/chunk-6e914a1748ac-00003-of-00004_research.md` |
| 4 | 786432-903690 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies/chunk-6e914a1748ac-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6e914a1748ac-00001-of-00004`

## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies` (bytes `0-262144`)

### Purpose
- Captured QMP reply fixture (inferred from `tests/qemucapabilitiesdata/*.replies`) for a QEMU instance reporting:
  - version `10.2.0` (`package: v10.2.0`)
  - target arch `x86_64`
  - schema/capability surface including `mshv` accelerator support.
- Used to drive/libvirt capability parsing tests against a fixed, reproducible QMP schema snapshot.

### Important Symbols / Configuration Seen
- Initial handshake flow:
  - `qmp_capabilities`
  - `query-version`
  - `query-target`
  - `query-qmp-schema`
- Large `query-qmp-schema` response includes:
  - `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin` meta-types.
  - Extensive command coverage: block layer (`blockdev-*`, `query-block*`), migration (`migrate*`, `query-migrate*`), device hotplug (`device_add/del`), memory/NUMA, CPU model queries, SEV/SGX, CXL injection commands, networking (`netdev_add/del`), display/VNC, tracing, stats, etc.
- Feature flags embedded in schema entries:
  - `unstable` and `deprecated` markers are frequent and important for capability gating.
- Accelerator enum includes: `hvf`, `kvm`, `mshv`, `nvmm`, `qtest`, `tcg`, `whpx`, `xen`.

### Dependencies
- QEMU QMP protocol and QAPI schema shape for `v10.2.0`.
- Libvirt test code that parses these replies and maps schema presence/flags to internal `qemuCaps` decisions.
- Host/accelerator build options influence which commands/types are present (here includes `mshv` path).

### Integration Role
- Acts as a golden-input artifact for regression testing of libvirt’s capability detection logic.
- Provides deterministic coverage for version/arch/accelerator-specific behavior without requiring live QEMU during unit-style parsing tests.

### Risks
- High churn risk: QMP schema evolves frequently; command/type additions/removals can invalidate expectations.
- `unstable`/`deprecated` entries can cause fragile tests if assertions are too strict.
- Environment skew risk: this fixture is specific to `x86_64+mshv`; using it for other accelerators/arches may mislead capability assumptions.
- This chunk is partial and ends mid-structure, so complete type graph/closure is not yet visible.

### Study Notes
- Treat numeric type names (`"185"`, `"307"`, etc.) as schema-internal references in this capture; follow `arg-type`/`ret-type` links to resolve command semantics.
- For capability research, prioritize:
  1. `query-accelerators` and accelerator enum/types.
  2. Migration + block job commands/events (common libvirt gating points).
  3. Security/attestation surfaces (`query-sev*`, `query-sgx*`).
- When comparing with other fixtures, diff by:
  - command presence
  - enum values
  - feature tags (`unstable`/`deprecated`)
  - architecture/accelerator-specific branches.

### Chunk 2: `chunk-6e914a1748ac-00002-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies` (chunk `00002/00004`)

- **Purpose in this chunk:** Captures QMP reply fixtures for libvirt capability probing against QEMU 10.2.0 on `x86_64` with Hyper-V (`mshv`) available. This slice is mostly schema/type introspection plus selected capability queries.
- **Key data blocks observed:**
  - Large **QAPI type catalog** (numeric type IDs like `438..816`, arrays like `[674]`, variants via `tag`/`case`, and `meta-type` values `enum|object|array|alternate|builtin`), likely from `query-qmp-schema`.
  - `query-accelerators` result: `enabled: "mshv"`, `present: ["kvm","mshv","qtest","tcg"]`.
  - `qom-list-types` result: extensive list of machine, CPU model, bus, and device QOM types (notably `mshv-accel`, `kvm-accel`, `sev-*`, `tdx-guest`, many `pc-q35-*`/`pc-i440fx-*` machine types).
  - `device-list-properties` for `virtio-blk-pci`, `virtio-net-pci`, and start of `virtio-scsi-pci`.
- **Important symbols/configuration surfaced:**
  - Migration and block-job related enums/objects (`postcopy-*`, `dirty-bitmaps`, `multifd`, `completion-mode`, block create/options trees).
  - Confidential computing objects (`sev-guest`, `sev-snp-guest`, `tdx-guest`) and crypto/tls objects (`tls-creds-*`, `secret`, `luks` option trees).
  - Virtio PCI feature toggles in property lists (`disable-legacy`, `disable-modern`, `iommu_platform`, `packed`, `mq`, offload/hash/RSS toggles for net).
- **Dependencies implied:**
  - Depends on QEMU QMP/QOM surface and exact per-build feature set.
  - Consumed by libvirt test code that parses `.replies` fixtures to derive and validate qemu capability detection logic.
- **Integration role:** This fixture anchors regression coverage for how libvirt interprets a modern QEMU+MSHV environment, including accelerator selection, available QOM classes, and per-device property matrices.
- **Risks / fragility points:**
  - Numeric QAPI type IDs and long enum/object sets are version-specific and churn frequently across QEMU releases.
  - Presence of `unstable`/`deprecated` features can cause parser drift if libvirt assumptions are too strict.
  - Chunk is truncated mid-`virtio-scsi-pci` properties, so full property set cannot be validated from this slice alone.
- **Study notes:**
  - Cross-reference this chunk with adjacent chunks to resolve numeric type references (`type: "7xx"`) into full semantic names.
  - When auditing capability regressions, compare `query-accelerators` and `device-list-properties` deltas first; they directly affect libvirt domain XML feature mapping.

### Chunk 3: `chunk-6e914a1748ac-00003-of-00004`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies` (chunk `6e914a1748ac-00003-of-00004`)

- **Purpose (in this chunk)**: Captures a mid/late segment of a libvirt QMP capability probe transcript for QEMU `10.2.0` on `x86_64+mshv`, including `device-list-properties`, `qom-list-properties`, machine/CPU discovery, command-line option discovery, and CPU model expansion outputs.
- **Important symbols/configuration surfaced**:
  - Extensive `device-list-properties` for `vfio-pci`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, storage/USB devices, chipset parts (`ICH9-LPC`, `PIIX4_PM`), and root ports.
  - Explicit absence/errors for some devices (`virtio-*-ccw`, `scsi-block`, `scsi-generic`) via `DeviceNotFound`.
  - `query-machines` shows default machine `pc-i440fx-10.2` (alias `pc`) and `pc-q35-10.2` (alias `q35`), with many versioned machine types and deprecation flags.
  - `qom-list-properties` for memory backends (`memory-backend-file`, `memory-backend-memfd`) and machine classes (`none-machine`, `generic-pc-machine`).
  - Large `query-cpu-definitions` catalog (legacy + modern Intel/AMD models, aliases, migration-safe flags).
  - `query-sev-capabilities` fails (`KVM not enabled`) and `query-sgx-capabilities` fails (`/dev/sgx_vepc` missing), which is capability-relevant.
  - `query-cpu-model-expansion` (`static`/`full`, with `migratable` and `hv-passthrough` toggles) returns huge host/base feature maps.
- **Dependencies and interfaces implied**:
  - Depends on QMP schema stability (`execute`/`return`/`error`, typed properties, enums like `OnOffAuto`, link/child QOM types).
  - Depends on runtime host state (KVM/SGX availability) and accelerator path (feature availability differs accordingly).
  - Consumed by libvirt capability parsing/tests that map raw QMP/QOM into internal feature flags.
- **Integration role in libvirt tests**:
  - Serves as golden input for regression tests of capability detection across devices, machine types, CPU models, migration knobs, and host-feature probing behavior.
  - Exercises both positive capability paths and negative/error paths in one dataset.
- **Risks / fragility**:
  - Very high churn risk: many `x-` debug/internal properties and machine/version lists are QEMU-version-sensitive.
  - Environment-sensitive responses (`KVM not enabled`, SGX node missing, host CPU expansion values) can drift if data generation context changes.
  - Transcript appears to include multiple probe phases/sessions (IDs progress to `51`, then restart at `1`), which can confuse parsers assuming single monotonic sequence.
  - This is a partial chunk; interpretation of ordering/completeness should be validated against adjacent chunks.
- **Study notes**:
  - Useful way to read: group by command families (`device-list-properties`, `query-machines`, `query-cpu-definitions`, `query-command-line-options`, CPU expansion).
  - Track recurrent virtio feature booleans (`packed`, `event_idx`, `iommu_platform`, `disable-legacy`, `use-started`) since they frequently drive libvirt feature gating.
  - Compare host CPU expansion here with earlier/later chunks to distinguish static fixture traits from environment artifacts.

### Chunk 4: `chunk-6e914a1748ac-00004-of-00004`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies` (chunk `00004/00004`)

### Purpose
This chunk is a recorded QMP reply fixture used by libvirt capability tests. It captures:
- Tail of CPU model inventory (`name`, `alias-of`, `unavailable-features`, `migration-safe`, `deprecated`)
- CPU model expansion for `max` (`type: static` and `type: full`)
- Machine-type inventory from `query-machines`

It is test data, not executable logic.

### Important symbols / configuration in this chunk
- CPU model metadata fields: `name`, `typename`, `alias-of`, `unavailable-features`, `migration-safe`, `deprecated`, `static`
- Expansion calls and IDs:
  - `libvirt-3`: `query-cpu-model-expansion` with `type: static`, model `max`
  - `libvirt-4`: same but with `props: { "migratable": false }`
  - `libvirt-5`: `type: full`, model `max`
  - `libvirt-6`: `query-machines`
- Notable expanded `max` properties:
  - `vendor: "AuthenticAMD"`
  - `model-id: "QEMU TCG CPU version 2.5+"`
  - `migratable: true` in full expansion
  - Large normalized feature map including both dash/underscore aliases (for example `sse4.1`, `sse4-1`, `sse4_1`)
- Machine catalog fields:
  - `name`, `alias`, `is-default`, `deprecated`
  - `default-cpu-type` (mostly `qemu64-x86_64-cpu`)
  - `cpu-max` (varies widely, e.g. 255/288/1024/4096)
  - `hotpluggable-cpus`, `numa-mem-supported`, `default-ram-id`

### Dependencies
- Depends on QEMU QMP command/reply shapes (`query-cpu-model-expansion`, `query-machines`)
- Consumed by libvirt test parsers for qemu capabilities (CPU model handling and machine-type discovery)

### Integration role
This fixture anchors regression tests for:
- CPU model alias/version resolution (`*-v1`, `*-v2`, `IBRS`, `noTSX`, etc.)
- Handling of unavailable CPU features across many Intel/AMD model families
- Expansion behavior differences between `static` and `full` model queries
- Machine-type selection logic (default machine, aliases `pc`/`q35`, deprecation filtering, CPU limits)

### Risks / fragility
- High churn risk: QEMU capability outputs evolve frequently; snapshot tests can fail on benign upstream changes.
- Normalization risk: mixed naming conventions (`foo-bar` vs `foo_bar` vs dotted forms) can cause parser mismatch.
- Semantic edge: `migratable=false` request in static expansion appears identical to default static reply here; tests must avoid over-assuming a delta.
- Partial-view caution: this is only chunk 4/4, so earlier commands/replies in the same file may define context not visible here.

### Study notes
- CPU model list follows a consistent pattern: canonical `-vN` entries plus human-facing aliases via `alias-of`.
- `unavailable-features` is central to compatibility filtering/migration safety decisions.
- `query-machines` data is critical for libvirt defaults: `pc-i440fx-10.2` is marked `is-default`, while `pc-q35-10.2` is available under alias `q35`.
- Full expansion includes many virtualization and Hyper-V-related toggles (`hv-*`, `kvm-*`, `vmx-*`, `svm`), useful for validating feature-surface parsing breadth.
