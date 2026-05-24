# Research: sources/base-system/lvm2/lib/zero/zero.c

Source group: `group-003835-6737cf2712f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/lvm2/lib/zero/zero.c`

**Purpose**
Implements the LVM2 `zero` segment type backend: registration, segment merge behavior, and (when device-mapper support is enabled) mapping to a dm `zero` target plus module/target presence checks.

**Important symbols / configuration**
- `_zero_merge_segments(seg1, seg2)`: coalesces adjacent zero segments by adding `len` and `area_len`.
- `#ifdef DEVMAPPER_SUPPORT` gated functions:
  - `_zero_add_target_line(...)`: emits a dm `zero` target via `dm_tree_node_add_zero_target(node, len)`.
  - `_zero_target_present(...)`: lazy one-time probe using `target_present(cmd, TARGET_NAME_ZERO, 1)`, cached in static `_zero_checked/_zero_present`; returns 0 if `activation()` is disabled.
  - `_zero_modules_needed(...)`: appends `MODULE_NAME_ZERO` to required kernel modules list.
- `_zero_destroy(segtype)`: frees allocated `segment_type`.
- `_zero_ops`: handler vtable wiring merge/dm hooks/destroy.
- `init_zero_segtype(cmd)`: allocates and initializes `segment_type`:
  - `name = SEG_TYPE_NAME_ZERO`
  - `flags = SEG_CAN_SPLIT | SEG_VIRTUAL | SEG_CANNOT_BE_ZEROED`

**Dependencies**
- Memory/util: `zalloc`, `free`, logging helpers (`log_error`, `log_very_verbose`), `return_NULL`.
- Segment/type core: `struct segment_type`, `struct segtype_handler`, flags and names from `segtype.h`.
- Activation/dm path: `activation()`, `target_present`, `dm_tree_node_add_zero_target`.
- Module list plumbing: `str_list_add` and `dm_list`.

**Integration role**
This file is the segtype plugin-like implementation consumed by LVM metadata/activation flows. `init_zero_segtype` registers behavior so LVs with `zero` segments can be merged in metadata and translated into dm table entries at activation time.

**Risks / edge cases**
- Static cache in `_zero_target_present` is process-global and never refreshed; runtime changes in target availability after first check are ignored.
- Merge function assumes caller enforces merge validity (no local compatibility checks beyond length aggregation).
- If module list allocation fails, activation prep will fail (`_zero_modules_needed` returns 0).

**Study notes**
- Compare with other segtype implementations (e.g., linear/error) to understand shared handler contracts.
- Trace where `init_zero_segtype` is called in segtype registration to see lifecycle and destruction path.
- Verify semantics of `SEG_CANNOT_BE_ZEROED` vs segtype name `zero` (name refers to dm target behavior, not LV zeroing operation).

