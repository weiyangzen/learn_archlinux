# Research: sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/string-to-double.cc

Source group: `group-013890-89dbe10f5644`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/bignum-dtoa.cc`
- **Purpose:** Slow, exact fallback dtoa path using arbitrary-precision arithmetic; generates shortest/fixed/precision decimal digits from positive finite IEEE values.
- **Important symbols/configuration:** `BignumDtoa`, `EstimatePower`, `InitialScaledStartValues*`, `FixupMultiply10`, `GenerateShortestDigits`, `GenerateCountedDigits`, `BignumToFixed`, mode switch on `BignumDtoaMode`.
- **Dependencies:** `bignum.h` (big integer ops), `ieee.h` (`Double`/`Single` decomposition and boundary info), `utils` assertions/macros.
- **Integration role:** Called from `DoubleToStringConverter::DoubleToAscii` when fast algorithms fail; guarantees correctness where Grisu/fixed fast paths cannot decide.
- **Risks:** Heavy control flow around boundary deltas and tie handling; several assumptions guarded only by asserts (buffer capacity, non-`'9'` carry cases, value preconditions); rounding behavior differs by mode and parity.
- **Study notes:** Track invariant transitions: `v` -> scaled `(numerator/denominator)*10^k` -> fixed `decimal_point`; focus on boundary comparisons (`in_delta_room_*`) and carry propagation semantics.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/bignum-dtoa.h`
- **Purpose:** Public interface for big-number dtoa fallback.
- **Important symbols/configuration:** `enum BignumDtoaMode` (`SHORTEST`, `SHORTEST_SINGLE`, `FIXED`, `PRECISION`), `BignumDtoa(...)`.
- **Dependencies:** `utils.h` (`Vector<char>` and macros).
- **Integration role:** Contract layer used by `double-to-string.cc` to invoke exact conversion.
- **Risks:** Caller must provide sufficient buffer and valid input domain (`v > 0`, finite); behavior depends on mode-specific interpretation of `requested_digits`.
- **Study notes:** Header comments define rounding and output interpretation (`buffer * 10^(point-length)`), crucial for callers.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/bignum.cc`
- **Purpose:** Implements fixed-capacity big integer arithmetic used by exact parsing/formatting paths.
- **Important symbols/configuration:** Assignment (`AssignUInt*`, `AssignDecimalString`, `AssignPowerUInt16`), arithmetic (`AddBignum`, `SubtractBignum`, `MultiplyBy*`, `Square`), division (`DivideModuloIntBignum`), comparison (`Compare`, `PlusCompare`), normalization helpers (`Clamp`, `Align`).
- **Dependencies:** `bignum.h`, `utils.h`, STL `<algorithm>`, `<cstring>`.
- **Integration role:** Core arithmetic engine for `bignum-dtoa.cc` and `strtod.cc`.
- **Risks:** Fixed stack capacity (`kBigitCapacity`) with `UNREACHABLE` on overflow; many correctness preconditions enforced only in debug assertions; `DivideModuloIntBignum` is intentionally naive/O(n) for limited quotient ranges.
- **Study notes:** Understand value model: `bigits_buffer` + `exponent_` hidden zero-bigits; much logic depends on aligned exponents and clamped representation.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/bignum.h`
- **Purpose:** Declares bounded big integer type used internally by conversion algorithms.
- **Important symbols/configuration:** `kMaxSignificantBits=3584`, bigit layout (`kBigitSize=28`, `kBigitMask`), APIs for arithmetic/comparison/conversion, internal invariants (`IsClamped`, `EnsureCapacity`).
- **Dependencies:** `utils.h`.
- **Integration role:** Shared numeric primitive for exact dtoa/strtod subsystems.
- **Risks:** Non-growing stack buffer; exceeding capacity aborts via `DOUBLE_CONVERSION_UNREACHABLE`; copying disabled.
- **Study notes:** `BigitLength()` includes exponent-encoded hidden zero chunks; this affects comparison and alignment semantics across all operations.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/cached-powers.cc`
- **Purpose:** Stores and serves cached powers of ten approximations for fast floating conversion scaling.
- **Important symbols/configuration:** `kCachedPowers[]` table (`significand`, `binary_exponent`, `decimal_exponent`), `kCachedPowersOffset`, `kD_1_LOG2_10`, lookup functions `GetCachedPowerForBinaryExponentRange` and `...ForDecimalExponent`.
- **Dependencies:** `cached-powers.h`, `utils.h`, `diy-fp.h`.
- **Integration role:** Used by Grisu (`fast-dtoa.cc`) and strtod approximation path (`strtod.cc`) to move numbers into favorable exponent windows.
- **Risks:** Table/index math must remain consistent with `kDecimalExponentDistance`; off-by-one would silently corrupt rounding.
- **Study notes:** Validate index formula and assertion envelope (`min_exponent <= binary_exponent <= max_exponent`).

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/cached-powers.h`
- **Purpose:** Declares cached-power lookup API and constants.
- **Important symbols/configuration:** `kDecimalExponentDistance=8`, `kMinDecimalExponent=-348`, `kMaxDecimalExponent=340`, two lookup function signatures.
- **Dependencies:** `diy-fp.h`.
- **Integration role:** Shared contract between power cache implementation and consumers (`fast-dtoa`, `strtod`).
- **Risks:** Constants are ABI-level assumptions for index calculations elsewhere.
- **Study notes:** `requested_exponent` range rules here are required preconditions in callers.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/diy-fp.h`
- **Purpose:** Lightweight custom floating-point (`uint64` significand + signed exponent) for fast conversion math.
- **Important symbols/configuration:** `DiyFp`, `kSignificandSize=64`, ops `Subtract/Minus`, `Multiply/Times` (rounded 128-bit emulation), `Normalize`.
- **Dependencies:** `utils.h`.
- **Integration role:** Fundamental numeric type for Grisu and IEEE boundary computations.
- **Risks:** No signed/special-number support; many operations require aligned exponents/preconditions; rounding behavior in `Multiply` is intentional and impacts correctness bounds.
- **Study notes:** Distinguish “normalized DiyFp” expectation (MSB set) vs non-normalized intermediates.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/double-conversion.h`
- **Purpose:** Umbrella include for external users.
- **Important symbols/configuration:** Re-exports `string-to-double.h` and `double-to-string.h`.
- **Dependencies:** Those two public headers.
- **Integration role:** Single-entry API surface for library consumers.
- **Risks:** Minimal; mainly include-order/visibility coupling.
- **Study notes:** No logic; just public packaging.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/double-to-string.cc`
- **Purpose:** High-level double/float to text conversion API implementation with formatting policy (shortest/fixed/exponential/precision).
- **Important symbols/configuration:** `DoubleToStringConverter` methods (`ToShortest*`, `ToFixed`, `ToExponential`, `ToPrecision`, `DoubleToAscii`), default `EcmaScriptConverter()`, formatting helpers `CreateDecimalRepresentation`/`CreateExponentialRepresentation`.
- **Dependencies:** `fast-dtoa.h`, `fixed-dtoa.h`, `bignum-dtoa.h`, `ieee.h`, `utils.h`.
- **Integration role:** Main outward formatting layer; chooses fast path first, exact bignum fallback second.
- **Risks:** Many flag interactions (trailing zeros/points, exponent sign/width, `UNIQUE_ZERO`); buffer sizing must match mode-specific maxima.
- **Study notes:** `DoubleToAscii` is the core dispatch point; understand when fast paths return false and fallback activates.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/double-to-string.h`
- **Purpose:** Public formatting API and behavior contract.
- **Important symbols/configuration:** limits (`kMaxFixedDigits*`, `kMaxPrecisionDigits`, etc.), `Flags`, `DtoaMode`, converter constructor policy knobs, conversion methods and detailed semantics.
- **Dependencies:** `utils.h`.
- **Integration role:** Exposes configurable formatter used by embedding code (including ECMAScript default profile).
- **Risks:** Misconfigured flags can change lexical output guarantees; callers must handle `false` on unsupported ranges/special symbols.
- **Study notes:** Header comments are effectively spec-level documentation for output style and rounding expectations.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/fast-dtoa.cc`
- **Purpose:** Implements Grisu3-based fast dtoa for shortest and counted precision modes.
- **Important symbols/configuration:** `FastDtoa`, `Grisu3`, `Grisu3Counted`, `DigitGen`, `DigitGenCounted`, `RoundWeed`, `RoundWeedCounted`, target exponent range `[-60, -32]`.
- **Dependencies:** `fast-dtoa.h`, `cached-powers.h`, `diy-fp.h`, `ieee.h`.
- **Integration role:** Primary high-performance path for `DoubleToAscii`.
- **Risks:** Approximation-sensitive; returns failure for ambiguous rounding/precision cases, requiring robust fallback; correctness relies on tight interval math and cached-power bounds.
- **Study notes:** Focus on unsafe/safe interval logic and why “weed” functions can reject a candidate.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/fast-dtoa.h`
- **Purpose:** Declares fast dtoa interface/modes and output constraints.
- **Important symbols/configuration:** `FastDtoaMode`, `kFastDtoaMaximalLength` (17), single max (9), `FastDtoa(...)`.
- **Dependencies:** `utils.h`.
- **Integration role:** Contract used by `double-to-string` for optimistic conversion.
- **Risks:** Caller must treat `false` as “output unusable” and fallback.
- **Study notes:** Semantics differ between shortest and precision modes; precision mode can fail on ties.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/fixed-dtoa.cc`
- **Purpose:** Fast fixed-point dtoa for bounded exponent/fractional-digit ranges.
- **Important symbols/configuration:** `FastFixedDtoa`, internal `UInt128`, digit-fill helpers, `FillFractionals`, `RoundUp`, `TrimZeros`.
- **Dependencies:** `fixed-dtoa.h`, `ieee.h`, `<cmath>`.
- **Integration role:** Specialized fast path for `DoubleToAscii(FIXED, ...)`.
- **Risks:** Explicit range limits (`exponent <= 20`, `fractional_count <= 20`); outside range returns false; rounding may cascade across prior digits and decimal-point.
- **Study notes:** Key implementation trick: multiply fractionals by 5 and shift point instead of multiply-by-10 overflow risk.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/fixed-dtoa.h`
- **Purpose:** Declares fixed-format fast conversion API.
- **Important symbols/configuration:** `FastFixedDtoa(double, int fractional_count, ...)`.
- **Dependencies:** `utils.h`.
- **Integration role:** Consumed by high-level formatter before bignum fallback.
- **Risks:** Partial-domain algorithm; caller must handle failure path.
- **Study notes:** Output may be shorter than requested fractional digits; caller pads zeros.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/ieee.h`
- **Purpose:** Bit-level IEEE-754 helpers for double/single decomposition, boundaries, neighbors, and DiyFp conversion.
- **Important symbols/configuration:** classes `Double` and `Single`, masks/constants (`kSignMask`, `kExponentMask`, etc.), `AsNormalizedDiyFp`, `NormalizedBoundaries`, `LowerBoundaryIsCloser`, `NextDouble/PreviousDouble`.
- **Dependencies:** `diy-fp.h` and `BitCast` via `utils`.
- **Integration role:** Shared primitive for both formatting and parsing algorithms.
- **Risks:** Platform-specific NaN quiet/signaling handling (mips/hppa branches); assumptions on endianness and IEEE behavior.
- **Study notes:** Boundary calculations directly drive shortest-roundtrip guarantees in fast and bignum paths.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/string-to-double.cc`
- **Purpose:** High-level parser from text to float/double with configurable grammar flags.
- **Important symbols/configuration:** `StringToDoubleConverter::StringToIeee` template pipeline; helpers for whitespace, substring matching, radix parsing (`RadixStringToIeee`), hex-float detection (`IsHexFloatString`), separators, infinity/NaN handling.
- **Dependencies:** `string-to-double.h`, `ieee.h`, `strtod.h`, `utils.h`, STL locale/cmath.
- **Integration role:** Public parsing front-end; normalizes lexical forms then delegates decimal numeric core to `StrtodTrimmed/StrtofTrimmed`.
- **Risks:** Many mode flags interact (hex/octal/junk/spaces/case/separator); subtle processed-character accounting; parser paths differ for char vs uc16.
- **Study notes:** Separate concerns: lexical acceptance here, correctly-rounded decimal conversion in `strtod.cc`.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/string-to-double.h`
- **Purpose:** Public configurable parsing API definition.
- **Important symbols/configuration:** `Flags` enum (`ALLOW_HEX`, `ALLOW_OCTALS`, `ALLOW_HEX_FLOATS`, whitespace/junk/case options), constructor parameters (`empty_string_value`, `junk_string_value`, symbols, separator), parse methods for `char`/`uc16` and float/double.
- **Dependencies:** `utils.h`.
- **Integration role:** External contract for parsing behavior customization.
- **Risks:** Incorrect flag combos can yield surprising acceptance/rejection; deprecated alias `ALLOW_CASE_INSENSIBILITY` retained.
- **Study notes:** Header examples document exact semantics for junk handling and alternate radices.

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/strtod.cc`
- **Purpose:** Core correctly-rounded decimal-to-binary conversion engine (double/float), including fast guess + exact correction.
- **Important symbols/configuration:** `Strtod`, `StrtodTrimmed`, `Strtof`, `StrtofTrimmed`; helper pipeline `TrimAndCut`, `ReadDiyFp`, `DoubleStrtod`, `DiyFpStrtod`, `CompareBufferWithDiyFp`, `ComputeGuess`; bounds (`kMaxDecimalPower=309`, `kMinDecimalPower=-324`).
- **Dependencies:** `bignum.h`, `cached-powers.h`, `ieee.h`, `strtod.h`.
- **Integration role:** Numeric backend called by `string-to-double.cc` after lexical normalization.
- **Risks:** Mixed fast/slow correctness path complexity; relies on compile-time `DOUBLE_CONVERSION_CORRECT_DOUBLE_OPERATIONS`; fallback compares against boundaries using bignum for tie/near-tie correctness.
- **Study notes:** Understand two-stage strategy: produce maybe-correct guess quickly, then boundary comparison decides final rounding (including round-to-even).

## `sources/desktop/qtbase/src/3rdparty/double-conversion/double-conversion/strtod.h`
- **Purpose:** Declares low-level decimal digit buffer to float/double conversion API.
- **Important symbols/configuration:** `Strtod`, `Strtof`, `StrtodTrimmed`, `StrtofTrimmed`, utility `TrimTrailingZeros`.
- **Dependencies:** `utils.h`.
- **Integration role:** Internal numeric interface used by `string-to-double` parser layer.
- **Risks:** Strict preconditions on input buffer format (digits only, no sign/dot, no leading zero, non-empty) for non-trimmed APIs.
- **Study notes:** `Trimmed` variants assume caller already canonicalized digits/exponent; violating that undermines correctness guarantees.

