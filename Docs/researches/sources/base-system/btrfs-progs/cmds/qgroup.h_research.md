# qgroup.h Research

## Purpose
Public interface for qgroup query results used by command modules.

## Important Symbols / Config
- `struct btrfs_qgroup_info`: generation, referenced/exclusive and compressed variants.
- `struct btrfs_qgroup_stats`: `qgroupid`, `info`, and `struct btrfs_qgroup_limit` payload.
- API: `int btrfs_qgroup_query(int fd, u64 qgroupid, struct btrfs_qgroup_stats *stats);`

## Dependencies
- `kerncompat.h`
- `kernel-shared/uapi/btrfs.h` for `struct btrfs_qgroup_limit` and UAPI types.

## Integration Role
- Minimal contract between qgroup implementation and consumers needing point query data.
- Keeps qgroup-query callsite code decoupled from large `qgroup.c` internals.

## Risks
- Header is stable/small, but data interpretation depends on kernel quota-tree semantics.
- Callers must pass fd on a valid Btrfs context and handle `-ENODATA`/other negatives correctly.

## Study Notes
- Best paired with `qgroup.c` around `btrfs_qgroup_query` to understand returned-data provenance.
