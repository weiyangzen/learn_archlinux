### CHUNK `chunk-f2f78b92fa59-00001-of-00003`  
Source: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies` (partial)

- **Purpose**
  - Captured QMP transcript fixture used by libvirt tests to emulate capability probing against QEMU.
  - This chunk shows the probe sequence and the beginning of a very large `query-qmp-schema` response for an ARM target.

- **Important symbols / configuration observed**
  - Handshake flow: `qmp_capabilities` → `query-version` → `query-target` → `query-qmp-schema`.
  - Version identity: QEMU `8.2.0`, package string `qemu-8.2.0-7.fc39`.
  - Target architecture reported by QMP: `arch: "arm"`.
  - Schema encodes command/event/type catalog with `meta-type` values (`command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`).
  - Heavy use of feature flags in schema entries: `deprecated`, `unstable`, `allow-oob`, plus command-level features like `json-cli`, `json-cli-hotplug`, `dynamic-auto-read-only`, `fdset`.
  - Type references are mostly numeric string IDs (`"arg-type": "58"`, `"ret-type": "176"`), then resolved later by object/enum definitions in the same schema.

- **Dependencies**
  - Depends on QMP JSON schema format stability for QEMU 8.2.0.
  - Consumed by libvirt’s qemu capability parsing test pipeline (fixture-driven, no live QEMU required in test).
  - Implicit dependency on architecture-specific QMP surface (ARM-specific behavior/features vs other arch fixtures).

- **Integration role in repo**
  - Acts as a golden input for regression tests of libvirt capability detection logic.
  - Validates that libvirt interprets command availability, feature flags, and schema types exactly as expected for this QEMU build/arch combination.

- **Risks / fragility**
  - Numeric schema type IDs and ordering are brittle across QEMU updates; minor schema churn can break fixture comparisons.
  - Distro-tagged package string (`fc39`) can couple tests to build provenance if over-asserted.
  - Presence of `deprecated`/`unstable` features increases churn risk and parser edge-case burden.
  - This is only chunk 1/3; conclusions about full command/type coverage are incomplete until remaining chunks are reviewed.

- **Study notes**
  - Track ARM-relevant capabilities in later chunks (e.g., GIC, migration, memory/hotplug details) and how libvirt maps them into internal capability bits.
  - Verify how parser handles:
    - `allow-oob` commands and `oob` capability exposure.
    - Deprecated command aliases (`device` vs `id`, legacy block/migration fields).
    - Unstable `x-*` commands without enabling false-positive capabilities.
  - Compare with sibling fixtures for other QEMU versions/architectures to identify which capabilities are version-gated vs arch-gated.
