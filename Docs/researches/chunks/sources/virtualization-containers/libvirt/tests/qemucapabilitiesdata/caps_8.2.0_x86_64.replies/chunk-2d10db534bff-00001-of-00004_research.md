## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies` (chunk `chunk-2d10db534bff-00001-of-00004`)

**Purpose**
- Test fixture capturing a QMP session used by libvirt capability detection for QEMU `8.2.0` on `x86_64`.
- Encodes deterministic request/response pairs (`qmp_capabilities`, `query-version`, `query-target`, `query-qmp-schema`) so tests can validate parsing logic without launching real QEMU.

**Important symbols / configuration in this chunk**
- Handshake IDs (`libvirt-1`, `libvirt-2`, etc.) show expected command ordering.
- Version anchor:
  - `qemu.major=8`, `minor=2`, `micro=0`
  - `package="v8.2.0"`
  - `arch="x86_64"`
- Core payload is the large `query-qmp-schema` return:
  - `meta-type` entries: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Numeric type indirection (`"arg-type": "58"`, `"ret-type": "176"`) with later definitions.
  - Feature markers (`deprecated`, `unstable`, `allow-oob`, command feature flags like `json-cli`).
- Capability surface spans many subsystems already in this chunk: block layer, migration, netdev/chardev, device hotplug, memory/NUMA, security (`sev`, `sgx`), display (`vnc`, `spice`), tracing, stats, CXL injection, etc.

**Dependencies**
- Depends on QMP schema format stability and libvirt’s schema parser/normalizer logic.
- Depends on libvirt test harness that replays `.replies` files in `qemucapabilitiesdata`.
- Implicit dependency on architecture/version-specific QEMU command availability.

**Integration role**
- Serves as ground truth input for libvirt’s capability matrix generation for one QEMU/arch tuple.
- Helps gate regressions in how libvirt infers support, deprecations, unstable knobs, and command signatures.

**Risks / pitfalls**
- High drift risk: QMP schema changes between QEMU releases; fixture can become outdated.
- Numeric type references are brittle for manual review and easy to mismatch if regenerated incorrectly.
- `deprecated`/`unstable` features can cause false assumptions if tests treat presence as stable support.
- This is only chunk 1/4; schema is truncated here (ends mid-definition around enum `437`), so conclusions must remain partial.

**Study notes**
- Best read strategy: first map command/event names by subsystem, then resolve referenced type IDs only where libvirt capability logic actually consumes them.
- Track fields that usually affect capability gating: command presence, enum values, feature tags, and arch/version markers.
- For follow-up chunks, verify continuation of type table and whether any late definitions alter interpretation of early commands.
