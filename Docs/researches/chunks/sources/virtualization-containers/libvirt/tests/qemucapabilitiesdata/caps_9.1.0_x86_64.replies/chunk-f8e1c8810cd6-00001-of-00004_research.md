## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies` (bytes `0-262144`)

### Purpose
This chunk is a recorded QMP session fixture used by libvirt tests to model QEMU capability probing for `qemu 9.1.0` on `x86_64`.  
It captures:
1. QMP handshake (`qmp_capabilities`)
2. Version/target detection (`query-version`, `query-target`)
3. Large `query-qmp-schema` response describing commands/events/types.

### Important Symbols and Configuration
- Session IDs follow libvirt-style request tagging (`libvirt-1`, `libvirt-2`, ...).
- Version identity is explicit:
  - `major=9`, `minor=1`, `micro=0`
  - `package="v9.1.0"`
- Architecture is explicit: `arch="x86_64"`.
- Core schema model is type-indexed (`"arg-type": "58"`, `"ret-type": "[179]"`, etc.) with meta-types:
  - `command`, `event`, `object`, `enum`, `array`, `builtin`, `alternate`.
- Many entries carry `features` markers like `deprecated` and `unstable` (important for filtering in capability logic).

### Dependency Surface
- Depends on QEMU QMP schema format and naming conventions.
- Consumed by libvirt test code that parses `.replies` fixtures to infer supported features/capabilities.
- Indirectly tied to libvirt capability-mapping logic across subsystems (block, migration, device hotplug, memory, display, security/TEE, etc.).

### Integration Role
- Acts as a golden snapshot for regression testing capability detection behavior.
- Encodes both command availability and argument/return structure, enabling tests to validate more than simple command presence.
- Architecture- and version-specific fixture likely compared against other fixtures for matrix coverage.

### Risks and Limitations
- This is chunk `1/4`; schema is incomplete here (ends mid-definition at enum `440`), so conclusions must be partial.
- Numeric type indirection is brittle for manual review; errors can hide in cross-references.
- `unstable`/`deprecated` entries can change between QEMU releases and cause fixture drift.
- Overfitting tests to exact schema details may make upgrades noisy if semantically compatible changes occur.

### Study Notes
- For full understanding, continue with remaining chunks and reconstruct full type graph.
- Pay special attention to:
  - block layer commands/types (`blockdev-*`, jobs, bitmaps),
  - migration capabilities/parameters,
  - object model/QOM commands,
  - security features (`SEV`, `SGX`) and newer CXL commands.
- Useful follow-up: diff this fixture against adjacent versions (e.g., 9.0.x/9.2.x) to isolate capability deltas that may require libvirt logic updates.
