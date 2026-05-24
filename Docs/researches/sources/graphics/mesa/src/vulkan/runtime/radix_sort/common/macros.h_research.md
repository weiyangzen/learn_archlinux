# Research: sources/graphics/mesa/src/vulkan/runtime/radix_sort/common/macros.h

Source group: `group-021837-202970148c93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/vulkan/runtime/radix_sort/common/macros.h`

**Purpose**
- Central macro utility header for low-level radix-sort runtime code: sizing, bit masks, token/string helpers, rounding, assertions, popcount, and alignment portability.

**Important symbols / configuration**
- Layout/introspection: `ARRAY_LENGTH_MACRO`, `OFFSETOF_MACRO`, `MEMBER_SIZE_MACRO`.
- Generic compare: `MAX_MACRO`, `MIN_MACRO` (note: `t_` parameter is currently unused).
- Bit helpers: `BITS_TO_MASK_*`, `BITS_TO_MASK_AT_*`.
- Preprocessor helpers: `STRINGIFY_MACRO`, `CONCAT_MACRO`.
- Rounding: `ROUND_[UP|DOWN]_MACRO`, plus power-of-two variants.
- Compile-time checks: `STATIC_ASSERT_MACRO`, `STATIC_ASSERT_MACRO_1`.
- Compiler abstraction:
  - MSVC (non-clang): `static_assert`, `__popcnt`, `__declspec(align(...))`
  - Else: `_Static_assert`, `__builtin_popcount`, `alignas(...)` with `<stdalign.h>`.

**Dependencies**
- C std headers: `<assert.h>`, `<stddef.h>`, `<stdint.h>`.
- Compiler intrinsics/builtins and preprocessor conditionals for portability.

**Integration role**
- Shared foundational header used by radix-sort runtime components to keep bit/math and portability idioms consistent across compilers/platforms.

**Risks**
- Macro argument double-evaluation risk in `MAX/MIN`, rounding, and bit-mask macros.
- Shift UB edge cases if bit counts equal/exceed type width (`n_ == 32/64`).
- `ROUND_*` division-by-zero if `q_ == 0`; pow2 variants assume valid power-of-two `q_`.
- `POPCOUNT_MACRO` maps to 32-bit popcount path; misuse with wider types can truncate semantics.

**Study notes**
- This file is intentionally “macro-heavy” for compile-time expression use.
- Include guard path still reflects original Fuchsia source lineage.

---

### `sources/graphics/mesa/src/vulkan/runtime/radix_sort/common/util.c`

**Purpose**
- Implements small, performance-oriented 32-bit power-of-two and MSB utilities used by runtime logic.

**Important symbols / behavior**
- `is_pow2_u32(n)`: true for nonzero powers of two.
- `pow2_ru_u32(n)`: round up to next power of two; returns `0` for input `0` via unsigned wraparound; asserts `n <= 0x80000000`.
- `pow2_rd_u32(n)`: round down to power of two using `msb_idx_u32`; asserts `n > 0`.
- `msb_idx_u32(n)`: 0-based MSB index; asserts `n > 0`.
  - MSVC: `_BitScanReverse`.
  - GNU-family: `__builtin_clz(n) ^ 31` (equivalent to `31 - clz`).

**Dependencies**
- Local API header: `util.h`.
- `<assert.h>`.
- MSVC path includes `<intrin.h>`.

**Integration role**
- Runtime-safe primitives for sizing buckets/blocks and alignment-like decisions in radix-sort orchestration code.

**Risks**
- Behavior relies on assertions for preconditions; release builds may skip assertions.
- `pow2_ru_u32` uses unsigned overflow semantics intentionally; correct in C for unsigned, but subtle.
- Compiler support branch is strict; unknown compilers hit `#error`.

**Study notes**
- `msb_idx_u32` is the core primitive; `pow2_rd_u32` is a thin wrapper.
- Good candidate for unit tests around boundary values: `0`, `1`, `0x7fffffff`, `0x80000000`, `0xffffffff`.

---

### `sources/graphics/mesa/src/vulkan/runtime/radix_sort/common/util.h`

**Purpose**
- Public C interface for the `util.c` bit/power-of-two helpers.

**Important symbols / contracts**
- Declares:
  - `bool is_pow2_u32(uint32_t n);`
  - `uint32_t pow2_ru_u32(uint32_t n);` with documented precondition `n <= 0x80000000`, and `0 -> 0`.
  - `uint32_t pow2_rd_u32(uint32_t n);` requires `n > 0`.
  - `uint32_t msb_idx_u32(uint32_t n);` requires `n > 0`, returns 0-based bit index.
- C++ compatibility via `extern "C"`.

**Dependencies**
- `<stdbool.h>`, `<stdint.h>` only; lightweight and broadly includable.

**Integration role**
- Stable shared API boundary for common numeric helpers used across radix-sort runtime compilation units.

**Risks**
- Preconditions are documented but not type-enforced in header; callers must obey.
- No inline annotations/hints here, so performance-sensitive callsites depend on compiler optimization across TU boundaries.

**Study notes**
- Header/doc comments align closely with implementation behavior, including `pow2_ru_u32(0) == 0`.
- Include guard naming also reflects original upstream/Fuchsia-style pathing.

