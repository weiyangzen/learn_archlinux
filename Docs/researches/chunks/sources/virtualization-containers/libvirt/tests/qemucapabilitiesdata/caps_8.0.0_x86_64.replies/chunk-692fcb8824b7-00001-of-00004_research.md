## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies` (chunk 1/4)

### Purpose
This chunk is a recorded QMP conversation fixture for libvirt tests, targeting **QEMU 8.0.0** on **x86_64**. It captures:
- session setup (`qmp_capabilities`)
- version/target probing (`query-version`, `query-target`)
- a large `query-qmp-schema` response used for capability introspection.

### Important symbols / configuration seen
- Version identity:
  - `qemu.major=8`, `minor=0`, `micro=0`
  - `package="v8.0.0"`
  - `arch="x86_64"`
- QMP schema model:
  - entries with `meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`
  - command/event signatures via `arg-type` and `ret-type` numeric IDs (e.g., `"ret-type": "174"` for `query-version`)
- Feature markers present in schema:
  - `deprecated` (e.g., `drive-backup`, old args like `device` in some blockdev commands)
  - `unstable` (many `x-*` commands)
  - `allow-oob` on selected commands (`migrate-recover`, `migrate-pause`, `yank`, `query-yank`)
- Large capability surface visible: block layer, jobs, migration, networking, chardev, display, crypto/SEV/SGX, memory hotplug, tracing, QOM/object model, stats, etc.

### Dependencies
- Depends on QEMU QMP protocol semantics and exact schema shape for v8.0.0 x86_64.
- Consumed by libvirt’s qemu capability parsing/tests (inferred from directory and fixture format).
- Implicitly tied to JSON parser behavior and stable command/event/type naming in QMP.

### Integration role
- Acts as a deterministic offline test input so capability detection logic can run without launching real QEMU.
- Bridges raw QMP schema to libvirt internal feature flags/behavior gates (e.g., migration/block feature availability, deprecated-path handling).

### Risks
- High churn risk: QMP schema changes across QEMU versions can invalidate expectations.
- `unstable` and `deprecated` features are especially fragile for long-term test stability.
- Numeric type indirection (`"176"`, `"299"`, etc.) is hard to review manually and easy to mis-map.
- This is only chunk 1/4; conclusions about full fixture coverage must remain provisional.

### Study notes
- Read this as a graph:
  1. command/event entry → `arg-type`/`ret-type` ID
  2. ID resolved in later `object`/`enum` definitions
- Prioritize command families most relevant to libvirt capability gates:
  - migration (`migrate-*`, `query-migrate-*`)
  - block/job APIs (`blockdev-*`, `query-block*`, `job-*`)
  - machine/CPU/memory topology queries.
- Track `features` arrays (`deprecated`, `unstable`, special flags) since they often drive conditional logic in capability code.
