# Research: sources/desktop/qtbase/src/corelib/text/qstaticlatin1stringmatcher.qdoc

Source group: `group-014245-8bf5af81820e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/text/qregularexpression.cpp`

- **Purpose:** Full implementation of `QRegularExpression`, `QRegularExpressionMatch`, and `QRegularExpressionMatchIterator` on top of PCRE2-16, including compile, match, global iteration, wildcard conversion, escaping, diagnostics, and docs.
- **Important symbols/config:** `QRegularExpressionPrivate`, `QRegularExpressionMatchPrivate`, `QRegularExpressionMatchIteratorPrivate`; `convertToPcreOptions(...)`; `compilePattern()`, `doMatch()`, `safe_pcre2_match_16()`, `optimizePattern()`; env var `QT_ENABLE_REGEXP_JIT`; always compiles with `PCRE2_UTF`; partial match flags `PCRE2_PARTIAL_SOFT/HARD`.
- **Dependencies:** PCRE2 (`pcre2.h`), QtCore primitives (`QStringView`, `QMutex`, `QSharedData`, `QDataStream`, `QDebug`), macOS Rosetta check (`qt_mac_runningUnderRosetta()`).
- **Integration role:** Backend used by Qt string APIs and any feature that needs Perl-compatible regex, including validation, searching, splitting, replacing, and `QString` regex overloads.
- **Risks:** Data-parser hot path; regex complexity/ReDoS concerns are externalized to pattern choice; `DontCheckSubjectStringMatchOption` can bypass UTF-16 safety checks (explicitly warned as crash/security risk); duplicate named captures `(?J)` are not supported (warning emitted); global-match empty-match advancement logic is delicate (CRLF + surrogate handling).
- **Study notes:** Match flow is `match()/matchView()` -> `doMatch()`; lazy compile + copy-on-write with `isDirty`; thread-local JIT stack allocation retries on `PCRE2_ERROR_JIT_STACKLIMIT`; partial-match lookbehind offsets are adjusted to emulate legacy PCRE1 behavior.

## `sources/desktop/qtbase/src/corelib/text/qregularexpression.h`

- **Purpose:** Public API contract for Qt regex types and options.
- **Important symbols/config:** `QRegularExpression::PatternOption`, `MatchType`, `MatchOption`, `WildcardConversionOption`; `matchView/globalMatchView` (newer API); deprecations for old `QStringView` overload names in 6.8; `QAnyStringView`-based named-capture APIs.
- **Dependencies:** QtCore string/view/shared-data/debug/datastream infrastructure.
- **Integration role:** Stable front door for regex usage across QtCore and user code; defines ABI-visible operators, hashing, serialization, and range-for iterator support.
- **Risks:** API misuse risks include moved-from object constraints, lifetime requirements for `matchView/globalMatchView` inputs, and no compile-time enforcement for invalid named-group queries.
- **Study notes:** Equality is semantic (`pattern` + `patternOptions`), not compiled-code identity; iterator range support is implemented through internal `QtPrivate` sentinel/iterator types.

## `sources/desktop/qtbase/src/corelib/text/qstaticlatin1stringmatcher.h`

- **Purpose:** Compile-time optimized Latin-1 substring matcher using a Boyer-Moore-style searcher.
- **Important symbols/config:** `QtPrivate::q_boyer_moore_searcher`, `QStaticLatin1StringMatcher<CS,N>`, helpers `qMakeStaticCaseSensitiveLatin1StringMatcher` and case-insensitive variant; disabled on GHS (`QT_STATIC_BOYER_MOORE_NOT_SUPPORTED`).
- **Dependencies:** `QLatin1StringMatcher` hash functors (`QCaseSensitiveLatin1Hash` / case-insensitive hash), `QStringView`, `QLatin1StringView`, C++ iterator/hash facilities.
- **Integration role:** Fast path for parser-like code where pattern is known at compile time and reused frequently.
- **Risks:** Template assumes literal-driven `N` and rejects tiny patterns (`N > 2`); correctness depends on hash/equality strategy used in searcher; `from` is not explicitly clamped for negative values in this snippet (caller contract matters).
- **Study notes:** Two haystack types (`QLatin1StringView` and `QStringView`) are supported with one templated helper; skip table is fixed 256-byte aligned storage.

## `sources/desktop/qtbase/src/corelib/text/qstaticlatin1stringmatcher.qdoc`

- **Purpose:** Developer documentation for `QStaticLatin1StringMatcher`.
- **Important symbols/config:** Describes template parameters `CS` and `N`, construction via `qMakeStatic...` helpers, `indexIn()` usage, and compile-time setup rationale.
- **Dependencies:** References `QLatin1StringMatcher`, `QStaticByteArrayMatcher`, `QByteArrayMatcher`.
- **Integration role:** Explains intended usage patterns (static constexpr matcher in parsing/search code).
- **Risks:** Notes unsupported platform (INTEGRITY OS), which is relevant for portability planning.
- **Study notes:** Docs emphasize benefit even for one-off searches because preprocessing is compile-time.

## `sources/desktop/qtbase/src/corelib/text/qstring.h`

