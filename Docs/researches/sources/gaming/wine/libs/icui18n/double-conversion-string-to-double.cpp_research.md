# Research: sources/gaming/wine/libs/icui18n/double-conversion-string-to-double.cpp

Source group: `group-020105-1502e5f4d475`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icui18n/double-conversion-fast-dtoa.cpp`
- **Purpose:** Implements fast binary64/binary32 to decimal conversion (Grisu3 family) for shortest and fixed-precision modes.
- **Important symbols/config:** `kMinimalTargetExponent`, `kMaximalTargetExponent`, `RoundWeed`, `RoundWeedCounted`, `DigitGen`, `DigitGenCounted`, `Grisu3`, `Grisu3Counted`, `FastDtoa`; compiled only when `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** `double-conversion-fast-dtoa.h`, cached powers, `DiyFp`, IEEE helpers (`Double`/`Single`) for boundaries and normalization.
- **Integration role:** Core fast path used by ICU’s embedded double-conversion formatting pipeline; returns digit buffer + decimal point placement.
- **Risks:** Correctness depends on tight rounding/error bounds and overflow-safe arithmetic order; functions can return `false` on ambiguous rounding, requiring caller fallback.
- **Study notes:** `RoundWeed*` are the key correctness gates; `DigitGen*` splits integral/fractional generation and adjusts `kappa`/decimal exponent.

## `sources/gaming/wine/libs/icui18n/double-conversion-fast-dtoa.h`
- **Purpose:** Public interface for fast dtoa modes and limits.
- **Important symbols/config:** `FastDtoaMode` (`FAST_DTOA_SHORTEST`, `FAST_DTOA_SHORTEST_SINGLE`, `FAST_DTOA_PRECISION`), `kFastDtoaMaximalLength`, `kFastDtoaMaximalSingleLength`, `FastDtoa(...)`.
- **Dependencies:** `double-conversion-utils.h` (`Vector`, macros/asserts).
- **Integration role:** Contract boundary between callers and fast conversion implementation.
- **Risks:** Caller must obey preconditions (`v > 0`, finite, buffer capacity); `false` result requires alternate conversion path.
- **Study notes:** Read this first to understand output interpretation (`buffer * 10^(point-length)`).

## `sources/gaming/wine/libs/icui18n/double-conversion-ieee.h`
- **Purpose:** IEEE-754 bit-level wrappers for double/float (`Double`, `Single`) and boundary computations used by conversion algorithms.
- **Important symbols/config:** Sign/exponent/significand masks, `AsNormalizedDiyFp`, `NormalizedBoundaries`, `NextDouble`, `PreviousDouble`, NaN/infinity helpers, architecture-specific quiet/signaling NaN handling.
- **Dependencies:** `double-conversion-diy-fp.h`, `BitCast` from utils.
- **Integration role:** Numeric substrate for both dtoa and strtod sides.
- **Risks:** Highly platform-sensitive semantics (NaN bit conventions, denormals); boundary logic errors would cause pervasive rounding bugs.
- **Study notes:** `NormalizedBoundaries` + `LowerBoundaryIsCloser` explain tie handling behavior.

## `sources/gaming/wine/libs/icui18n/double-conversion-string-to-double.cpp`
- **Purpose:** Parses text into double/float with rich policy flags (spaces, junk, hex/octal, hex-floats, separators, special symbols).
- **Important symbols/config:** `kMaxSignificantDigits`, whitespace tables, `Advance`, `IsHexFloatString`, `RadixStringToIeee`, `StringToIeee` template, handling of `ALLOW_*` flags and separator behavior.
- **Dependencies:** `double-conversion-string-to-double.h`, `double-conversion-strtod.h`, IEEE helpers, utils.
- **Integration role:** Front-door parser that normalizes input and delegates final decimal conversion to `StrtodTrimmed`/`StrtofTrimmed`.
- **Risks:** Parsing complexity and many flag combinations; ICU patch disables locale-based case folding (`ToLower` path effectively unreachable), so case-insensitive special-value parsing is constrained.
- **Study notes:** Trace order: sign/space handling → infinity/NaN path → radix-specific path → decimal significand/exponent path.

## `sources/gaming/wine/libs/icui18n/double-conversion-string-to-double.h`
- **Purpose:** Defines `StringToDoubleConverter` API and behavior flags.
- **Important symbols/config:** `Flags` enum (`ALLOW_HEX`, `ALLOW_OCTALS`, `ALLOW_TRAILING_JUNK`, `ALLOW_HEX_FLOATS`, etc.), constructor policy parameters (`empty_string_value`, `junk_string_value`, symbols, separator), `StringToDouble/StringToFloat`.
- **Dependencies:** `double-conversion-utils.h`.
- **Integration role:** User-facing configuration surface for parsing semantics in ICU-embedded double-conversion.
- **Risks:** Misconfigured flags can silently change accepted syntax and junk handling.
- **Study notes:** Header comments are effectively the spec; examples document non-obvious edge behavior.

