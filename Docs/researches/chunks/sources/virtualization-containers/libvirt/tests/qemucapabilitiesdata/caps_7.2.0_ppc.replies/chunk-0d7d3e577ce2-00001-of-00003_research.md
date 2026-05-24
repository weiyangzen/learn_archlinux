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
