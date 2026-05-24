# Research: sources/multimedia/ffmpeg/compat/stdbit/stdbit.h

Source group: `group-023275-258c9f747640`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/compat/stdbit/stdbit.h`

**Purpose**
- FFmpeg compatibility header that backports C23 `<stdbit.h>` APIs/macros.
- Provides type-generic bit operations and endian macros so code can use C23-style interfaces even on older libc/toolchains.

**Important symbols/configuration**
- Header version macro: `__STDC_VERSION_STDBIT_H__ 202311L`.
- Endian constants: `__STDC_ENDIAN_LITTLE__`, `__STDC_ENDIAN_BIG__`, `__STDC_ENDIAN_NATIVE__`.
- Dispatch macro: `__stdbit_generic_type_func(func, value)` using `_Generic` over unsigned integer base types.
- Function families (per type suffix `_ull/_ul/_ui/_us/_uc`) and generic front macros:
- `stdc_leading_zeros/ones`, `stdc_trailing_zeros/ones`
- `stdc_first_leading_one/zero`, `stdc_first_trailing_one/zero`
- `stdc_count_ones/zeros`, `stdc_has_single_bit`
- `stdc_bit_width`, `stdc_bit_floor`, `stdc_bit_ceil`
- Dual implementation strategy:
- GCC/Clang path uses intrinsics (`__builtin_clz*`, `__builtin_ctz*`, `__builtin_ffs*`, `__builtin_popcount*`).
- Fallback path uses portable shift/loop helpers.

**Dependencies**
- Standard headers: `<stdbool.h>`, `<limits.h>` (`CHAR_BIT`).
- Compiler predefined macros: `__BYTE_ORDER__`, `__ORDER_LITTLE_ENDIAN__`, `__ORDER_BIG_ENDIAN__`, `_MSC_VER`.
- Compiler builtin support for fast path.

**Integration role**
- Sits in `compat/`, so it is infrastructure for portability, not codec logic.
- Likely included by FFmpeg code that expects C23 bit utilities without requiring system `<stdbit.h>`.
- Keeps call sites uniform via generic macros while allowing per-compiler optimized codegen.

**Risks / correctness concerns**
- Portability gate: unknown non-GCC/Clang/non-MSVC environments can hit `#error Not implemented.` in endian detection.
- Type coverage is limited to listed unsigned fundamental types; other types require explicit cast.
- `stdc_bit_ceil_*` explicitly leaves overflow undefined (matching note), so callers must bound inputs.
- Potential semantic mismatch: `stdc_first_leading_zero_*` appears to compute `leading_zeros(value)` via `stdc_leading_ones_*(~value)`, which may not match “first position of 0 from MSB” behavior for values beginning with `1`.

**Study notes**
- Fast path carefully avoids UB for zero input to `clz/ctz` by guarding with `value ? ... : bit_width`.
- Small-type (`unsigned short/char`) leading-zero helpers adjust for promotion width differences.
- This file is a good reference for how to implement C23 bit APIs with graceful compiler fallback and type-generic dispatch.

