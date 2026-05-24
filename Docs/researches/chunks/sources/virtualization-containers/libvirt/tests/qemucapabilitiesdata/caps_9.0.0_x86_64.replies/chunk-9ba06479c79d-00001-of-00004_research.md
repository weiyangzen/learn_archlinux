## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies` (chunk 1/4)

**Purpose**
- Test fixture capturing a QMP conversation and schema snapshot for **QEMU 9.0.0** on **x86_64**.
- Likely used by libvirt capability-detection tests to validate parsing and feature gating against a fixed, reproducible reply set.

**Important symbols / configuration**
- Handshake flow: `qmp_capabilities` → `query-version` → `query-target` → `query-qmp-schema`.
- Version pin in data: `major=9, minor=0, micro=0`, package `v9.0.0`, arch `x86_64`.
- Schema entries use compact typed indirection (`arg-type`, `ret-type` numeric IDs) plus `meta-type` (`command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`).
- Feature annotations are critical: `deprecated`, `unstable`, and `allow-oob` (e.g., for migration/yank-related commands).

**Dependencies**
- Depends on QMP JSON schema conventions and QEMU’s command/event/type model.
- Consumed by libvirt test code under `qemucapabilitiesdata` (capability parser / probe emulation).

**Integration role**
- Acts as a “golden” capability source so libvirt can test behavior without launching real QEMU.
- Supports regression coverage for command availability, migration/block feature flags, and API evolution handling.

**Risks**
- Highly brittle to upstream schema/order changes between QEMU releases.
- Numeric type-ID graph is dense; parser bugs can mis-map `arg-type`/`ret-type`.
- Mixed stable/unstable/deprecated APIs increase false positives if tests don’t separate policy from presence.

**Study notes**
- This chunk is only a partial file view (1/4); type definitions are truncated mid-enum (`name: "436"`).
- Next chunks should be used to complete type graph resolution and confirm full command/event coverage.
