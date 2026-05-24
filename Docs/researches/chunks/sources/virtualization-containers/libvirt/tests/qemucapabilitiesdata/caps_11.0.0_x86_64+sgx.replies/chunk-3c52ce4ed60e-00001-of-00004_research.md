## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies` (bytes 0–262144)

### Purpose
- Test fixture capturing a **QMP session transcript** for `qemu-system-x86_64` version **11.0.0** (`package: v11.0.0`) with target arch `x86_64`.
- Used by libvirt capability tests to validate how libvirt parses QEMU-exposed capabilities, commands, events, and schema types without requiring a live QEMU instance.

### Important symbols / configuration in this chunk
- Initial handshake commands and replies:
  - `qmp_capabilities`
  - `query-version` → `{major: 11, minor: 0, micro: 0}`
  - `query-target` → `x86_64`
  - `query-qmp-schema` → massive schema array
- Schema structure is type-indexed (e.g., `"ret-type": "262"`, `"arg-type": "181"`) and mixes:
  - `meta-type: command | event | object | enum | array | builtin | alternate`
- Capability-relevant commands visible here include:
  - `query-sgx`, `query-sgx-capabilities` (type `262`)
  - `query-sev*` family
  - migration/block/net/device/QOM/memory/cpu query and control commands
- Feature flags embedded in schema:
  - `"unstable"` and `"deprecated"` markers (important for libvirt filtering/compat logic).
- SGX-related evidence in this chunk:
  - SGX query commands present.
  - SGX-related memory device variant appears (`"sgx-epc"` in `query-memory-devices` type variants).

### Dependencies
- Depends on QEMU QMP schema format and naming conventions for 11.0.0.
- Consumed by libvirt test code that parses `.replies` fixtures in `tests/qemucapabilitiesdata`.
- Implicit dependency on libvirt’s capability inference rules (which commands/events/types imply support bits).

### Integration role
- Acts as a **golden snapshot** for regression testing of capability detection on a specific QEMU+arch profile (`11.0.0`, `x86_64`, SGX-capable schema).
- Lets libvirt compare parser output against expected capabilities across releases.

### Risks
- **Schema drift risk**: any upstream QEMU rename/retype/order change can invalidate assumptions in parser/tests.
- **Readability/maintainability risk**: numeric type indirection (`"262"`, `"425"`, etc.) is hard to review manually.
- **Feature-state risk**: unstable/deprecated commands may be accidentally treated as stable capabilities if parser logic is loose.
- **Partial-view risk**: this chunk ends mid-schema (truncated at enum `425`), so conclusions must be limited to visible portion.

### Study notes
- For analysis, prioritize command names over numeric type IDs; IDs are schema-local wiring.
- SGX detection path should be cross-checked against:
  - presence of `query-sgx*` commands,
  - SGX-related memory device variants (`sgx-epc`),
  - returned SGX capability object shape (`sgx`, `sgx1`, `sgx2`, `flc`, `sections`).
- Build a quick command/feature extraction pass (name + feature tags) to compare fixtures across QEMU versions.
