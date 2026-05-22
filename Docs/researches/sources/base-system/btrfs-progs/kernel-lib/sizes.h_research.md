# Research: sources/base-system/btrfs-progs/kernel-lib/sizes.h

## Purpose
Defines canonical power-of-two size constants (`SZ_*`) from bytes through gigabytes.

## Important symbols/config
- Byte to 512-byte constants: `SZ_1 ... SZ_512`.
- KiB range: `SZ_1K ... SZ_512K`.
- MiB range: `SZ_1M ... SZ_512M`.
- GiB range: `SZ_1G`, `SZ_2G`.

## Dependencies
- None beyond standard preprocessor usage.

## Integration role
Improves readability of size literals across btrfs-progs code, reducing magic numbers.

## Risks
- Fixed macro set stops at `SZ_2G`; larger constants require other headers or explicit literals.

## Study notes
Simple utility header; behavior is deterministic and low risk.
