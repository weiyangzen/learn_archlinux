# Research: sources/base-system/lvm2/lib/error/errseg.c

Source group: `group-003807-e205ee1fbdd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/lvm2/lib/error/errseg.c`

**Purpose**
- Implements the LVM2 segment type for an `error` LV segment.
- Provides segtype handlers so metadata/activation layers can represent ranges that map to device-mapper `error` target behavior.

**Important symbols / configuration**
- `init_error_segtype(struct cmd_context *cmd)`
- Allocates and initializes `struct segment_type` with:
  - `name = SEG_TYPE_NAME_ERROR`
  - `flags = SEG_CAN_SPLIT | SEG_VIRTUAL | SEG_CANNOT_BE_ZEROED`
  - `ops = &_error_ops`
- `_error_ops` (`struct segtype_handler`) wires behavior:
  - Always: `.merge_segments`, `.destroy`
  - Under `#ifdef DEVMAPPER_SUPPORT`: `.add_target_line`, `.target_present`, `.modules_needed`
- `#ifdef DEVMAPPER_SUPPORT` gates all device-mapper activation integration.
- `_errseg_target_present` caches probe results via static locals:
  - `_errseg_checked`, `_errseg_present`
  - checks both `TARGET_NAME_ERROR` and legacy `TARGET_NAME_ERROR_OLD`.

**Dependencies**
- Memory/util/logging: `zalloc`, `free`, `log_error`, `log_very_verbose`, `return_NULL`.
- Segment/type definitions: `lib/metadata/segtype.h`.
- DM activation path: `lib/activate/activate.h` (`activation()`, `target_present`, dm tree APIs).
- Module list handling: `str_list_add` from `lib/datastruct/str_list.h`.

**Integration role**
- Merge path: `_errseg_merge_segments` coalesces adjacent error segments by increasing `len` and `area_len`.
- Activation path (DM enabled):
  - `_errseg_add_target_line` emits an `error` target in the DM tree (`dm_tree_node_add_error_target`).
  - `_errseg_target_present` guards usage based on runtime kernel target availability.
  - `_errseg_modules_needed` adds `MODULE_NAME_ERROR` to required module list.

**Risks / edge cases**
- Static cache in `_errseg_target_present` is process-global and not per-`cmd`; if environment/module availability changes during process lifetime, probe result stays stale.
- `_errseg_merge_segments` assumes caller validated compatibility/adjacency; it does no checks itself.
- If `str_list_add` fails, activation dependency reporting fails with log error and returns 0.
- `cmd` parameter in `init_error_segtype` is unused; behavior is fixed at init time.

**Study notes**
- This file is a thin adapter layer: key behavior comes from generic segtype framework and DM APIs.
- Flags indicate this is a virtual/non-zeroable segment class, useful for understanding how LVM treats it in split/zeroing workflows.
- Backward compatibility with old kernel target naming is explicitly handled (`TARGET_NAME_ERROR_OLD`).

