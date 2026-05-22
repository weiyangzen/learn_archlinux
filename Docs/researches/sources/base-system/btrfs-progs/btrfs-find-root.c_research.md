# Research: sources/base-system/btrfs-progs/btrfs-find-root.c

## Purpose
Scans metadata/system block groups to locate plausible historical tree roots by generation/level, useful for recovery analysis.

## Important Symbols/Config
- Core data model: per-generation cache (`btrfs_find_root_gen_cache`) storing highest-level blocks and candidate extents.
- Filters: objectid, minimum generation/level, optional exact superblock match, optional exhaustive search (`-a`).
- Key routines: `btrfs_find_root_search`, `add_eb_to_result`, `get_root_gen_and_level`, `print_find_root_result`.
- Opens filesystem with relaxed flags (`OPEN_CTREE_CHUNK_ROOT_ONLY | OPEN_CTREE_IGNORE_CHUNK_TREE_ERROR`) to operate on damaged states.

## Dependencies
- Uses internal ctree/extent APIs, metadata readers, and cache tree utilities.

## Integration Role
Recovery-oriented standalone tool complementing `btrfs rescue`/`check` diagnostics for locating viable roots.

## Risks
- Output can include uncertain candidates when superblock level/generation are unavailable.
- Exhaustive mode can be very slow on large filesystems.

## Study Notes
Algorithm prioritizes highest-level block per generation; multiple same-generation candidates imply overwritten/missing true root possibilities.
