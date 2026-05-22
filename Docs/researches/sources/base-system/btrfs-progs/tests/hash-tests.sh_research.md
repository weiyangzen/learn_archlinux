# Research: sources/base-system/btrfs-progs/tests/hash-tests.sh

## Purpose
Build-and-run hash vector test (`hash-vectest`) across all supported crypto backends.

## Important symbols/config
- Rebuilds from clean state per backend.
- Configure flags disable docs/convert/python to focus on hash test binary.
- Backends tested: `builtin`, `libgcrypt`, `libsodium`, `libkcapi`, `botan`, `openssl`.
- Aggregates simple textual verdict list.

## Dependencies
- Top-level autotools build environment and backend libraries/dev headers.

## Integration role
Validates cryptographic hash implementation consistency and backend integration viability.

## Risks
- Does not explicitly record failures in verdict string (only appends `OK` on pass), requiring log inspection for failed backend builds/runs.

## Study notes
- Meant for top-level repo execution (`configure.ac` presence check).
