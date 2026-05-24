### CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64.replies` (0-262144)

**Purpose**
- Captures a recorded QMP session fixture for libvirt tests against QEMU `10.1.0` on `x86_64`.
- Establishes baseline capability discovery flow: `qmp_capabilities` -> `query-version` -> `query-target` -> `query-qmp-schema`.
- Provides a large schema snapshot that libvirt can parse to derive feature/capability support.

**Important symbols/configuration**
- Session IDs (`libvirt-1..4`) show deterministic request/response ordering used by tests.
- Version/arch anchors:
  - `qemu.major=10, minor=1, micro=0`, `package="v10.1.0"`
  - `arch="x86_64"`
- `query-qmp-schema` return is the core payload:
  - `meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`
  - Heavy use of numeric type aliases (`"arg-type": "60"`, `"ret-type": "182"`, etc.) that cross-reference later schema entries.
- Feature annotations in commands/types are important for capability logic:
  - `"deprecated"` (e.g., `drive-backup`, some `block-job-*`)
  - `"unstable"` (many `x-*` commands)
  - `"allow-oob": true` on selected commands (`migrate-recover`, `yank`, etc.)

**Dependencies**
- QMP JSON protocol semantics and QEMU’s schema format.
- libvirt test/parser code that consumes this fixture (capability extraction logic).
- Cross-chunk continuity: this chunk ends mid-schema (truncated at type `423`), so type resolution depends on later chunks.

**Integration role**
- Acts as golden input for regression tests of libvirt’s QEMU capability detection layer.
- Helps verify handling of modern QEMU surfaces: block graph, migration knobs, confidential computing (`SEV`/`SGX`), CXL, virtio debug/status, etc.
- Encodes compatibility pressure points (deprecated vs newer commands) that libvirt must map correctly.

**Risks**
- Large, dense fixture is fragile to upstream QEMU schema churn.
- Numeric type indirection makes manual review/error detection difficult.
- Mis-handling `deprecated`/`unstable` markers can cause incorrect capability gating.
- Partial-chunk reading risk: conclusions about full type graph are incomplete until chunks 2-4 are reviewed.

**Study notes**
- Prioritize tracing how libvirt maps:
  - block APIs (`drive-backup` vs `blockdev-backup`, block job lifecycle commands/events),
  - migration parameters/capabilities,
  - security/confidential-guest queries (`query-sev*`, `query-sgx*`).
- Validate whether parser logic depends on command presence only, or also on per-command feature flags.
- When reviewing next chunks, complete unresolved type chains starting at late entries (cutoff at `423`).
