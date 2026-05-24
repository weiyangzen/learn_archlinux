## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.replies` (chunk 1/3)

### Purpose
This chunk is a recorded QMP handshake/schema snapshot used by libvirt tests for **QEMU 10.0.0 on `s390x`**.  
It captures:
- session init (`qmp_capabilities`)
- version/target discovery (`query-version`, `query-target`)
- a large `query-qmp-schema` result that defines commands, events, enums, objects, alternates, and feature flags.

### Important symbols/configuration
- Version/arch anchors:
  - `qemu.major=10`, `minor=0`, `micro=0`
  - `package="v10.0.0"`
  - `arch="s390x"`
- Core schema pattern:
  - entries with `meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`
  - commands/events reference numeric type IDs (`arg-type`, `ret-type`) that are later defined as objects/enums.
- Capability shaping flags:
  - frequent `features: ["deprecated"]` and `features: ["unstable"]`
  - some commands marked `allow-oob: true`
- Notable s390x-related presence in this chunk:
  - `query-s390x-cpu-polarization`
  - `CPU_POLARIZATION_CHANGE`
  - `set-cpu-topology` (unstable)

### Dependencies
- Depends on QEMU’s QMP schema for this exact build/arch.
- Consumed by libvirt capability parsing tests (qemucapabilities data fixtures).
- Indirectly tied to libvirt’s feature detection logic across block, migration, device, network, display, memory, and CPU APIs.

### Integration role
This fixture acts as a **golden input** for regression tests: libvirt parses this reply stream to decide what QEMU features are available on `s390x` for 10.0.0.  
If parser behavior changes, this file helps validate compatibility expectations without requiring a live QEMU process.

### Risks
- **Snapshot brittleness**: command lists/types can drift across QEMU versions, causing test breakage.
- **Partial-chunk risk**: this is chunk 1/3 and ends mid-schema; conclusions about full coverage must wait for chunks 2/3.
- **Opaque numeric typing**: heavy use of numeric type names increases maintenance/debug cost.
- **Unstable/deprecated entries**: tests may accidentally rely on interfaces that are not durable.

### Study notes
- Treat this as structured API metadata, not runtime behavior evidence.
- For analysis, group commands by subsystem (block/migration/device/network/etc.) and track feature flags per command.
- Verify in later chunks whether additional arch-specific or security/accel capabilities are defined before finalizing capability mapping assumptions.
