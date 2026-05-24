### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies` (chunk 1/3)

**Purpose**
- Golden test fixture capturing a QMP session transcript for `qemu 10.0.0` on `aarch64`.
- Used by libvirt tests to validate capability detection/parsing against a fixed, reproducible QMP schema.

**Important symbols / configuration in this chunk**
- Handshake flow appears at top: `qmp_capabilities` → `query-version` (`10.0.0`, package `v10.0.0`) → `query-target` (`arch: aarch64`) → `query-qmp-schema`.
- Main payload is `query-qmp-schema` output listing:
- `command` entries (`name`, `arg-type`, `ret-type`, optional `allow-oob`, `features`).
- `event` entries (`name`, `arg-type`).
- Type system entries (`meta-type`: `object`, `enum`, `array`, `alternate`, `builtin`) keyed by numeric/string type IDs (`"58"`, `"[58]"`, etc.).
- Capability-relevant families visible in this chunk:
- Block layer (`blockdev-*`, `query-block*`, `block-job-*`, dirty bitmaps, snapshot/backup/mirror, exports/NBD).
- Migration (`migrate*`, `query-migrate*`, migration capabilities/parameters, dirty-rate controls).
- Device/QOM (`device_add/del`, `object-add/del`, `qom-*`, `query-machines`, `query-cpus-fast`).
- Network/chardev/display/input/TPM/VNC and various `x-` unstable debug/introspection commands.
- Explicit feature markers include `deprecated` and `unstable`, which are important for libvirt gating logic.

**Dependencies**
- Depends on QEMU’s QMP schema shape for version `10.0.0` and target `aarch64`.
- Consumed by libvirt test code that parses `.replies` fixtures in `qemucapabilitiesdata`.
- Indirectly tied to libvirt capability-mapping rules (command presence + feature tags → capability flags).

**Integration role**
- Acts as a baseline input for regression tests ensuring libvirt’s QEMU capability detection stays stable across parser or mapping changes.
- Provides breadth across subsystems so one fixture exercises many capability probes in one run.

**Risks / caveats**
- Numeric type IDs are schema-local and brittle to QEMU schema churn; parser logic must not assume stability across versions.
- `deprecated`/`unstable` features can cause false assumptions if tests treat mere presence as production-safe capability.
- Architecture-specific behavior matters: this fixture is `aarch64`; using it as a generic QEMU 10 model can hide cross-arch differences.
- This is only chunk `1/3`; type/enum definitions are incomplete here (chunk ends mid `461` enum), so full interpretation requires later chunks.

**Study notes**
- When reviewing later chunks, track completion of truncated type graphs (`461+`) and any additional commands/events not yet seen.
- Pay attention to migration/block feature flags and `allow-oob` commands (`migrate-recover`, `migrate-pause`, `yank`) since they often drive nuanced libvirt capability bits.
- Cross-check against sibling fixtures (other versions/arches) to isolate what is truly new in `10.0.0` vs inherited behavior.
