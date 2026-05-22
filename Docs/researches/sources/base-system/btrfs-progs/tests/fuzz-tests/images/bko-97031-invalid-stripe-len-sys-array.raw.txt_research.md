# Research: bko-97031-invalid-stripe-len-sys-array.raw.txt

## Purpose
Describe bug 97031: invalid stripe length in mapping metadata causes divide-by-zero in block mapping.

## Important Symbols / Config
- Userland crash: SIGFPE in `__btrfs_map_block()` at `volumes.c:1372`.
- Root condition: `map->stripe_len == 0` before division (`stripe_nr / map->stripe_len`).
- Repro context: btrfs-progs `v3.19.1`, `btrfs check` run.
- Kernel behavior noted: mount fails with `failed to read the system array` and `open_ctree_failed` (safer failure than crashing).

## Dependencies
- Mapping/chunk interpretation in `volumes.c` and callers (`read_whole_eb`, `btrfs_setup_chunk_tree_and_device_map`).
- Companion image: `bko-97031-invalid-stripe-len-sys-array.raw.xz`.

## Integration Role
- Regression artifact for system-array sanity checks around stripe geometry.
- Supports fuzz coverage on arithmetic guards in block mapping.

## Risks
- Divide-by-zero in userspace tooling.
- Incomplete validation may cascade into broader map-tree inconsistencies.

## Study Notes
- Includes direct `gdb` value dump (`map->stripe_len = 0`), ideal for root-cause traceability.
- Contrasting kernel behavior suggests better fail-fast checks existed there than in contemporaneous userspace.
