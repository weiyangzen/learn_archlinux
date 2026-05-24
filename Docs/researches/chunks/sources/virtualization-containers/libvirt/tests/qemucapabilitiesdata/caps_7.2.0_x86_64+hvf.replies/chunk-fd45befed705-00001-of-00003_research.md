## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies` (00001/00003)

### Purpose
This chunk is a captured QMP conversation fixture used by libvirt tests to model capabilities for a specific QEMU build (`v7.2.0`, `x86_64`, `+hvf` in filename).  
It includes:
- QMP handshake (`qmp_capabilities`)
- Basic identity queries (`query-version`, `query-target`)
- A very large `query-qmp-schema` reply that defines supported commands/events/types.

### Important symbols / configuration
- Early concrete identity data:
  - `qemu`: `major=7`, `minor=2`, `micro=0`
  - `package`: `v7.2.0`
  - target `arch`: `x86_64`
- Schema is type-indexed (stringified numeric IDs like `"175"`, `"291"`) and uses `meta-type` values:
  - `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`
- Capability markers in schema entries:
  - `"features": ["unstable"]`
  - `"features": ["deprecated"]`
  - command flags like `"allow-oob": true` (e.g., migration/yank-related commands)
- Broad command surface appears in this chunk: block layer, migration, chardev, netdev, display/VNC/SPICE, memory/NUMA, TPM/SEV/SGX, object/QOM APIs.

### Dependencies
- Depends on QEMU’s QMP schema shape and naming for 7.2.0.
- Consumed by libvirt test code that parses QMP replies into internal capability flags.
- Implies JSON parsing and schema-walking logic that interprets:
  - command presence/absence
  - feature annotations (`deprecated`/`unstable`)
  - enum/object/alternate type links.

### Integration role
- Acts as a regression fixture in `qemucapabilitiesdata`: libvirt can validate capability detection without launching real QEMU.
- Enables deterministic tests for platform/version-specific capability matrices (here: `x86_64 + hvf` variant).

### Risks
- Fixture drift risk: QEMU schema evolves; stale fixtures can hide parser regressions or cause false failures.
- Numeric type-ID indirection increases parser fragility if assumptions about ordering/ID stability leak into logic.
- This is only chunk 1/3 and ends mid-structure; conclusions must avoid assuming full-file completeness.
- Presence of commands in schema does not equal runtime usability in every launch/configuration.

### Study notes
- Focus review on how libvirt maps:
  - command names + feature flags to capability bits
  - migration-related enums/capabilities (`query-migrate*`, migration status/capability enums)
  - block job/status models (rich set of block/job commands/events)
- Validate test expectations around `deprecated` vs replacement commands (`drive-*` vs `blockdev-*` patterns).
- In later chunks, confirm whether additional schema sections/events alter feature inference for this fixture.
