# Research: sources/base-system/btrfs-progs/image/sanitize.h

## Purpose
Header for name/xattr sanitization types and API used by metadump creation.

## Important Symbols / Config
- `struct name`: RB tree node for original value (`val`) and substituted value (`sub`) cache entries.
- `enum sanitize_mode`:
  - `SANITIZE_NONE`
  - `SANITIZE_NAMES` (random obfuscation)
  - `SANITIZE_COLLISIONS` (attempt hash-compatible collisions)
- API:
  - `sanitize_name(enum sanitize_mode sanitize, struct rb_root *name_tree, u8 *dst, struct extent_buffer *src, struct btrfs_key *key, int slot);`

## Dependencies
- Kernel-compatible types (`kerncompat.h`), RB-tree node types.
- Forward declarations for Btrfs key and extent buffer structs.

## Integration Role
Defines sanitize-mode contract between CLI option parsing (`main.c`), create path (`image-create.c`), and sanitization engine (`sanitize.c`).

## Risks
- Caller must supply initialized `rb_root` and valid source/destination buffers; header does not enforce invariants.

## Study Notes
- Comments clearly differentiate speed/quality tradeoff between `NAMES` and `COLLISIONS`.
