# Research: sources/base-system/btrfs-progs/crypto/blake2-impl.h

## Purpose
Low-level helpers for endian-safe loads/stores, rotations, and secure zeroization used by BLAKE2 code.

## Important symbols/config
- `BLAKE2_INLINE` portability macro for C89/C99/MSVC/GCC.
- Accessors: `load16/32/48/64`, `store16/32/48/64`.
- Bit ops: `rotr32`, `rotr64`.
- `secure_zero_memory()` uses volatile function pointer to prevent optimization-out.

## Dependencies
- Standard headers: `<stdint.h>`, `<string.h>`.
- Optional `NATIVE_LITTLE_ENDIAN` macro alters fast path.

## Integration role
- Shared by reference and SIMD implementations for consistent byte order and memory semantics.

## Risks
- Wrong or missing `NATIVE_LITTLE_ENDIAN` definition can silently impact portability behavior.
- `secure_zero_memory` is best-effort; still compiler/toolchain-sensitive.

## Study notes
- This file is a crypto correctness anchor; changes should be validated against vector tests across endian/ISA variants.
