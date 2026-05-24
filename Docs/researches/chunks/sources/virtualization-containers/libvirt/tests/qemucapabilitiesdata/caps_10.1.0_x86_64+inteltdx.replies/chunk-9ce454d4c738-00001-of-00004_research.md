### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.replies` (CHUNK `00001/00004`)

**Purpose**
- Captured QMP conversation fixture used by libvirt capability tests.
- Establishes a deterministic baseline for QEMU `v10.1.0` on `x86_64` (Intel TDX variant) by recording `qmp_capabilities`, `query-version`, `query-target`, and a large `query-qmp-schema` response.

**Important symbols / configuration seen in this chunk**
- Version/target identity:
  - `package: "v10.1.0"`
  - `qemu.major/minor/micro: 10.1.0`
  - `arch: "x86_64"`
- Massive QMP schema inventory:
  - `meta-type` entries for `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Feature annotations include `unstable`, `deprecated`, `allow-oob`.
- Confidential-computing-related markers visible here:
  - `qom-type` includes `tdx-guest` (object-add schema variants).
  - `GUEST_PANICKED` info alternate includes `type: "tdx"`.
  - Also includes `sev-*` and `sgx-*` queries, showing cross-technology capability surface.

**Dependencies**
- Depends on QEMU QMP protocol/schema shape for 10.1.0.
- Consumed by libvirt test machinery that parses `.replies` fixtures to infer/validate qemu capabilities.
- Indirectly tied to libvirt qemu capability probing logic and feature gating tables.

**Integration role**
- Acts as a golden input for regression tests: if libvirt capability parsing changes, this fixture verifies expected behavior for this exact QEMU/arch/security-profile combination.
- Helps ensure libvirt handles mixed stable/unstable/deprecated QMP items consistently.

**Risks / fragility**
- High churn risk: QMP schema evolves frequently; fixture can become stale across QEMU updates.
- Numeric type IDs (`"1"`, `"184"`, etc.) are dense and brittle for manual review; semantic meaning comes from cross-references.
- Presence of `unstable` and `deprecated` features can cause ambiguous expectations if parser policy changes.
- This is only chunk 1/4; conclusions about full capability coverage are incomplete until remaining chunks are read.

**Study notes**
- Treat this file as a protocol snapshot, not source logic.
- For analysis, focus on:
  - command/event presence,
  - feature tags (`unstable`/`deprecated`),
  - security-related object/enum variants (`tdx-guest`, panic info types),
  - migration/block/network capability surfaces.
- Next chunks are needed to confirm full schema tail and any additional TDX-specific indicators.
