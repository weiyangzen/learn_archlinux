# Research: sources/base-system/bash/hashcmd.h

## Purpose
Declares Bash command-hash cache structures, flags, global table, and public operations.

## Important symbols/config
- `FILENAME_HASH_BUCKETS` fixed at 256 (power-of-two requirement).
- `PATH_DATA` struct (`path`, `flags`) payload for each hash entry.
- Flags: `HASH_RELPATH`, `HASH_CHKDOT`.
- Globals/APIs: `hashed_filenames`, `phash_create`, `phash_flush`, `phash_insert`, `phash_remove`, `phash_search`.
- Convenience macro: `pathdata(x)`.

## Dependencies
- Includes `hashlib.h` and `stdc.h`.

## Integration role
Defines the interface between command lookup code and the generic hash-table implementation.

## Risks
- Hardcoded bucket count is static; mismatched workload characteristics may affect collision rate.

## Study notes
Treat these APIs as command-cache specific wrappers, not general-purpose hash operations.
