# Research: bko-97041-invalid-sub-stripes-zero-FPE.raw.xz

## Purpose
Binary fuzz sample for bug 97041 invalid `sub_stripes` arithmetic fault.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-97041-invalid-sub-stripes-zero-FPE.raw.xz`
- Size: `6476` bytes (compressed)
- Type: `XZ compressed data, checksum CRC64`
- XZ structure: `1` stream, `1` block
- Decompressed size: `16896000` bytes
- Integrity check: `xz -t` passed (`ok`)

## Surrounding Context
- Paired report documents SIGFPE at `map->num_stripes / map->sub_stripes`.
- Adjacent to other 97xxx system-array/map validation fuzz artifacts.

## Dependencies
- Consumed by Btrfs map/block translation code paths.

## Integration Role
- Repro image for sub-stripe sanity-check regression tests.

## Risks
- Crafted metadata can trigger arithmetic traps in old kernels/tools.

## Study Notes
- Valuable with sanitizers for verifying defensive checks were added before arithmetic.
