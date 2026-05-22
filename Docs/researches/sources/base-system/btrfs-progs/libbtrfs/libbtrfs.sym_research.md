# Research: sources/base-system/btrfs-progs/libbtrfs/libbtrfs.sym

## Purpose
GNU ld version-script file defining the exported ABI surface for `LIBBTRFS_0.1`.

## Important Symbols / Config
- Exported (`global`) symbols:
- `btrfs_read_and_process_send_stream`
- `subvol_uuid_search`
- `subvol_uuid_search_init`
- `btrfs_subvolid_resolve`
- `local: *;` hides all other symbols.

## Dependencies
- Build/linker step that applies symbol version script.
- Corresponding implementations in send-stream/send-utils modules.

## Integration Role
Controls what external consumers can link against, stabilizing a small public API while keeping internals private.

## Risks
- API drift risk: newly intended public functions stay hidden unless explicitly listed.
- Removing/renaming listed symbols is ABI-breaking for existing consumers.

## Study Notes
- Comments in the file map exported functions back to their header locations.
- This file is a quick authoritative source for the practical public ABI surface.
