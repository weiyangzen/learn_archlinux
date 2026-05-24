# Research: sources/desktop/qtbase/src/corelib/text/qlatin1stringmatcher.cpp

Source group: `group-014242-c596714e9880`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/text/qbytearraymatcher.h`
- **Purpose**: Declares `QByteArrayMatcher` and constexpr/static matcher variants for fast repeated byte-pattern search (Boyer-Moore-style skip table).
- **Important symbols/config**:
  - `QByteArrayMatcher` with overloads for `QByteArray`, `QByteArrayView`, raw pointer+len.
  - Internal `Data` skip table (`uchar[256]`), pattern pointer/length, optional owned `QByteArray`.
  - `QStaticByteArrayMatcherBase` and `QStaticByteArrayMatcher<N>` build skip tables at compile time.
  - Compatibility gates: `QT_CORE_REMOVED_SINCE(6, 3)`, `Q_WEAK_OVERLOAD`, pointer-size conditionals.
- **Dependencies**: `qbytearray.h`, `q20algorithm`, STL iterator/limits.
- **Integration role**: Shared low-level primitive used by text/byte searching APIs where repeated search on stable pattern benefits from precomputation.
- **Risks**: Lifetime sensitivity for pointer-based patterns, null-vs-empty pattern behavior, signed/unsigned char indexing assumptions, ABI/API conditionals across Qt versions.
- **Study notes**: Pair with implementation (`qbytearraymatcher.cpp`) to confirm exact algorithm and edge-case semantics (`from < 0`, empty needle handling).

### `sources/desktop/qtbase/src/corelib/text/qbytearrayview.h`
- **Purpose**: Non-owning read-only contiguous byte view with broad constructor interoperability and QByteArray-like API.
- **Important symbols/config**:
  - SFINAE traits in `QtPrivate` for compatible byte/container types.
  - Constructors for pointers, arrays (known/unknown), `QByteArray`, generic contiguous containers, `std::string_view` conversion.
  - Search/count/compare/conversion methods (`indexOf`, `lastIndexOf`, numeric parsing, UTF-8 validity).
  - Strong ordering hooks (`comparesEqual`, `compareThreeWay`) and null/empty distinction.
  - Inline implementations for char search (`findByteArray`, `lastIndexOf`).
- **Dependencies**: `qbytearrayalgorithms.h`, `qcompare.h`, `qarraydata.h`, STL `<string_view>`, `<type_traits>`.
- **Integration role**: Core interface type reducing overload explosion across QtCore text/byte APIs.
- **Risks**: Dangling views; UB guarded only by `Q_ASSERT` in debug; subtle constructor differences (`char[Size]` stops at first `'\0'`, `fromArray` includes full array); null vs empty semantics can alter behavior.
- **Study notes**: Track callouts to `QtPrivate::*` helpers (many defined elsewhere) and verify release-build behavior where assertions are compiled out.

### `sources/desktop/qtbase/src/corelib/text/qbytearrayview.qdoc`
- **Purpose**: Official API docs for `QByteArrayView` semantics, overload rationale, lifetime contract, and behavior guarantees/warnings.
- **Important symbols/config**:
  - Clarifies interface-type intent, pass-by-value guidance, and overload strategy (`char`, `QByteArray` companion overloads).
  - Documents constructor constraints and notable inconsistency between literal/pointer behaviors.
  - Explicit UB notes for slicing/chop/truncate bounds.
  - Documents conversion APIs, numeric parsing rules (C locale), UTF-8 interpretation in cross-type comparisons.
- **Dependencies**: QDoc snippets and includes from `qstring.qdocinc`/example snippets.
- **Integration role**: Contract source for users and maintainers; critical for preserving compatibility when changing constructors/search semantics.
- **Risks**: Drift risk between docs and code (especially evolving constructor semantics and deprecations).
- **Study notes**: Good checklist for writing tests around null/empty, array constructor behavior, and negative `from` indexing semantics.

### `sources/desktop/qtbase/src/corelib/text/qchar.cpp`
- **Purpose**: Implements Unicode property lookup, classification, case conversion, decomposition/composition, and normalization helpers for `QChar`/`QString`.
- **Important symbols/config**:
  - Includes generated Unicode tables (`qunicodetables.cpp`) and property lookup (`qGetProp`).
  - `FLAG()` bit-mask style used in category-based predicates (`isPrint`, `isMark`, `isPunct`, etc.).
  - Hangul constants + algorithmic decomposition/composition per UAX #15.
  - Case conversion pipeline (`convertCase_helper`, `fullConvertCase`, special-case tables).
  - Normalization helpers: decomposition, canonical ordering, quick-check logic.
- **Dependencies**: `qunicodetables_p.h`, generated table data, `QString`, standard algorithms.
- **Integration role**: Foundational Unicode engine beneath `QString`, collation prep, case-insensitive compare, normalization-sensitive text operations.
- **Risks**: Data-parser critical path; correctness depends on generated Unicode tables and surrogate handling; pointer invalidation during in-place `QString` modifications is handled but fragile; version-gated Unicode behavior can surprise callers.
- **Study notes**: Follow call chain into `qstring.cpp` normalization entry points; verify behavior around lone surrogates and unicode-version filtering.

### `sources/desktop/qtbase/src/corelib/text/qchar.h`
- **Purpose**: Public declaration of `QLatin1Char` and `QChar`, including Unicode enums, constructors, classification/conversion APIs, comparisons, and literals.
- **Important symbols/config**:
  - Extensive enums: `Category`, `Script`, `Direction`, `Decomposition`, `JoiningType`, `UnicodeVersion`.
  - Constructor policy via template traits distinguishing implicit vs explicit conversion chars; ASCII-cast macro gates.
  - Fast inline ASCII-path checks for predicates (`isLetter`, `isNumber`, etc.) before full table lookup.
  - Surrogate utilities (`requiresSurrogates`, `surrogateToUcs4`, `high/lowSurrogate`).
  - Strong ordering declarations and `std::hash<QChar>` specialization.
- **Dependencies**: `qglobal.h`, `qcompare.h`, `QString` forward-decl, Qt version/remove macros.
- **Integration role**: ABI-stable surface for nearly all Unicode-aware APIs in QtCore.
- **Risks**: Compile-time macro matrix (`QT_NO_CAST_FROM_ASCII`, removed-since guards) can change overload resolution; implicit-conversion policy changes (notably Qt 6.9) may break source compatibility.
- **Study notes**: Compare with `qchar.cpp` for which methods are constexpr/inline fast path vs table-driven runtime.

### `sources/desktop/qtbase/src/corelib/text/qcollator.cpp`
- **Purpose**: Cross-platform `QCollator`/`QCollatorSortKey` front-end logic: lifecycle, COW detach semantics, defaults, docs, and thread-local default-collator helpers.
- **Important symbols/config**:
  - `GenerationalCollator` + `QThreadStorage` + `QLocalePrivate::s_generation` for locale-change-aware cached default compare/sort-key.
  - `QCollator::detach()` establishes/duplicates private state and marks dirty.
  - Equality compares config fields (`locale`, case, numeric, punctuation flags), not backend handle identity.
- **Dependencies**: `qcollator_p.h`, `qlocale_p.h`, `qthreadstorage.h`.
- **Integration role**: Platform-agnostic control plane; delegates actual comparison/sort key generation to backend files.
- **Risks**: Shared private state and lazy init require careful thread-safety assumptions; moved-from objects explicitly partially formed; default thread-local cache stale unless generation tracking is correct.
- **Study notes**: Read with backend `compare/sortKey` implementations to understand fallback behavior when backend initialization fails.

### `sources/desktop/qtbase/src/corelib/text/qcollator.h`
- **Purpose**: Public API for locale-aware collation and sort keys.
- **Important symbols/config**:
  - `QCollator` options: locale, case sensitivity, numeric mode, punctuation handling.
  - Overloads for `QString`, `QStringView`, raw `QChar*` + length.
  - Stateless helpers `defaultCompare()` / `defaultSortKey()`.
  - `QCollatorSortKey` shared-data object with weak ordering compare.
- **Dependencies**: `QString`, `QStringList`, `QLocale`, shared data pointer infra.
- **Integration role**: User-facing entry point; backend-neutral wrapper over platform collation engines.
- **Risks**: Header marks trivial API but behavior strongly backend-dependent; sort keys only comparable when generated by same collator configuration.
- **Study notes**: Keep docs aligned with backend limitations (e.g., C locale on Darwin, POSIX fallback feature gaps).

### `sources/desktop/qtbase/src/corelib/text/qcollator_icu.cpp`
- **Purpose**: ICU backend for `QCollatorPrivate::init/cleanup`, `QCollator::compare`, `sortKey`, and sort-key compare.
- **Important symbols/config**:
  - Creates ICU collator with locale BCP47 name (underscore form).
  - Sets ICU attributes: normalization ON, strength by case sensitivity, numeric collation, alternate handling for punctuation.
  - Fallback to `QtPrivate::compareStrings` if collator unavailable.
  - Size-retry loop for `ucol_getSortKey`.
- **Dependencies**: ICU headers (`ucol.h`, `ustring.h`, `ures.h`), `qlocale_p.h`.
- **Integration role**: Primary Unix backend when ICU enabled; highest feature coverage.
- **Risks**: Truncation comments (`QTBUG-105038`) around size types; ICU status failures degrade to warnings/fallback; configuration mismatch with docs possible if ICU semantics shift.
- **Study notes**: Audit status handling paths and verify locale-name conversion consistency with other locale APIs.

### `sources/desktop/qtbase/src/corelib/text/qcollator_macx.cpp`
- **Purpose**: macOS/CoreServices collation backend.
- **Important symbols/config**:
  - Initializes `LocaleRef` and `CollatorRef`; maps options for case/numeric/punctuation.
  - Explicit C-locale special case: no collator created; compare falls back to `QStringView::compare`.
  - `sortKey()` uses `UCGetCollationKey` with retry on `kUCOutputBufferTooSmall`.
- **Dependencies**: CoreFoundation/CoreServices APIs, `qcore_mac_p.h`, `qlocale_p.h`.
- **Integration role**: Native Apple collation path when ICU isn’t used on Darwin.
- **Risks**: No C-locale sort-key support (warns and returns null-ish key); backend API return/status handling is coarse; platform API quirks can alter deterministic ordering.
- **Study notes**: Check interplay with public note “sort keys unsupported for C locale on Darwin.”

### `sources/desktop/qtbase/src/corelib/text/qcollator_p.h`
- **Purpose**: Private backend abstraction for `QCollator`.
- **Important symbols/config**:
  - Typedef matrix for `CollatorType`/`CollatorKeyType` by platform (`ICU`, `macOS`, `Win`, POSIX).
  - `QCollatorPrivate` state: refcount, locale/options, `dirty`, backend handle, `isC()`, `ensureInitialized()`.
  - `QCollatorSortKeyPrivate` shared-data wrapper storing backend-specific key payload.
- **Dependencies**: private Qt headers, platform headers (`unicode/ucol.h`, CoreServices, Win).
- **Integration role**: Central bridge enabling single public API over multiple backend implementations.
- **Risks**: Private ABI and compile-time backend branching; mistakes in `dirty/init/cleanup` contract leak handles or desync options.
- **Study notes**: Good map for understanding per-platform differences in key representation and lifecycle.

### `sources/desktop/qtbase/src/corelib/text/qcollator_posix.cpp`
- **Purpose**: POSIX fallback backend for collation when ICU/native advanced APIs are unavailable.
- **Important symbols/config**:
  - `init()` warns about unsupported features/locales beyond C or system collation.
  - Compare path: C locale uses `QStringView::compare`; else converts to `wchar_t` and uses `std::wcscoll`.
  - Sort key uses `std::wcsxfrm` with dynamic resize and NUL termination.
- **Dependencies**: C wide-char locale functions (`wcscoll`, `wcsxfrm`), Qt `QVarLengthArray`.
- **Integration role**: Minimal portability fallback backend.
- **Risks**: Limited feature support; behavior tied to process/system locale state; wchar conversion correctness and locale availability affect determinism.
- **Study notes**: Verify warning visibility in apps; test system-locale behavior in environments with varied libc locale data.

### `sources/desktop/qtbase/src/corelib/text/qcollator_win.cpp`
- **Purpose**: Windows backend for string compare and sort-key generation using NLS APIs.
- **Important symbols/config**:
  - Option bitmask in `collator` (`NORM_IGNORECASE`, `SORT_DIGITSASNUMBERS`, `NORM_IGNORESYMBOLS`).
  - `CompareStringEx` result normalization (`ret - 2`) per WinAPI contract.
  - `LCMapStringEx(LCMAP_SORTKEY|flags)` used for sort keys.
  - Handles empty string specially in `sortKey()`.
- **Dependencies**: `qt_windows.h`, Win32 APIs, `qlocale_p.h`.
- **Integration role**: Native Windows collation path.
- **Risks**: API failures return warnings and compare-as-equal fallback (can destabilize strict weak ordering); Wine compatibility caveat noted; size truncation comments indicate potential limits for huge inputs.
- **Study notes**: Check error paths for sort-key generation and implications of returning null sort key for empty strings.

### `sources/desktop/qtbase/src/corelib/text/qdoublescanprint_p.h`
- **Purpose**: Internal portability shim for C-locale double scan/print when `double-conversion` is unavailable or during bootstrap.
- **Important symbols/config**:
  - Multiple compile-time branches: MSVC (`_sscanf_l/_snprintf_l`), bootstrapped plain `sscanf/snprintf`, POSIX `sscanf_l/snprintf_l`, or include `double-conversion`.
  - Macros: `QT_CLOCALE_HOLDER`, `QT_CLOCALE`.
  - `QCLocaleT` RAII holder for MSVC-created `"C"` locale.
- **Dependencies**: platform C runtime locale APIs, optional `double-conversion`.
- **Integration role**: Keeps numeric parse/format locale-stable (C locale) in constrained build configurations.
- **Risks**: Platform assumptions about NULL/“C” locale validity; branch complexity can hide behavioral differences between build modes.
- **Study notes**: Confirm which branch is active in target build flags (`QT_BOOTSTRAPPED`, `QT_NO_DOUBLECONVERSION`, compiler/platform).

### `sources/desktop/qtbase/src/corelib/text/qlatin1stringmatcher.cpp`
- **Purpose**: Implements `QLatin1StringMatcher` for repeated substring search in Latin-1 haystacks (`QLatin1StringView` and `QStringView`).
- **Important symbols/config**:
  - Stores pattern view + case sensitivity + union of precomputed searchers.
  - `setSearcher()/freeSearcher()` manage placement-new/destructor for active union member.
  - Case-insensitive path pre-folds first up to 256 bytes; handles longer pattern tail via incremental verification (`restNeedle` check).
  - `indexIn_helper` preserves historical negative-`from` behavior.
- **Dependencies**: `qlatin1stringmatcher.h`, Qt string views.
- **Integration role**: Performance helper analogous to `QStringMatcher`/`QByteArrayMatcher` for Latin-1 workloads.
- **Risks**: Pattern lifetime must outlive matcher; union lifecycle correctness is manual; case-insensitive long-needle logic is more complex and easy to regress.
- **Study notes**: Benchmark against direct `indexOf` to validate intended speedup threshold and correctness for edge cases (`from`, empty pattern, >256 needle).

### `sources/desktop/qtbase/src/corelib/text/qlatin1stringmatcher.h`
- **Purpose**: Declares matcher and internal hashed Boyer-Moore searcher specialized for Latin-1 case-sensitive/insensitive matching.
- **Important symbols/config**:
  - `q_boyer_moore_searcher_hashed_needle` template with 256-byte skip table.
  - Hash functors: `QCaseSensitiveLatin1Hash`, `QCaseInsensitiveLatin1Hash` with static lowercase map.
  - `QLatin1StringMatcher` API: pattern/case setters, `indexIn` overloads for Latin1 and UTF-16 views.
  - `QtPrivate::isLatin1OrUtf16View` trait constrains helper template usage.
- **Dependencies**: `qstring.h`, `q20algorithm`, STL iterator/hash/limits.
- **Integration role**: Header-level algorithm and type plumbing supporting cpp implementation.
- **Risks**: Manual char folding table correctness is critical; algorithm assumes random-access iterators and byte-domain hashing.
- **Study notes**: Validate table entries for special Latin-1 cases (`0xD7`, `0xDF` comments) and behavior parity with locale-insensitive expectations.

### `sources/desktop/qtbase/src/corelib/text/qlatin1stringview.h`
- **Purpose**: Non-owning Latin-1 string view type (`QLatin1StringView`/legacy alias), bridging Qt/ASCII/UTF-16 APIs.
- **Important symbols/config**:
  - Constructors from C strings, pointer ranges, `QByteArray`, `QByteArrayView`.
  - Rich search/compare/count/convert API; many operations forward to `QtPrivate` generic string algorithms.
  - Direct byte-based char lookup routes through `QByteArrayView` for Latin-1-range chars.
  - Strong ordering cross-type hooks (`QChar`, `QStringView`, `QByteArrayView`, `const char*`) with ASCII-cast macro gates.
  - Slicing/truncation APIs mirror modern Qt view style.
- **Dependencies**: `qbytearrayview.h`, `qchar.h`, `qstringview.h`, compare/tokenize infrastructure.
- **Integration role**: Key adapter between byte-oriented Latin-1 data and broader Unicode APIs.
- **Risks**: Lifetime/dangling view hazards; null vs empty distinctions; compile-time aliasing via `Q_L1S_VIEW_IS_PRIMARY` can affect source compatibility; mixed-type comparison semantics can be subtle.
- **Study notes**: Examine companion cpp for exported helpers (`equal_helper`, `compare_helper`) and ensure UTF-8-vs-Latin1 comparison paths are intentional.

