# Research: sources/base-system/btrfs-progs/kernel-lib/overflow.h

## Purpose
Provides overflow-safe arithmetic helpers and size-composition macros adapted from Linux kernel overflow utilities.

## Important symbols/config
- Type limit helpers: `type_max(T)`, `type_min(T)`, `is_signed_type(type)`.
- Overflow check wrappers: `check_add_overflow`, `check_sub_overflow`, `check_mul_overflow`, `check_shl_overflow`.
- Saturating size helpers: `size_mul`, `size_add`, `size_sub`.
- Allocation-sizing macros: `array_size`, `array3_size`, `flex_array_size`, `struct_size`.
- Compiler fallback stubs for missing `__builtin_*_overflow` support via `HAVE___BUILTIN_*` flags.

## Dependencies
- `stdbool.h`, `stddef.h`, `stdint.h`.
- Relies on compiler intrinsics/macros such as `__builtin_choose_expr`, `__is_constexpr`, `__must_be_array` from broader compatibility headers.

## Integration role
Central safety layer for integer and allocation size arithmetic across btrfs-progs, reducing overflow-related bugs.

## Risks
- Fallback stub paths disable real overflow detection, potentially hiding bugs on weaker toolchains.
- Macro-heavy interfaces may produce confusing diagnostics on type mismatch.
- Correctness depends on callers checking return values (aided by `__must_check`).

## Study notes
Prefer these helpers over raw arithmetic for memory sizing and index math; inspect build config to confirm builtin-overflow support is enabled.
