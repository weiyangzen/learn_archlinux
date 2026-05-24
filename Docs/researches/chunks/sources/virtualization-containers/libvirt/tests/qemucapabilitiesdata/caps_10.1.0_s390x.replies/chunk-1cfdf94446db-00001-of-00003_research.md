## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies` (Chunk `00001/00003`)

### Purpose
This chunk is a captured QMP conversation fixture for libvirt capability probing against **QEMU 10.1.0** on **s390x**.  
It records:
- handshake (`qmp_capabilities`)
- version/target checks (`query-version`, `query-target`)
- a very large `query-qmp-schema` response used to derive feature support.

### Important symbols / configuration
- Early fixed identity signals:
  - `package: "v10.1.0"`
  - `qemu.major/minor/micro = 10.1.0`
  - `arch: "s390x"`
- QMP schema structure uses:
  - `meta-type`: `command`, `event`, `object`, `enum`, `array`, `builtin`, etc.
  - numeric type indirection (`"arg-type": "60"`, `"ret-type": "182"`) resolved later in the same schema.
- Feature flags embedded per command/type:
  - `unstable`
  - `deprecated`
  - command-specific feature markers like `json-cli`, `allow-oob`.
- Strongly visible domains in this chunk:
  - block stack (`blockdev-*`, `block-job-*`, snapshots, exports)
  - migration (`migrate-*`, capabilities/parameters)
  - device/QOM/object APIs (`device_add`, `object-add`, `qom-*`)
  - networking/chardev/display/input
  - security/encryption hooks (SEV/SGX APIs present in schema list)
  - s390x-relevant items (`query-s390x-cpu-polarization`, `dump-skeys`, s390x target variant in CPU info).

### Dependencies
- Depends on QEMU’s QMP schema shape and naming for version 10.1.0.
- Consumed by libvirt test logic that parses reply fixtures to compute/validate capabilities.
- Implicit dependency on stable ordering/content of schema dump for golden-file comparisons.

### Integration role
This file acts as a **golden input** for libvirt’s qemu capability detection tests.  
It validates that libvirt interprets command/event/type availability correctly for the specific `(qemu=10.1.0, arch=s390x)` matrix entry.

### Risks
- High brittleness to upstream QMP churn (new/removed/renamed commands, changed feature tags).
- `unstable` and `deprecated` entries can produce false expectations if test logic treats them like stable capabilities.
- Numeric type IDs are opaque and hard to review manually; mismatch bugs can hide in indirection.
- This chunk is partial (1/3) and ends mid-schema, so conclusions about full capability coverage must wait for remaining chunks.

### Study notes
- Read this fixture as a schema graph, not just a flat command list.
- Track s390x-specific commands/types separately from cross-arch APIs.
- When auditing regressions, diff by:
  1. command/event presence,
  2. feature flags (`unstable`/`deprecated`),
  3. enum values and object members for key APIs (block/migrate/cpu).
