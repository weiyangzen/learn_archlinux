## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies` (chunk `00002/00004`)

### Purpose
This chunk is a mid-file segment of a **captured QMP reply fixture** used by libvirt capability tests. It records what QEMU 10.1.0 on x86_64 reports for schema/types and selected runtime capability probes.

### Important symbols / configuration surfaced in this chunk
- Large portion of `query-qmp-schema` type table (`name` IDs in ~`424..810` range), including:
  - Core meta-types: `enum`, `object`, `array`, `alternate`, `builtin`.
  - Migration-related enums/objects (`437`, `441`, `575`, etc.).
  - Object model exposure for backend/device classes (e.g., `memory-backend-*`, TLS creds, authz, cryptodev, SEV/SNP/TDX).
  - Block/image format and crypto schema (qcow2/vmdk/luks/rbd/file, encryption option objects, hash/cipher enums).
  - Chardev/socket/address and transport schema (`630`, `654`, `655`, `670`, `784`, etc.).
- Explicit command/reply pairs:
  - `query-kvm` → `{ enabled: true, present: true }`.
  - `qom-list-types` → very large type inventory (CPU models, machine types, buses, devices, backends).
  - `device-list-properties` for `virtio-blk-pci` and `virtio-net-pci` with default values and feature toggles.

### Dependencies and linkages
- Depends on QEMU’s QMP command set and QAPI schema shape for this exact build/version/arch.
- Consumed by libvirt test logic that parses fixture replies to infer capabilities and regression-check parser behavior.
- Cross-links internally through numeric type IDs (`type: "NNN"`), meaning validity depends on full-file consistency across chunks.

### Integration role in the repo
- Acts as a **golden snapshot** for capability detection paths (machine types, CPU models, virtio properties, migration/block/chardev semantics).
- Supports deterministic testing without requiring live QEMU during unit/fixture-driven test runs.

### Risks / fragility
- Highly version-sensitive: small upstream QEMU schema/property changes can break expectations.
- Includes deprecated/unstable-feature markers (`features: ["deprecated"]`, `["unstable"]`), which are likely churn points.
- Numeric ID indirection makes manual diff review error-prone; semantic changes can hide in ID remapping.
- Truncated chunk view means some referenced types are outside this slice; local interpretation must avoid full-schema assumptions.

### Study notes
- Best read by grouping into domains: migration, block/encryption, memory-backends, chardev/net, and QOM inventory.
- For capability evolution tracking, compare:
  1. `qom-list-types` deltas (new/removed models/devices),
  2. `device-list-properties` defaults/toggles (notably virtio feature flags),
  3. schema feature annotations (`deprecated`/`unstable`).
