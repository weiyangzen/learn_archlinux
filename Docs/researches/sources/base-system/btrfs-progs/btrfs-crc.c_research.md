# Research: sources/base-system/btrfs-progs/btrfs-crc.c

## Purpose
Small utility to compute Btrfs CRC32C for strings or brute-force strings matching a target checksum.

## Important Symbols/Config
- Usage modes:
- `btrfs-crc filename` prints CRC32C of argument string.
- `btrfs-crc -c <crc> [-s seed] [-l length]` brute-forces printable ASCII candidates.
- Uses `crc32c(~1, ...)` seed convention and random helpers (`init_rand_seed`, `rand_range`).

## Dependencies
- Internal: `crypto/crc32c.h`, `common/utils.h`.
- External: libc getopt/malloc/stdio.

## Integration Role
Developer/test helper for checksum experiments and crafting test vectors.

## Risks
- Brute-force mode runs infinite loop by design until interrupted.
- No rate limiting or bounds beyond fixed candidate length.

## Study Notes
Not a filesystem scanner; argument name `filename` in usage is historical/misleading because it hashes the provided string directly.
