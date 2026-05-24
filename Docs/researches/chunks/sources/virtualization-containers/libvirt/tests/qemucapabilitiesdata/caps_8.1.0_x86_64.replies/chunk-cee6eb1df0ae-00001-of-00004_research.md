## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies` (bytes 0–262144)

### Purpose
- Test fixture capturing a QMP conversation for QEMU `8.1.0` on `x86_64`.
- Starts with protocol bootstrap (`qmp_capabilities`) and then dumps capability metadata via `query-version`, `query-target`, and especially `query-qmp-schema`.

### Important symbols / configuration visible in this chunk
- QMP handshake flow:
  - request `qmp_capabilities` → empty success return.
  - `query-version` → `{ major: 8, minor: 1, micro: 0, package: "v8.1.0" }`.
  - `query-target` → `{ arch: "x86_64" }`.
- Main schema payload (`query-qmp-schema`) contains:
  - `command`/`event` entries with `arg-type`, `ret-type`, optional `features`, optional `allow-oob`.
  - Large type graph with numeric type names (`"0"`, `"1"`, …), arrays (`"[17]"`), enums, alternates, objects, tagged unions.
- Feature annotations that matter for capability logic:
  - `deprecated`, `unstable`, command feature tags (e.g., `json-cli`, `json-cli-hotplug`), and OOB support (`allow-oob`).

### Dependencies
- Depends on QEMU’s QMP schema format and naming for this exact version/arch.
- Consumed by libvirt test code that parses QMP replies to derive `qemu` capability flags (not shown in this chunk).

### Integration role
- Acts as a golden-input dataset for libvirt capability-detection tests.
- Provides version-pinned, reproducible schema data so parser behavior can be regression-tested without live QEMU.

### Risks / gotchas
- Numeric type IDs are opaque and version-specific; parser assumptions about stable numbering are risky.
- `deprecated`/`unstable` markers require careful gating in capability logic.
- Schema drift between QEMU versions can silently alter command/type presence and break expectations.
- This is only chunk `1/4`; conclusions about full schema coverage must be deferred until remaining chunks are reviewed.

### Study notes
- For understanding libvirt capability extraction, prioritize:
  - how commands/events are mapped to feature flags,
  - handling of optional fields/defaults,
  - handling of unstable/deprecated markers,
  - OOB-capable commands.
- Next step for full analysis: inspect chunks `2/4`–`4/4` and correlate with the test parser assertions.
