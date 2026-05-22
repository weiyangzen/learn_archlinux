# Research: sources/base-system/btrfs-progs/image/sanitize.c

## Purpose
Implements metadata sanitization for dumped names/xattrs. Supports two modes: fast random obfuscation and slower CRC32C-collision-preserving name substitution for direntry hash compatibility.

## Important Symbols / Config
- Collision engine:
  - `crc32c_rev_table[]`: reverse CRC32C lookup table.
  - `find_collision_calc_suffix()` and `find_collision_reverse_crc32c()` compute printable 4-byte suffixes to preserve checksum/hash behavior.
  - `find_collision_is_suffix_valid()` enforces filename-safe printable chars and excludes `/`.
- Name cache:
  - RB tree helpers `tree_insert()`, `tree_search()`, `name_cmp()`.
  - `find_collision()` stores original->substitution mapping in `name_tree` for deterministic reuse.
- Generators/sanitizers:
  - `generate_garbage()` random printable substitution.
  - `sanitize_dir_item()`, `sanitize_inode_ref()`, `sanitize_xattr()` mutate per-item payloads.
  - `sanitize_name()` entry point; clones source extent buffer, applies type-specific sanitization, copies only sanitized item bytes back.

## Dependencies
- Btrfs leaf item accessors and extent buffer read/write helpers.
- RB tree utilities.
- CRC32C hashing.
- Random utility `rand_range` and message logging.

## Integration Role
Called by create pipeline (`zero_items()` in `image-create.c`) when `-s` options are used, enabling privacy-safe dumps with optional better structural compatibility.

## Risks
- Collision mode may be computationally expensive and can still fail to find collision for some names.
- Fallback random names in collision mode can break direntry hash expectations.
- Manual memory management around allocated names/substitutions must stay leak-safe on error paths.

## Study Notes
- Xattr sanitization zeroes data payload but keeps item structure.
- `sanitize_name()` intentionally overwrites only item payload range to avoid clobbering earlier modifications.
