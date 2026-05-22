# Research: sources/base-system/bash/hashlib.h

## Purpose
Defines the generic hash table ABI and data structures used by Bash subsystems.

## Important symbols/config
- Structs: `BUCKET_CONTENTS` (linked-list node with `key`, `data`, `khash`, `times_found`) and `HASH_TABLE`.
- Table APIs: `hash_create`, `hash_copy`, `hash_flush`, `hash_dispose`, `hash_walk`.
- Entry APIs: `hash_search`, `hash_insert`, `hash_remove`.
- Helpers: `hash_bucket`, `hash_size`, `hash_string`, `hash_items` macro.
- Defaults/flags: `DEFAULT_HASH_BUCKETS`, `HASH_NOSRCH`, `HASH_CREATE`.

## Dependencies
- `stdc.h`; function-pointer typedefs depend on callback signatures from broader Bash headers.

## Integration role
Core contract enabling specialized wrappers (`hashcmd`) and direct table use in modules needing key/value caching.

## Risks
- `PTR_T` data field is untyped; misuse can cause unsafe casts and lifetime errors.

## Study notes
`times_found` supports lightweight hit counting without additional bookkeeping.