## `sources/gaming/wine/libs/icui18n/double-conversion-strtod.cpp`
- **Purpose:** Precise decimal-to-binary conversion backend with fast guesses + exact correction logic.
- **Important symbols/config:** decimal power bounds, `TrimAndCut`, `ReadUint64`, `DoubleStrtod`, `DiyFpStrtod`, `CompareBufferWithDiyFp`, `ComputeGuess`, `StrtodTrimmed`, `StrtofTrimmed`, `SanitizedDoubletof`.
- **Dependencies:** bignum, cached powers, IEEE wrappers, utils, strtod header.
- **Integration role:** Accuracy engine used by string parser and any direct `Strtod/Strtof` callers.
- **Risks:** Precision/rounding correctness depends on error tracking and fallback comparison; architecture macro `DOUBLE_CONVERSION_CORRECT_DOUBLE_OPERATIONS` gates important fast path assumptions.
- **Study notes:** Key pattern is “cheap guess, then boundary comparison for ties/ambiguity”.

## `sources/gaming/wine/libs/icui18n/double-conversion-strtod.h`
- **Purpose:** Declares strtod/strtof conversion entry points and trimmed variants.
- **Important symbols/config:** `Strtod`, `Strtof`, `StrtodTrimmed`, `StrtofTrimmed`, inline `TrimTrailingZeros`.
- **Dependencies:** `double-conversion-utils.h`.
- **Integration role:** Shared interface between parser frontend and precision conversion backend.
- **Risks:** Preconditions on digit-only buffers are strict; callers must pre-normalize correctly.
- **Study notes:** Distinguish full APIs vs “Trimmed” APIs to avoid duplicate trimming work.

## `sources/gaming/wine/libs/icui18n/double-conversion-utils.h`
- **Purpose:** Foundational utilities/macros/types for the whole embedded double-conversion code.
- **Important symbols/config:** assert/unreachable macros (ICU maps to `U_ASSERT`), architecture detection for `DOUBLE_CONVERSION_CORRECT_DOUBLE_OPERATIONS`, integer typedefs, `Vector<T>`, `StringBuilder`, `BitCast`.
- **Dependencies:** ICU `uassert.h`; standard C headers; `unicode/utypes.h` guard.
- **Integration role:** Shared portability layer and minimal container abstractions used across dtoa/strtod/IEEE files.
- **Risks:** Architecture detection errors can break correctness paths; macro behavior differs by compiler/platform.
- **Study notes:** This file defines most invariants the other conversion files rely on.

## `sources/gaming/wine/libs/icui18n/double-conversion.h`
- **Purpose:** Umbrella include for double-conversion public pieces.
- **Important symbols/config:** Includes `double-conversion-string-to-double.h` and `double-conversion-double-to-string.h`; guarded by `!UCONFIG_NO_FORMATTING`.
- **Dependencies:** Those two public headers.
- **Integration role:** Single import point for consumers needing both parse and format APIs.
- **Risks:** Minimal; mainly build-configuration coupling through formatting guard.
- **Study notes:** Good top-level entry when mapping external API surface.

## `sources/gaming/wine/libs/icui18n/dt_impl.h`
- **Purpose:** Internal constants/macros for date interval/date formatting implementation (character literals as `UChar` code points).
- **Important symbols/config:** Macros for punctuation and ASCII letters (`QUOTE`, `SOLIDUS`, `LOW_A`…`CAP_Z`, etc.).
- **Dependencies:** `unicode/unistr.h`; gated by `!UCONFIG_NO_FORMATTING`.
- **Integration role:** Shared token constants used by ICU date formatting internals to avoid magic numbers.
- **Risks:** Macro namespace pollution and duplication risk across internal headers.
- **Study notes:** Pure definitions; no behavior, but heavily referenced in resource/path-building code.

## `sources/gaming/wine/libs/icui18n/dtfmtsym.cpp`
- **Purpose:** Implements `DateFormatSymbols` and related caching/loading logic for locale/calendar symbols (eras, months, weekdays, quarters, day periods, zone names, pattern chars).
- **Important symbols/config:** `gPatternChars`, last-resort symbol tables, `SharedDateFormatSymbols`, `CalendarDataSink` (resource enumeration + alias resolution), `initializeData`, array copy/disposal/comparison, zone string lazy init.
- **Dependencies:** Broad ICU stack (`ures*`, `Calendar`, `TimeZoneNames`, `UnifiedCache`, `UnicodeString`, hash/uvector utilities), plus `dt_impl.h`.
- **Integration role:** Central locale data provider for date/time formatters; mediates CLDR resource fallback across calendar types and contexts.
- **Risks:** High complexity in resource alias/fallback logic; heavy manual memory management with many arrays and ownership transfers; thread-safe lazy zone init relies on locking discipline.
- **Study notes:** This snippet is partial but shows core lifecycle: construct → load resources with fallbacks/aliases → provide getters/setters → explicit disposal.

## `sources/gaming/wine/libs/icui18n/dtitv_impl.h`
- **Purpose:** Internal constants for date interval formatting implementation.
- **Important symbols/config:** Similar `UChar` macros as `dt_impl.h`, plus interval-related constants (`MAX_E_COUNT`, `MAX_M_COUNT`, `MAX_POSITIVE_INT`).
- **Dependencies:** `unicode/unistr.h`; formatting guard.
- **Integration role:** Shared compile-time constants for interval formatting parser/formatter internals.
- **Risks:** Macro collisions and duplicated literal definitions across internal headers.
- **Study notes:** Companion to `dt_impl.h`; likely consumed by interval-specific formatter code paths.

