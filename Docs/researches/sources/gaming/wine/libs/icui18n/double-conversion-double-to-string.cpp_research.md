# Research: sources/gaming/wine/libs/icui18n/double-conversion-double-to-string.cpp

Source group: `group-020104-7f798c9fa380`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icui18n/decNumberLocal.h`
- **Purpose:** Internal config/type/macro hub for ICU’s embedded `decNumber` implementation (arbitrary precision + fixed decimal float formats).
- **Important symbols/config:** `DECLITEND`, `DECUSE64`, `DECCHECK/DECALLOC/DECTRACE`, `DECBUFFER`, `DECDPUN`-dependent tables/macros (`DECDPUNMAX`, `D2UTABLE`, `D2U`, `SD2U`), endian-aware accessors (`DFWORD/DFBYTE`), many DPD decode/encode helpers (`GETCOEFF*`, `DFIS*`, `CANONDPD*`).
- **Dependencies:** `decContext.h`, prior inclusion of `decNumber.h` / `decSingle.h` / `decDouble.h` / `decQuad.h`; shared tables/functions declared extern (`DECCOMBMSD`, `DECCOMBFROM`, etc.).
- **Integration role:** Core compile-time contract across decNumber modules; drives memory layout, digit packing, decimal-float decoding, special-value checks, and fast-path predicates.
- **Risks:** Heavy macro metaprogramming, strict assumptions on `DECDPUN` and endianness, aliasing-sensitive byte conversion macros (`UBTOUI/UBFROMUI`), and format-specific constants can silently break correctness/perf if port settings are wrong.
- **Study notes:** Trace `DECDPUN` and `DECPMAX` definitions in includers first; then follow `GETCOEFF*` and `DFIS*` usage in concrete decSingle/decDouble codepaths.

### FILE: `sources/gaming/wine/libs/icui18n/decimfmt.cpp`
- **Purpose:** Main C++ implementation of ICU `DecimalFormat`: construction, property mutation, formatting/parsing, pattern application, and compatibility bridges to legacy `NumberFormat`.
- **Important symbols/config:** `DecimalFormatFields` state object; `touch()/touchNoError()` rebuild pipeline; lazy atomics `atomicParser`/`atomicCurrencyParser`; fast integer formatting gate (`setupFastFormat`, `fastFormatDouble`, `fastFormatInt64`, `doFastFormatInt32`); attribute switch for `UNUM_*`.
- **Dependencies:** ICU number stack (`number_mapper`, `number_patternstring`, `number_decimalquantity`, `numparse_impl`), `DecimalFormatSymbols`, `PatternParser`, `NumberPropertyMapper`, `UFormattedNumberData`, `Formattable`.
- **Integration role:** Public API façade over modern formatter/parser engines, plus backward-compatible behavior and state mirroring into `NumberFormat` base fields.
- **Risks:** Many silent-fail/OOM fallbacks via `fields == nullptr`; frequent mutable rebuilds on property set; TODOs around parse-all-input and parseError handling; unusual line in `setRoundingMode` calling `NumberFormat::setMaximumIntegerDigits(roundingMode)` is worth targeted audit.
- **Study notes:** Start from `touch()` lifecycle, then parser lazy-init compare-exchange logic, then fast-path eligibility (`equalsDefaultExceptFastFormat`) to understand perf-sensitive behavior.

### FILE: `sources/gaming/wine/libs/icui18n/displayoptions.cpp`
- **Purpose:** Implements `DisplayOptions` builder/value object and C API string↔enum mappings for grammatical case, plural category, and noun class.
- **Important symbols/config:** `DisplayOptions::Builder`, default enum initialization to `*_UNDEFINED`, identifier tables (`grammaticalCaseIds`, `pluralCategoryIds`, `nounClassIds`), C API helpers `udispopt_get*Identifier` / `udispopt_from*Identifier`.
- **Dependencies:** `unicode/displayoptions.h`, `unicode/udisplayoptions.h`, ICU `uprv_strcmp`, `UPRV_LENGTHOF`.
- **Integration role:** Bridge layer for typed C++ options and stable C identifiers used by external callers/config serialization.
- **Risks:** String matching is exact/case-sensitive; unknown identifiers silently collapse to `UNDEFINED`; enum-order coupling to table index must remain synchronized.
- **Study notes:** Verify enum numeric values in `udisplayoptions.h` when modifying tables; add tests for round-trip mapping and unknown inputs.

### FILE: `sources/gaming/wine/libs/icui18n/double-conversion-bignum-dtoa.cpp`
- **Purpose:** Big-integer fallback dtoa engine for precise double→decimal digit generation (shortest/fixed/precision modes).
- **Important symbols/config:** `BignumDtoa`, `EstimatePower`, `InitialScaledStartValues*`, `FixupMultiply10`, `GenerateShortestDigits`, `GenerateCountedDigits`, `BignumToFixed`; rounding behavior encoded in boundary comparisons and halfway handling.
- **Dependencies:** `double-conversion-bignum.h`, `double-conversion-ieee.h`, utility asserts/macros; guarded by `!UCONFIG_NO_FORMATTING`.
- **Integration role:** Correctness fallback when fast dtoa paths fail; consumes IEEE decomposition and emits digit buffer + decimal point.
- **Risks:** Complex boundary math and carry propagation; correctness sensitive to `lower_boundary_is_closer` and even/odd tie rules; fixed-mode edge cases for very small values.
- **Study notes:** Follow flow: normalize exponent → estimate power → scale ratio → fixup to [1,10) → mode-specific digit generation.

### FILE: `sources/gaming/wine/libs/icui18n/double-conversion-bignum-dtoa.h`
- **Purpose:** Public internal interface for bignum dtoa conversion modes and function signature.
- **Important symbols/config:** `enum BignumDtoaMode` (`SHORTEST`, `SHORTEST_SINGLE`, `FIXED`, `PRECISION`), `BignumDtoa(...)` contract.
- **Dependencies:** `double-conversion-utils.h`; ICU namespace wrappers and formatting feature guard.
- **Integration role:** Shared API consumed by higher-level converter (`double-to-string.cpp`) when fast path does not complete.
- **Risks:** Caller must provide valid buffer and only finite positive inputs (per contract); misuse can cause undefined output assumptions.
- **Study notes:** Cross-check mode semantics with `DoubleToStringConverter::DoubleToAscii` mapping.

### FILE: `sources/gaming/wine/libs/icui18n/double-conversion-bignum.cpp`
- **Purpose:** Implements fixed-capacity big integer arithmetic used by dtoa fallback.
- **Important symbols/config:** `Bignum` ops (`Assign*`, `Add*`, `Subtract*`, `Multiply*`, `Square`, `DivideModuloIntBignum`, `PlusCompare`, `ToHexString`), representation (`used_bigits_`, `exponent_`, base `2^28` chunks), capacity guards via `EnsureCapacity`.
- **Dependencies:** `double-conversion-bignum.h`, `double-conversion-utils.h`, STL `<algorithm>/<cstring>`.
- **Integration role:** Arithmetic kernel for decimal conversion scaling, boundary comparisons, and digit extraction.
- **Risks:** No dynamic growth (hard capacity); many methods rely on strong preconditions/asserts; division path intentionally inefficient for large quotients (acceptable only for dtoa’s expected small quotient range).
- **Study notes:** Understand `Align()` and implicit exponent-shifted zeros; they are central to correctness of add/subtract/compare.

### FILE: `sources/gaming/wine/libs/icui18n/double-conversion-bignum.h`
- **Purpose:** Declares `Bignum` class and arithmetic/comparison API.
- **Important symbols/config:** `kMaxSignificantBits=3584`, `kBigitSize=28`, static comparisons (`Compare`, `PlusCompare`), non-copyable via `DOUBLE_CONVERSION_DISALLOW_COPY_AND_ASSIGN`.
- **Dependencies:** `double-conversion-utils.h`, ICU namespace/feature guards.
- **Integration role:** Shared data type for dtoa fallback internals.
- **Risks:** Fixed stack buffer (`kBigitCapacity`) means overflow is fatal (`UNREACHABLE`); API assumes clamped invariant and operand ordering for subtraction.
- **Study notes:** Pair this header with `.cpp` to map invariants (`Clamp`, `IsClamped`, exponent semantics) before changes.

### FILE: `sources/gaming/wine/libs/icui18n/double-conversion-cached-powers.cpp`
- **Purpose:** Provides lookup table and selection logic for cached powers of ten used in fast floating-point scaling.
- **Important symbols/config:** `kCachedPowers[]` entries (`significand`, `binary_exponent`, `decimal_exponent`), `GetCachedPowerForBinaryExponentRange`, `GetCachedPowerForDecimalExponent`, constants `kCachedPowersOffset`, `kD_1_LOG2_10`.
- **Dependencies:** `double-conversion-cached-powers.h`, `double-conversion-utils.h`, `DiyFp`.
- **Integration role:** Performance-critical support for fast dtoa algorithms to avoid expensive runtime power computation.
- **Risks:** Table/index math must stay consistent with exponent bounds and distance; off-by-one here causes incorrect digit generation downstream.
- **Study notes:** Validate index formulas against `kDecimalExponentDistance` and min/max exponent constraints during any refactor.

### FILE: `sources/gaming/wine/libs/icui18n/double-conversion-cached-powers.h`
- **Purpose:** Declares cached-power API and exponent-range constants.
- **Important symbols/config:** `kDecimalExponentDistance=8`, `kMinDecimalExponent=-348`, `kMaxDecimalExponent=340`.
- **Dependencies:** `double-conversion-diy-fp.h`.
- **Integration role:** Contract used by fast dtoa to request a near-optimal power-of-ten scale factor.
- **Risks:** Header constants are part of algorithm assumptions; mismatch with `.cpp` table layout breaks selection.
- **Study notes:** Keep this in sync with table generation source if table is ever regenerated.

### FILE: `sources/gaming/wine/libs/icui18n/double-conversion-diy-fp.h`
- **Purpose:** Defines lightweight normalized floating-point helper (`DiyFp`) for arithmetic in conversion algorithms.
- **Important symbols/config:** 64-bit significand + signed exponent, operations `Subtract`, `Multiply`, `Normalize`, static `Minus`/`Times`; MSB normalization invariant.
- **Dependencies:** `double-conversion-utils.h`.
- **Integration role:** Intermediate numeric format used by fast dtoa and cached-power machinery.
- **Risks:** Assumes non-negative finite values only; operations do not always normalize automatically; misuse of exponent/significand preconditions can silently corrupt conversion.
- **Study notes:** Track where normalization is required explicitly after multiply/subtract in callers.

### FILE: `sources/gaming/wine/libs/icui18n/double-conversion-double-to-string.cpp`
- **Purpose:** ICU-customized dispatch layer for double→ASCII conversion, preferring fast dtoa and falling back to bignum dtoa.
- **Important symbols/config:** `DtoaToBignumDtoaMode`, `DoubleToStringConverter::DoubleToAscii`; many original API methods are compiled out with `#if 0` for ICU.
- **Dependencies:** `double-conversion-double-to-string.h`, `double-conversion-fast-dtoa.h`, `double-conversion-bignum-dtoa.h`, `double-conversion-ieee.h`.
- **Integration role:** Entry point used by ICU number formatting internals for raw digit generation with sign/point metadata.
- **Risks:** ICU-specific feature reductions (`#if 0`) mean upstream docs/features may not apply; mode switch currently only fast-paths `SHORTEST` in active code, others force fallback path here.
- **Study notes:** Verify which dtoa modes are actually exercised by ICU call sites before optimizing dead/inactive paths.

### FILE: `sources/gaming/wine/libs/icui18n/double-conversion-double-to-string.h`
- **Purpose:** Declares `DoubleToStringConverter` constants, modes, and exported `DoubleToAscii` API.
- **Important symbols/config:** limits (`kBase10MaximalLength=17`, fixed/precision bounds), `DtoaMode`, `U_I18N_API` export on `DoubleToAscii`; many higher-level formatting APIs/flags disabled via `#if 0`.
- **Dependencies:** `double-conversion-utils.h`.
- **Integration role:** Stable interface for ICU-internal conversion code and tests (not full upstream converter surface).
- **Risks:** Header preserves many comments for disabled APIs; developers can misread available functionality unless they notice `#if 0`.
- **Study notes:** Treat this as a narrowed ICU fork API, not full upstream `double-conversion` class contract.

