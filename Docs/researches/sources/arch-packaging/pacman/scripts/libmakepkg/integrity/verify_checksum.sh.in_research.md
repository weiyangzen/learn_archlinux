# Research: sources/arch-packaging/pacman/scripts/libmakepkg/integrity/verify_checksum.sh.in

## Purpose
Implements source checksum verification for makepkg integrity checks, validating `source`/`source_$arch` arrays against corresponding `<algo>sums` arrays.

## Important symbols and config
- Include guard check: `LIBMAKEPKG_INTEGRITY_VERIFY_CHECKSUM_SH`.
- Guard assignment currently sets `LIBMAKEPKG_INTEGRITY_CHECKSUM_SH=1`.
- `check_checksums(mode?)`: top-level orchestrator; enforces coverage for base and per-arch source arrays.
- `verify_integrity_sums(integ, arch?)`: validates array size and per-entry hashes.
- `verify_integrity_one(source_name, integ, expectedsum)`: compares expected vs computed checksum.
- Control flags:
- `SKIPCHECKSUMS` bypasses verification.
- `known_hash_algos` drives algorithms to test.
- `SKIP` expected checksum marks intentional skip.

## Dependencies
- Sourced modules:
- `util/message.sh`
- `util/pkgbuild.sh`
- `util/schema.sh`
- `source.sh`
- Relies on helper functions:
- `array_build`, `get_filename`, `get_protocol`, `calc_checksum_file`, and optional `calc_checksum_<proto>` hooks.

## Integration role
Core enforcement step in makepkg source integrity pipeline before build/install steps proceed.

## Risks and edge cases
- Possible guard-variable typo (`...VERIFY_CHECKSUM_SH` check vs `...INTEGRITY_CHECKSUM_SH` assignment) may weaken idempotent sourcing guarantees.
- Strict length matching between source and checksum arrays; any mismatch exits with error.
- Uses immediate `exit 1` on failures, making this a hard gate.
- Relies on protocol-specific checksum hooks for VCS-like sources when present.

## Study notes
- Maintains a `correlation` map to assert every active source array has at least one corresponding integrity array.
- Lowercases expected sums during comparison (`${expectedsum,,}`), avoiding case sensitivity mismatches.
