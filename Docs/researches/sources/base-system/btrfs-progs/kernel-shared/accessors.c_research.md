# Research: sources/base-system/btrfs-progs/kernel-shared/accessors.c

## Purpose
Implements low-level, endian-safe field access helpers for extent-buffer-backed on-disk Btrfs structures.

## Important Symbols / Config
- `check_setget_bounds(...)`: validates offset+size against `eb->len`; warns on overflow and protects all generated getters/setters.
- `DEFINE_BTRFS_SETGET_BITS(bits)`: generates `btrfs_get_{8,16,32,64}` and `btrfs_set_{8,16,32,64}` using unaligned LE helpers.
- `btrfs_node_key(...)`: reads `struct btrfs_key_ptr.key` from a node slot.
- Local userspace adaptation notes:
  - Uses `eb->data` (no folio array abstraction).
  - `btrfs_set_*` takes non-const `extent_buffer`.

## Dependencies
- Includes `extent_io.h`, `uapi/btrfs_tree.h`, `messages.h`, `accessors.h`.
- Depends on `read_eb_member` macro and warning/assert infrastructure.

## Integration Role
Provides the primitive read/write operations used by the massive inline accessor layer in `accessors.h` and therefore by most B-tree/metadata manipulation code.

## Risks
- Bounds checks are asserted; wrong offsets in callers can still become fatal in debug/assert-enabled builds.
- Any mismatch between struct layout assumptions and real on-disk format propagates widely.

## Study Notes
- Keep this file in sync with `accessors.h` declarations.
- Small but foundational; correctness here affects all metadata reads/writes.