- **Purpose:** Core `QString` declaration plus large inline implementation surface for string operations, conversions, comparisons, views, and interoperability.
- **Important symbols/config:** `QString` with `QArrayDataPointer<char16_t>` storage/COW; extensive overload set (`indexOf/lastIndexOf/count/contains`, conversions, `arg`, slicing, encoding bridges); regex-enabled methods guarded by `QT_CONFIG(regularexpression)`; ASCII-cast behavior controlled by `QT_NO_CAST_FROM_ASCII` / `QT_RESTRICTED_CAST_FROM_ASCII`.
- **Dependencies:** Many Qt text/view types (`QStringView`, `QLatin1StringView`, `QAnyStringView`, `QUtf8StringView`), algorithms layer (`qstringalgorithms.h`), tokenizer/converter infrastructure.
- **Integration role:** Central string type for Qt; inlines delegate heavily to `QtPrivate::*` algorithms for performance and consistency.
- **Risks:** Huge parser/data-processing attack surface; implicit ASCII/UTF-8 conversions can hide encoding assumptions; raw-data APIs (`fromRawData`, view-based constructors) require strict lifetime discipline.
- **Study notes:** This header is tightly coupled with `qstringalgorithms.h` and regex APIs; many behaviors are compile-time/config-dependent, so build flags materially change semantics and overload availability.

## `sources/desktop/qtbase/src/corelib/text/qstring_mips_dsp_asm.S`

- **Purpose:** MIPS DSP assembly accelerators for Unicode compare and Latin1/UTF-16 conversion hot paths.
- **Important symbols/config:** `qt_ucstrncmp_mips_dsp_asm`, `qt_fromlatin1_mips_asm_unroll8`, `qt_fromlatin1_mips_asm_unroll4`, `qt_toLatin1_mips_dsp_asm`; alignment-sensitive branches; endian-sensitive macro `EXTRACT_HALVES_x2`; DSPR2 conditional path.
- **Dependencies:** MIPS DSP instruction set and macros from `qt_mips_asm_dsp_p.h`.
- **Integration role:** Architecture-specific performance backend selected by platform build/dispatch for core string routines.
- **Risks:** Hand-written assembly is brittle (ABI, alignment, endianness, toolchain quirks); correctness depends on strict calling/length preconditions (e.g., comments note `len==0` handled by caller in one path).
- **Study notes:** Code contains three execution strategies for compare (`both aligned`, `one aligned`, `both unaligned`) and unrolled conversion loops optimized for throughput.

## `sources/desktop/qtbase/src/corelib/text/qstringalgorithms.h`

- **Purpose:** Public/internal algorithm declaration layer for cross-encoding string ops used by `QString`, `QStringView`, `QLatin1StringView`, UTF-8 views, and regex wrappers.
- **Important symbols/config:** `compareStrings`, `equalStrings`, `startsWith`, `endsWith`, `findString`, `lastIndexOf`, `count`, conversion helpers, `isValidUtf16`, regex overload adapters in `QtPrivate`; constexpr length helpers with compile-time/runtime threshold logic.
- **Dependencies:** `qbytearrayalgorithms.h`, string forward declarations, Qt feature macros (`QT_CONFIG(regularexpression)`), `q20::is_constant_evaluated`.
- **Integration role:** Shared implementation contract that prevents duplicated algorithm logic across string classes.
- **Risks:** Overload matrix is large and easy to misuse/ambiguate; regex helper overload split is marked for Qt7 cleanup, indicating technical debt in API layering.
- **Study notes:** Header mostly declares exported functions; real algorithm bodies live elsewhere, so behavior/perf auditing needs corresponding `.cpp` files.

## `sources/desktop/qtbase/src/corelib/text/qstringalgorithms_p.h`

- **Purpose:** Private template utilities implementing trim/simplify/replace mechanics for Qt string-like containers.
- **Important symbols/config:** `QStringAlgorithms<StringType>`; `trimmed_helper_positions`, `simplified_helper`, `replace_helper` and strategy variants (`replace_into_copy`, `replace_equal_len`, `replace_shrink`, `replace_grow`); `QSpan<const qsizetype>` index lists.
- **Dependencies:** Internal headers `qspan.h`, `qlocale_p.h` (`ascii_isspace`), `qstring.h`.
- **Integration role:** Reusable internal engine for mutation-heavy operations while minimizing detach/reallocate overhead.
- **Risks:** Private API (explicitly unstable); pointer/memmove heavy paths demand careful bounds/aliasing correctness; surrogate handling is intentionally simplified for whitespace logic.
- **Study notes:** Performance strategy is explicit: avoid full detach-copy when possible, but allocate fresh output when growth plus sharing/capacity constraints make in-place unsafe.

## `sources/desktop/qtbase/src/corelib/text/qstringbuilder.cpp`

- **Purpose:** Documentation and minimal runtime support for `QStringBuilder` expression-template concatenation.
- **Important symbols/config:** `QAbstractConcatenable::convertFromUtf8(QByteArrayView, QChar*& )` delegates to `QUtf8::convertToUnicode`; behavior of `operator%` and optional `+` replacement via `QT_USE_QSTRINGBUILDER`.
- **Dependencies:** `qstringbuilder.h`, private UTF-8 converter (`qstringconverter_p.h`).
- **Integration role:** Supports efficient multi-part string construction by deferring allocation and batching copies.
- **Risks:** Conversion correctness and UTF-8 validation are centralized in converter; docs note undefined behavior for Latin-1 conversion if data is non-Latin1.
- **Study notes:** Most logic is template/header-side; this `.cpp` mainly provides docs and one conversion hook, so deep behavior analysis requires `qstringbuilder.h` and concatenable specializations.

