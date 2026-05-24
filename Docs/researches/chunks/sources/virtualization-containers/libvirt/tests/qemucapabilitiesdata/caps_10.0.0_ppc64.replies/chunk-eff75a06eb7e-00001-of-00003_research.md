## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_ppc64.replies` (chunk 1/3)

### Purpose
- This is a **recorded QMP reply fixture** used by libvirt tests to emulate a QEMU 10.0.0 monitor session for `ppc64`.
- It captures early capability probing flow: `qmp_capabilities` -> `query-version` -> `query-target` -> `query-qmp-schema`.
- Main value is deterministic capability discovery without launching real QEMU during tests.

### Important symbols/configuration in this chunk
- Version/target identity:
  - `qemu.major=10`, `minor=0`, `micro=0`, `package="v10.0.0"`
  - `arch="ppc64"`
- Schema backbone:
  - Large `query-qmp-schema` response with `meta-type` entries: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Numeric type indirection (`"arg-type": "58"`, `"ret-type": "[182]"`, etc.) defines cross-linked schema graph.
- Feature annotations used by capability logic:
  - `"unstable"`, `"deprecated"`, `"allow-oob"`, `"json-cli"`, `"json-cli-hotplug"`, etc.
- Broad subsystem coverage appears in this chunk:
  - Block layer/job APIs, migration, object/QOM, device hotplug, network, VNC/display, memory/NUMA, tracing, TPM, stats, virtio debug, CXL injection commands.

### Dependencies
- Depends on QEMU QMP schema conventions and command naming/feature tagging.
- Consumed by libvirt’s qemu capability test framework (fixture reader + capability parser).
- Implicitly tied to architecture-specific QEMU build surface (`ppc64` command/type availability).

### Integration role
- Acts as a **golden input** for regression tests in `libvirt/tests/qemucapabilitiesdata`.
- Lets libvirt validate:
  - capability detection,
  - command availability gating,
  - handling of deprecated/unstable features,
  - architecture/version-specific behavior.
- Helps prevent unintended parser regressions when libvirt or QEMU schema handling changes.

### Risks / fragility
- Highly brittle to QEMU schema drift (new/removed commands, changed feature tags, reordered/generated type IDs).
- Numeric type IDs are opaque and order-sensitive; parser assumptions can silently break.
- Deprecated/unstable flags can change between QEMU releases, affecting test expectations.
- This is only chunk 1/3 and ends mid-definition, so conclusions about full schema coverage must wait for later chunks.

### Study notes
- Treat this file as protocol data, not hand-authored logic.
- For analysis, prioritize:
  - top-level command/event presence,
  - feature flags,
  - architecture/version markers,
  - key domains (block/migration/device/memory/network).
- When reviewing subsequent chunks, verify completion of type graph and any ppc64-specific machine/CPU capability details.
