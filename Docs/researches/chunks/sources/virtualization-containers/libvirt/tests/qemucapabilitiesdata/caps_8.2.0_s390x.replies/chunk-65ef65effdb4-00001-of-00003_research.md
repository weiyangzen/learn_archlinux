## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies` (bytes 0–262144)

### Purpose
This chunk is a recorded QMP session fixture for libvirt capability probing against **QEMU 8.2.0** on **s390x**.  
It captures:
- QMP handshake (`qmp_capabilities`)
- version/arch discovery (`query-version`, `query-target`)
- a large `query-qmp-schema` reply enumerating supported commands, events, and types.

### Important symbols/configuration
- Session IDs: `libvirt-1..4` tie requests to replies.
- Version pin: `qemu { major: 8, minor: 2, micro: 0 }, package: "v8.2.0"`.
- Target pin: `arch: "s390x"`.
- Schema model:
  - `meta-type`: `command | event | object | enum | array | alternate | builtin`
  - command entries with `arg-type` / `ret-type` numeric type IDs
  - type table entries named by numeric strings (`"0"`, `"1"`, …), plus builtins (`str`, `int`, `bool`, `any`)
  - feature flags like `deprecated`, `unstable`, `allow-oob`.
- s390x-relevant presence in this chunk includes entries like:
  - `query-s390x-cpu-polarization`
  - `CPU_POLARIZATION_CHANGE`
  - `set-cpu-topology` (unstable feature)
  - `dump-skeys`
  - `s390-pv-guest` in QOM type enums.

### Dependencies
- QEMU QMP protocol/schema output format.
- libvirt test machinery that replays/parses `*.replies` fixtures under `qemucapabilitiesdata`.
- Tight coupling to QEMU 8.2.0 command/type inventory.

### Integration role
This fixture is baseline input for libvirt’s capability detection logic: it validates that libvirt correctly infers available QMP features, command support, and architecture-specific capabilities for `s390x` without requiring a live QEMU instance during tests.

### Risks
- High brittleness to QEMU schema churn (new/removed commands, changed feature flags, type graph shifts).
- Numeric type-ID indirection is hard to diff/review manually and easy to misread.
- `unstable`/`deprecated` markers can cause false assumptions if consumers treat presence as stable support.
- This is only **chunk 1/3**; schema is truncated mid-type (`"454"`), so full interpretation requires remaining chunks.

### Study notes
- Build a command→type map first (command name, arg-type, ret-type, features), then resolve only needed type IDs.
- Track architecture-specific deltas (especially s390x CPU/polarization, PV-related QOM entries) separately from generic QMP commands.
- When debugging capability regressions, compare this fixture against neighboring version fixtures (e.g., `8.1.x`, `8.2.x`, `8.3.x`) and focus on:
  - command presence/absence,
  - feature-flag changes,
  - migration/block job schema changes.
