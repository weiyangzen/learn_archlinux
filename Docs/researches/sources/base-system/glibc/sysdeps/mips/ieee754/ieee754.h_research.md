# Research: sources/base-system/glibc/sysdeps/mips/ieee754/ieee754.h

Source group: `group-002822-de9c2b0340ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mips/ieee754/ieee754.h`

**Purpose**
Defines MIPS-specific bit-level views of IEEE floating-point types (`float`, `double`, `long double`) for glibc internals, including NaN classification helpers.

**Important symbols / configuration**
- Unions:
  - `union ieee754_float`
  - `union ieee754_double`
  - `union ieee854_long_double` (variant selected by `__LDBL_MANT_DIG__`)
- Field layouts adapt to:
  - `__BYTE_ORDER` (`__BIG_ENDIAN` / `__LITTLE_ENDIAN`)
  - `__FLOAT_WORD_ORDER` (relevant for mixed word ordering)
- Long double format branches:
  - `__LDBL_MANT_DIG__ == 113` (quad precision layout)
  - `== 64` (double-extended layout)
  - `== 53` (double-like layout)
- Bias constants:
  - `IEEE754_FLOAT_BIAS` = `0x7f`
  - `IEEE754_DOUBLE_BIAS` = `0x3ff`
  - `IEEE854_LONG_DOUBLE_BIAS` = `0x3fff` or `0x3ff` (format-dependent)
- NaN-aware structs (`ieee_nan`) expose `quiet_nan` bit and, for extended format, explicit integer bit (`one`).

**Dependencies**
- `<features.h>` for glibc declaration macros (`__BEGIN_DECLS`, `__END_DECLS`)
- `<bits/endian.h>` for byte-order macros
- `<float.h>` fallback for `LDBL_MANT_DIG` when `__LDBL_MANT_DIG__` absent

**Integration role**
Provides canonical internal representation contracts for MIPS math/libm/glibc code that needs precise sign/exponent/mantissa extraction and signaling-vs-quiet NaN handling across ABI/endianness variants.

**Risks**
- Bitfields are compiler/ABI-sensitive; correctness relies on exact target conventions.
- Endianness + word-order combinations are easy to get wrong and can silently corrupt classification logic.
- Conditional long-double layout means portability bugs can appear when toolchain macros differ from runtime ABI expectations.

**Study notes**
- Verify how each MIPS ABI/toolchain sets `__LDBL_MANT_DIG__`, `__BYTE_ORDER`, and `__FLOAT_WORD_ORDER`.
- Compare `ieee` vs `ieee_nan` layouts to understand signaling NaN detection strategy.
- Track consumers of these unions in libm soft-fp and classification codepaths.

---

## `sources/base-system/glibc/sysdeps/mips/ieee754/s_fmal.c`

**Purpose**
MIPS wrapper/guard for `fmal` (`long double` fused multiply-add) that enforces ABI constraints and then reuses shared soft-fp implementation.

**Important symbols / configuration**
- Includes `<sgidefs.h>` for `_MIPS_SIM` / ABI constants.
- Compile-time guard:
  - `#if _MIPS_SIM == _ABIO32`
  - `#error "long double fma being compiled for o32 ABI"`
- Delegates implementation via:
  - `#include <sysdeps/ieee754/soft-fp/s_fmal.c>`

**Dependencies**
- MIPS ABI macro definitions from `<sgidefs.h>`
- Shared soft-fp source `sysdeps/ieee754/soft-fp/s_fmal.c`

**Integration role**
Acts as an architecture gatekeeper: prevents invalid o32 builds for long-double FMA while still using common software floating-point logic for supported MIPS ABIs.

**Risks**
- Build break is intentional for o32; misconfigured build flags/toolchain could trigger unexpected failures.
- Since implementation is included from shared source, behavior changes can come from upstream soft-fp updates even if this wrapper is unchanged.

**Study notes**
- Confirm why o32 long double ABI is unsupported for this path (representation/ABI mismatch likely).
- Inspect shared `soft-fp/s_fmal.c` for actual arithmetic semantics, exceptions, and rounding behavior.

