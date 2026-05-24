## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.replies` (chunk `0-262144`)

### Purpose
Captured QMP conversation fixture for libvirt capability detection tests against **QEMU 10.0.0**, target **x86_64**, with AMD SEV-related support in scope.  
This chunk shows startup probing (`qmp_capabilities`, `query-version`, `query-target`) and a very large `query-qmp-schema` response.

### Important symbols / configuration in this chunk
- Version/target identity:
  - `qemu.major=10`, `minor=0`, `micro=0`
  - `package="v10.0.0"`
  - `arch="x86_64"`
- Capability surface is represented via QMP schema entries (`meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`).
- Security/TEE-relevant commands/types present:
  - `query-sev`, `query-sev-capabilities`, `query-sev-launch-measure`
  - `sev-inject-launch-secret`, `query-sev-attestation-report`
  - `query-sgx`, `query-sgx-capabilities`
  - `object-add` variants include `sev-guest` and `sev-snp-guest`
- Schema includes `features` flags such as `deprecated`, `unstable`, and command attributes like `allow-oob`.
- Heavy use of numeric type indirection (`"arg-type": "253"`, `"ret-type": "250"`, etc.) linking commands/events to later object/enum definitions.

### Dependencies
- Depends on QMP schema shape and naming conventions used by QEMU.
- Consumed by libvirt test code that parses these canned replies to derive capability flags.
- Implicitly tied to the `qemucapabilitiesdata` test framework and expected parser behavior for command/event/type metadata.

### Integration role
- Acts as a golden input for regression tests of libvirt’s QEMU capability probing logic.
- Validates that libvirt maps available QMP commands/types/features to internal capabilities for this specific QEMU+arch profile (notably SEV/SNP-related paths).

### Risks / caveats
- Fixture drift risk: QEMU schema changes can break tests even if runtime behavior is acceptable.
- Numeric type IDs are dense and fragile for manual review; easy to misread cross-references.
- `deprecated`/`unstable` features are present; tests must avoid treating them as stable guarantees.
- This is a **partial chunk** and ends mid-schema (truncated near migration capability enum), so conclusions must exclude unseen tail content.

### Study notes
- Read this fixture as a probe transcript, not as executable config.
- Best review order:
  1. Handshake/version/arch lines.
  2. Command list for feature presence.
  3. Type definitions for argument/return semantics.
- For SEV-focused analysis, prioritize type chain around:
  - `query-sev*` command entries
  - object `250/252/253/255` structures
  - `object-add` QOM variants containing `sev-guest` and `sev-snp-guest`.
