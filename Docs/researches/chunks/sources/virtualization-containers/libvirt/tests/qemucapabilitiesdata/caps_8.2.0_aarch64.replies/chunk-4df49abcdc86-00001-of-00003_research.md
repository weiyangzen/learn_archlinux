## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies` (chunk 1/3)

**Purpose**
- Test fixture capturing a QMP session used by libvirt capability probing tests for QEMU `v8.2.0` on `aarch64`.
- Encodes deterministic request/response pairs (`qmp_capabilities`, `query-version`, `query-target`, `query-qmp-schema`) so libvirt can parse capabilities without launching a real QEMU during tests.

**Important symbols/configuration in this chunk**
- Handshake and identity:
- `query-version` returns `major=8, minor=2, micro=0`, package `v8.2.0`.
- `query-target` returns `arch: aarch64`.
- Core payload is `query-qmp-schema`:
- Large catalog of QMP `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
- Uses numeric type names (`"0"`, `"1"`, …) as internal schema IDs; commands/events reference them via `arg-type`/`ret-type`.
- Capability semantics exposed via flags:
- `features: ["deprecated"]` and `features: ["unstable"]` mark API stability.
- `allow-oob: true` appears on selected commands (`migrate-recover`, `migrate-pause`, `yank`, `query-yank`), relevant for out-of-band handling.
- Domain coverage visible in this chunk: block layer, migration, device hotplug, CPU/memory, network, VNC/display, chardev, QOM/object model, stats, CXL injection, dirty-rate controls, etc.

**Dependencies**
- Depends on QEMU’s QMP schema format and command namespace at 8.2.0.
- Consumed by libvirt test code that parses `.replies` fixtures (likely qemu capability detection/parsing logic).
- Implicit dependency on stable ordering/content of schema entries for test expectations.

**Integration role**
- Serves as golden input for regression tests: verifies libvirt maps QMP schema into internal capability flags and behavior gates for `aarch64`.
- Helps ensure architecture/version-specific behavior is preserved across parser changes.

**Risks**
- High churn surface: QMP schema changes between QEMU versions can invalidate fixture-based assertions.
- Numeric type IDs are opaque and order-sensitive; parser bugs can hide if tests overfit to specific ID positions.
- `deprecated`/`unstable` features can cause fragile assumptions if treated as hard capabilities.
- This is partial data (`chunk 1/3`): conclusions about full capability set are incomplete until remaining chunks are reviewed.

**Study notes**
- Treat this file as protocol evidence, not hand-authored logic.
- When comparing versions, focus on:
- Added/removed commands/events.
- Feature-tag changes (`deprecated`, `unstable`).
- Argument/return type shape changes for migration/block/hotplug paths most likely to affect libvirt behavior.
