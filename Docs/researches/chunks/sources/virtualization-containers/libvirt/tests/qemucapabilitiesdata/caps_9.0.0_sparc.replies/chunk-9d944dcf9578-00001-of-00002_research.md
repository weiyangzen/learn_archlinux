## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_sparc.replies` (chunk 1/2)

**Purpose**
- Captured QMP request/response transcript used as test fixture data for libvirt capability detection.
- Establishes baseline capabilities for `qemu-system-sparc` at version `9.0.0` (`package: qemu-9.0.0-1.fc40`).

**Important symbols / configuration observed**
- Handshake flow: `qmp_capabilities` → `query-version` → `query-target` → `query-qmp-schema`.
- Architecture marker: `"arch": "sparc"`.
- Schema entries use `meta-type` (`command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`) plus numeric type indirection (`"arg-type": "58"`, `"ret-type": "[180]"`, etc.).
- Feature markers are explicit and test-relevant:
- `"features": ["deprecated"]` on legacy interfaces (`drive-backup`, `nbd-server-add/remove`, etc.).
- `"features": ["unstable"]` on `x-*` commands/types.
- `allow-oob: true` appears on selected commands (`migrate-recover`, `migrate-pause`, `yank`, `query-yank`).
- Broad command surface present in this chunk: block layer, jobs, NBD/export, chardev/netdev, display/VNC/SPICE, migration, QOM/device hotplug, memory/NUMA, tracing/stats, virtio debug, CXL injection.

**Dependencies**
- Depends on QEMU QMP schema output format and command naming for QEMU 9.0.0.
- Depends on libvirt test harness/parser that consumes `.replies` fixtures under `tests/qemucapabilitiesdata/`.
- Distro build identity (`fc40`) is embedded, which may matter if tests compare literal payloads.

**Integration role**
- Acts as a golden input for libvirt’s qemu capability probing logic.
- Lets tests verify parsing of:
- Version/arch identity.
- Command/event availability.
- Deprecated/unstable/oob feature flags.
- Complex schema typing via indirect numeric type references.

**Risks / gotchas**
- This is only chunk 1/2; schema is truncated mid-type (`name: "448"`), so full type graph is not visible here.
- Numeric type IDs are opaque and brittle for manual reasoning; consumers must resolve references correctly.
- Presence of unstable/deprecated entries can cause false assumptions if not filtered by policy.
- Arch-specific capability differences (sparc vs x86/aarch64) can break generic expectations.

**Study notes**
- Read this file as a schema snapshot, not runtime behavior.
- For capability diffs, focus on command/event names and `features` fields rather than numeric type IDs.
- Correlate with chunk 2/2 to complete missing tail types/enums before drawing conclusions about full support matrix.
