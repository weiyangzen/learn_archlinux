# Research: sources/base-system/bash/bashtypes.h

## Purpose
Defines portable baseline type/header setup for Bash, including integer format fallback logic across non-uniform toolchains/platforms.

## Important symbols/config
- Includes `<sys/types.h>` unconditionally (with CRAY `word` macro workaround).
- Conditionally includes `<inttypes.h>` and `<stdint.h>` using `HAVE_INTTYPES_H` / `HAVE_STDINT_H`.
- PRIdMAX compatibility patch:
  - clears broken `PRIdMAX` when `PRI_MACROS_BROKEN`.
  - defines fallback `PRIdMAX` as `"lld"` or `"ld"` depending on `HAVE_LONG_LONG`.

## Dependencies
- Relies on autoconf-generated feature macros from `config.h`.

## Integration role
- Shared low-level type portability layer used by major C units (including `bashline.c`).
- Prevents format-string/type mismatch in integer printing on older or inconsistent libc/compiler environments.

## Risks
- Format macro fallback assumes `HAVE_LONG_LONG` accurately reflects ABI support.
- Any divergence between `config.h` feature detection and actual compiler headers can produce subtle printf mismatches.

## Study notes
- Small file, high leverage: issues here can break many translation units.
- Key reason for existence is portability normalization rather than new type definitions.
