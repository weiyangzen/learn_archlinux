# Research: sources/base-system/btrfs-progs/cmds/inspect-tree-stats.c

## Purpose
Implements `btrfs inspect-internal tree-stats`, traversing trees to compute node/seek/cluster/read-time and inline-data statistics.

## Important Symbols / Config
- Core structures:
  - `struct root_stats` aggregates per-tree totals and per-level counts.
  - `struct seek` rb-tree histogram bucket keyed by seek distance.
- Walkers:
  - `walk_nodes` and `walk_leaf` recursively traverse extent buffers.
  - `calc_root_size` orchestrates traversal and final report formatting.
- Metrics:
  - total bytes/nodes, forward/backward seeks, avg/max seek length,
    cluster stats, disk spread, inline bytes.
- CLI options:
  - `-b` raw bytes, unit-mode support, `-t TREEID` for single-tree targeting.

## Dependencies
- ctree/disk-io/extent_io/tree-checker and file-item accessors
- rb-tree helpers and units/parse utilities.

## Integration Role
Performance/fragmentation introspection command within inspect-internal tooling.

## Risks / Edge Cases
- Reads block devices directly; command warns when filesystem is mounted.
- Traversal can be expensive on large trees.
- Some timing/seek outputs depend on traversal success and may be incomplete on read errors.

## Study Notes
- Seek histogram groups low-frequency buckets to keep output readable.
- Path management intentionally avoids `btrfs_release_path` to prevent double-free on non-owning node refs.
