## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.replies` (chunk `00001/00003`)

- **Purpose**
  - Test fixture capturing a real QMP session for `qemu-system-riscv64` version `9.1.0` (`query-version`, `query-target`, then a large `query-qmp-schema` dump).
  - Used as deterministic input for libvirt capability parsing tests.

- **Important symbols / configuration in this chunk**
  - Handshake sequence: `qmp_capabilities` -> `{}` success.
  - Version pin: `major=9`, `minor=1`, `micro=0`, `package="v9.1.0"`.
  - Target arch pin: `arch="riscv64"`.
  - Schema model: commands/events/objects/enums/arrays/alternates with cross-references (`arg-type`, `ret-type`) via numeric type IDs (`"58"`, `"[196]"`, etc.).
  - Capability qualifiers present in schema entries:
    - `features: ["deprecated"]`
    - `features: ["unstable"]`
    - `allow-oob: true` on selected commands.

- **Dependencies**
  - QEMU QMP schema shape for 9.1.0 on riscv64.
  - Libvirt test code that replays/parses `.replies` fixtures under `qemucapabilitiesdata`.
  - Implicit dependency on stable fixture formatting (JSON objects in transcript order).

- **Integration role**
  - Provides the raw source-of-truth surface for what libvirt should consider available on this QEMU+arch combo.
  - Helps guard regressions in feature detection across QEMU releases and architectures.

- **Risks / fragility**
  - Numeric type IDs are positional and opaque; any QEMU schema reorder can cause large diffs without semantic change.
  - `unstable`/`deprecated` entries can be misinterpreted if test logic does not filter correctly.
  - This is only chunk 1/3; schema is incomplete here (ends mid-definition), so full capability coverage cannot be concluded from this chunk alone.

- **Study notes**
  - Trace command capability by following: command -> `arg-type`/`ret-type` -> object/enum definitions.
  - Pay special attention to domains libvirt commonly gates on: block jobs, migration, CPU/machine queries, device hotplug, and OOB commands.
  - When reviewing changes, diff semantically (names/features) rather than by numeric type IDs alone.
