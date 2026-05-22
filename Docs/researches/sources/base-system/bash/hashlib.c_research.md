# Research: sources/base-system/bash/hashlib.c

## Purpose
Provides generic hash table implementation used throughout Bash, including create/copy/search/insert/remove/flush/walk and dynamic rehashing.

## Important symbols/config
- Data model: `HASH_TABLE`, `BUCKET_CONTENTS` from `hashlib.h`.
- Rehash policy: `HASH_REHASH_MULTIPLIER` (4), `HASH_REHASH_FACTOR` (2), `HASH_SHOULDGROW/SHOULDSHRINK`.
- Hashing: `hash_string` uses 32-bit FNV-1 style mix.
- Core APIs: `hash_create`, `hash_search`, `hash_insert`, `hash_remove`, `hash_flush`, `hash_copy`, `hash_walk`, `hash_dispose`, `hash_bucket`, `hash_size`.
- Internal machinery: `hash_rehash`, `hash_grow`, `hash_shrink`, `copy_bucket_array`.

## Dependencies
- Uses Bash memory/util macros from `shell.h` and `bashansi.h` (`xmalloc`, `savestring`, `STREQ`).

## Integration role
Acts as shared infrastructure for command hashing and potentially other keyed caches/maps in Bash internals.

## Risks
- Caller ownership discipline is required (`item->key`/`item->data` lifetimes are caller-sensitive).
- Non-thread-safe mutable structure without synchronization.
- Rehashing changes bucket placement; external iteration assumptions must use provided APIs.

## Study notes
`hash_insert` stores caller-provided `string` pointer directly; many call sites duplicate before insertion, but this is a critical contract to verify during audits.
