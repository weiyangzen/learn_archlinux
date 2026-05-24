## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies` (chunk `00001/00003`)

### Purpose
This chunk is a recorded QMP session fixture used by libvirt tests to model QEMU `v11.0.0` capabilities on `s390x`.  
It captures:
- QMP handshake (`qmp_capabilities`)
- Version/target probing (`query-version`, `query-target`)
- A large `query-qmp-schema` result used for capability inference

### Important symbols/configuration observed
- Environment identity:
  - `qemu.major/minor/micro = 11.0.0`
  - `package = v11.0.0`
  - `arch = s390x`
- Core schema structure:
  - Commands/events/objects/enums represented via `meta-type`
  - Many argument/return types referenced by numeric string names (`"1"`, `"62"`, etc.)
- Feature annotations that matter to capability logic:
  - `features: ["unstable"]`
  - `features: ["deprecated"]`
  - `allow-oob: true` on some commands (e.g., migration/yank-related)
  - command feature flags like `json-cli`, `json-cli-hotplug`
- s390x-relevant signals present in this chunk:
  - `set-cpu-topology` (unstable)
  - `CPU_POLARIZATION_CHANGE` (unstable)
  - `query-s390x-cpu-polarization` (unstable)
  - `dump-skeys`
  - `SCLP_CPI_INFO_AVAILABLE` (unstable)

### Dependencies
- Depends on QEMU QMP schema shape for 11.0.0/s390x.
- Consumed by libvirt test code that parses QMP schema to compute feature/capability flags.
- Indirectly tied to libvirt’s capability gating logic for block, migration, CPU, device hotplug, networking, etc.

### Integration role
This fixture is effectively a golden input for parser/regression tests:
- Verifies libvirt can parse real-world, high-volume schema output.
- Ensures expected capability detection for this specific QEMU version/arch combination.
- Helps catch behavior drift when QEMU schema or libvirt parsers change.

### Risks
- High brittleness to schema drift:
  - command/type additions/removals
  - feature flag changes (`unstable`/`deprecated`)
  - ordering and naming differences
- Numeric type-name references are hard to review manually and can hide semantic changes.
- This is only chunk `1/3`; conclusions about full capability surface are incomplete until remaining chunks are analyzed.
- Chunk ends mid-definition (around enum/object set near `"431"`), so later symbols may alter interpretation.

### Study notes
- Treat this file as protocol-capture test data, not hand-authored API docs.
- For capability research, focus on:
  - command presence/absence
  - per-command `features`
  - architecture-specific command/event availability
- Cross-check with chunks `00002/00003` and `00003/00003` before finalizing any capability matrix.
