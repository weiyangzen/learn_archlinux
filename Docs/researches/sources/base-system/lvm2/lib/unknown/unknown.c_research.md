# Research: sources/base-system/lvm2/lib/unknown/unknown.c

Source group: `group-003832-a7dc5ab9b763`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/unknown/unknown.c`

### Purpose
Implements an **"unknown" LVM segment type** handler used when metadata contains a segment type the current build does not understand. It preserves unrecognized config fields so metadata can still be read and re-exported without losing data.

### Important Symbols / Configuration
- `_unknown_text_import(seg, sn)`
  - Iterates sibling config nodes from `sn`.
  - Skips known/common keys: `type`, `start_extent`, `tags`, `extent_count`.
  - Clones all other nodes into VG memory (`vgmem`) and chains them.
  - Stores head node in `seg->segtype_private`.
- `_unknown_text_export(seg, f)`
  - Emits preserved unknown config via `out_config_node`.
- `_unknown_destroy(segtype)`
  - Frees allocated segtype name and struct.
- `_unknown_ops`
  - Registers `.text_import`, `.text_export`, `.destroy`.
- `init_unknown_segtype(cmd, name)`
  - Allocates/initializes `struct segment_type`.
  - Sets flags: `SEG_UNKNOWN | SEG_VIRTUAL | SEG_CANNOT_BE_ZEROED`.

### Dependencies
- Memory/util: `zalloc`, `strdup`, `free`.
- Logging/macros: `log_verbose`, `log_error`, `log_very_verbose`, `return_0`.
- LVM metadata types: `lv_segment`, `segment_type`, `cmd_context`.
- Device-mapper config APIs: `dm_config_node`, `dm_config_clone_node_with_mem`.
- Text export: `out_config_node`.

### Integration Role
Acts as a safety/compatibility layer in the segtype plugin architecture:
- Allows parsing VG/LV metadata containing unknown segment-specific fields.
- Preserves those fields for round-trip export.
- Prevents destructive operations by marking such segments virtual/non-zeroable.

### Risks / Edge Cases
- Only sibling nodes under provided `sn` are copied; behavior depends on caller passing the intended subtree.
- Key filtering is name-based and limited to 4 keys; future schema changes could require updates.
- Stored private data is tied to `vgmem` lifetime; misuse outside expected lifecycle could break assumptions.
- No validation of unknown fields; malformed input may be preserved and re-emitted as-is.

### Study Notes
- This is a compatibility mechanism, not functional support for unknown segments.
- `seg->segtype_private` is effectively a raw config payload cache for unknown attributes.
- Flags signal “recognized as unknown” explicitly, helping higher layers avoid unsafe actions.

