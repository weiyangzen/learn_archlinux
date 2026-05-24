# Research: sources/virtualization-containers/qemu/block/monitor/bitmap-qmp-cmds.c

Source group: `group-036087-9ced9c9f99c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/block/monitor/bitmap-qmp-cmds.c`
**Purpose**
Implements QMP-facing dirty bitmap management for block nodes: lookup, add/remove, clear, enable/disable, and merge.

**Important symbols / behavior**
- `block_dirty_bitmap_lookup(...)`: central validator for `node` + `bitmap` existence; optionally returns owning `BlockDriverState`.
- `qmp_block_dirty_bitmap_add(...)`: validates name/granularity, applies defaults, checks persistence feasibility, creates bitmap, sets disabled/persistent state.
- `block_dirty_bitmap_remove(...)` + `qmp_block_dirty_bitmap_remove(...)`: checks busy/RO constraints, removes persistent metadata if needed, optionally releases bitmap object.
- `qmp_block_dirty_bitmap_clear/enable/disable(...)`: state transitions gated by `bdrv_dirty_bitmap_check(...)` with different policy flags.
- `block_dirty_bitmap_merge(...)`: merges multiple sources into a destination bitmap, with single backup snapshot (`HBitmap`) before first merge and rollback on failure.

**Dependencies**
- Block core + internals: `block/block-io.h`, `block/block_int.h`, `block/dirty-bitmap.h`.
- QAPI command/error layer: `qapi/qapi-commands-block.h`, `qapi/error.h`.
- Uses `GLOBAL_STATE_CODE()` in non-trivial internal helpers.

**Integration role**
Bridges QMP command handlers to low-level bitmap APIs, enforcing input checks and transactional-ish safety for merge operations.

**Risks / edge cases**
- Merge rollback only restores destination bitmap state; source-side races/changes are not addressed here.
- Error wording is user-facing via QMP; consistency matters for tooling.
- Granularity constraints are strict (`>=512`, power-of-two); callers must align backup pipeline assumptions.

**Study notes**
Trace flag meanings for `bdrv_dirty_bitmap_check()` (`BDRV_BITMAP_BUSY`, `RO`, `ALLOW_RO`, `DEFAULT`) to understand permission/state matrix across commands.

---

### `sources/virtualization-containers/qemu/block/monitor/block-hmp-cmds.c`
**Purpose**
Implements HMP block command surface (human monitor) as adapters/wrappers around QMP and block-layer primitives.

**Important symbols / behavior**
- Device lifecycle: `hmp_drive_add(_node)`, `hmp_drive_del`, `hmp_change_medium`.
- Data movement/jobs: `hmp_commit`, `hmp_drive_mirror`, `hmp_drive_backup`, block job control (`set_speed/cancel/pause/resume/complete`), `hmp_block_stream`, `hmp_block_resize`.
- Snapshot ops: external/internal snapshot create/delete and `hmp_info_snapshots`.
- NBD export control: `hmp_nbd_server_start/add/remove/stop`.
- Observability: `hmp_info_block`, `hmp_info_blockstats`, `hmp_info_block_jobs`, plus `print_block_info`.
- Ad-hoc I/O path: `hmp_qemu_io` with explicit comment about permission semantics tradeoff.

**Dependencies**
- Heavy monitor/QAPI integration: `monitor/*`, `qapi/qapi-commands-block*.h`, `qobject/qdict.h`.
- Block subsystem internals and helpers: `block/*`, `system/block*`, `qemu-io.h`.
- Graph/global state synchronization macros (`GLOBAL_STATE_CODE`, `GRAPH_RDLOCK_GUARD_MAINLOOP`, `bdrv_graph_rdlock_main_loop`).

**Integration role**
Acts as CLI-oriented compatibility/control layer over QMP/block APIs, translating HMP argument shapes into typed QMP structs and emitting monitor-formatted output.

**Risks / edge cases**
- `hmp_qemu_io` intentionally permits lasting permission expansion; known safety/semantic compromise.
- Locking complexity around graph read locks and temporary unlock/relock sections in hot paths (`hmp_drive_del`) can be maintenance-sensitive.
- `hmp_info_block_jobs` iterates `list` pointer forward, then frees `list` after loop (likely `NULL`), implying potential leak of original head.
- Some wrappers hardcode behavior (e.g., remove mode, sync mode defaults), which may diverge from user expectations if QMP defaults evolve.

**Study notes**
Map each HMP command to its exact QMP call and parameter translation; this file is mostly glue, so correctness depends on argument mapping and lock/error handling.

---

### `sources/virtualization-containers/qemu/block/monitor/meson.build`
**Purpose**
Build wiring for monitor-side block sources.

**Important symbols / configuration**
- `system_ss.add(files('block-hmp-cmds.c'))`
- `block_ss.add(files('bitmap-qmp-cmds.c'))`

**Dependencies / integration role**
- Places HMP command implementation in `system_ss` and bitmap QMP helpers in `block_ss`, reflecting subsystem ownership boundaries.

**Risks / study notes**
- Misclassification between `system_ss` and `block_ss` would cause link/visibility issues; this split indicates intentional layering (monitor/system glue vs block module code).

