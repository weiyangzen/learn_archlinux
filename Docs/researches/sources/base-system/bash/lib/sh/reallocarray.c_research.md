# Research: sources/base-system/bash/lib/sh/reallocarray.c

## Purpose
Overflow-safe array reallocation helper.

## Important symbols/config
- `reallocarray(void *ptr, size_t nmemb, size_t size)`.
- Uses `ckd_mul` (`stdckdint.h`) to detect multiplication overflow before realloc.
- On overflow: sets `errno = ENOMEM`, returns `NULL`.

## Dependencies
- Checked integer arithmetic support (`stdckdint.h`).

## Integration role
Defensive allocator primitive for code paths resizing arrays by element count.

## Risks
- Requires compiler/lib support for checked arithmetic headers.

## Study notes
Newer portability addition (2024 copyright) compared with much older neighboring modules.
