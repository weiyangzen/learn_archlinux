# Research: bko-97041-invalid-sub-stripes-zero-FPE.raw.txt

## Purpose
Capture bug 97041: crafted image causes divide-by-zero via invalid `sub_stripes` during mapping.

## Important Symbols / Config
- Userland failure: SIGFPE in `__btrfs_map_block()` at `volumes.c:1404`.
- Trigger expression: `int factor = map->num_stripes / map->sub_stripes;` with `map->sub_stripes == 0`.
- Report notes kernel also emits divide error trace from the same function.
- Repro performed with `btrfs check` on btrfs-progs `v3.19.1`.

## Dependencies
- Btrfs mapping logic in `volumes.c`; chunk-tree setup in `disk-io.c`.
- Companion image: `bko-97041-invalid-sub-stripes-zero-FPE.raw.xz`.

## Integration Role
- Fuzz regression sample for RAID/sub-stripe field validation.
- Documents a concrete arithmetic precondition missing in historical code.

## Risks
- Arithmetic exception in userspace and kernel path instability.
- Indicates malformed RAID geometry fields can bypass early metadata validation.

## Study Notes
- Paired with bug 97031, this forms a pattern: system-array chunk fields need strict non-zero checks before calculations.
- Stack traces are clean and centered on one logic defect class.
