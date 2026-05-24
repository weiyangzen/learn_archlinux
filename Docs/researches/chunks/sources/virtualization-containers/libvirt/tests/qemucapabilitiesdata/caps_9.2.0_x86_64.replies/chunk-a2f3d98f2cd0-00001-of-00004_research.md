## CHUNK: `caps_9.2.0_x86_64.replies` (partial, 0–262144 bytes)

**File:** [sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies)

### Purpose
This chunk is a recorded QMP transcript used as test fixture data for libvirt capability probing against QEMU `v9.2.0` on `x86_64`. It captures:
1. QMP session bootstrap (`qmp_capabilities`)
2. Version/arch discovery (`query-version`, `query-target`)
3. Large `query-qmp-schema` response used to infer available commands, events, and types.

### Important symbols/configuration in this chunk
- Request IDs: `libvirt-1`..`libvirt-4` indicate deterministic command ordering in the fixture.
- Version pin: `major=9`, `minor=2`, `micro=0`, `package="v9.2.0"`.
- Target arch pin: `arch="x86_64"`.
- Schema model:
  - `meta-type` categories: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Many type refs are numeric (`"arg-type": "58"`, `"ret-type": "177"`), so parsers must resolve indirection correctly.
- Capability/compat hints appear inline via `features`, e.g. `deprecated`, `unstable`, `allow-oob`, plus per-member feature flags.

### Dependencies
- QEMU QMP schema format and semantics (command/event/type graph).
- libvirt test logic that consumes `qemucapabilitiesdata/*.replies` golden files.
- JSON stability assumptions in parser code (especially around optional/default fields and feature annotations).

### Integration role
This fixture is a compatibility contract for libvirt’s QEMU capability detection path. It validates that libvirt interprets a real schema snapshot for a specific QEMU build/arch and maps it into internal capability flags used by higher-level domain/device/migration logic.

### Risks
- High brittleness to upstream QEMU schema churn (new/removed commands, changed feature flags, renamed members).
- Numeric type identifiers reduce readability and can hide parser regressions if type-resolution logic is weak.
- Deprecated/unstable entries are present; tests may accidentally lock in behavior that should be gated.
- This is chunk `1/4`; analysis is incomplete until later chunks confirm full schema closure.

### Study notes
- Key capability domains already visible: block layer, migration, device hotplug/QOM, memory/NUMA, networking, display, security (`SEV`, `SGX`), and debug/`x-` unstable interfaces.
- Good follow-up check in later chunks: whether all referenced type IDs are defined and whether libvirt intentionally ignores unstable/deprecated surface area.

