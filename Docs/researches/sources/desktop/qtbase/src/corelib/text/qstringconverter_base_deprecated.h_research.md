# Research: sources/desktop/qtbase/src/corelib/text/qstringconverter_base_deprecated.h

Source group: `group-014246-f334c32ba96e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/text/qstringbuilder.h`
- **Purpose:** Template-based lazy string/byte concatenation (`QStringBuilder`) to reduce intermediate allocations for `QString`/`QByteArray` expressions.
- **Important symbols/config:** `QConcatenable<T>` specializations define size/append rules; `operator%` is the core builder operator; `operator+` is conditionally redirected when `QT_USE_FAST_OPERATOR_PLUS` / `QT_USE_QSTRINGBUILDER` are enabled.
- **Dependencies:** `QString`, `QByteArray`, `QStringView`, `QLatin1StringView`, UTF-8/Latin1 conversion helpers in `QAbstractConcatenable`.
- **Integration role:** Used by high-level string APIs and operators; also plugs into `operator+=` for efficient append of builder expressions.
- **Risks:** Pointer arithmetic + `memcpy` heavy paths, null/size edge cases, encoding expansion (`ExactSize=false`) requiring post-resize correctness; template overloading complexity can hide implicit conversions.
- **Study notes:** Trace `QConcatenable<QStringBuilder<A,B>>::appendTo()` and null propagation (`isNull`) to understand final materialization semantics.

### `sources/desktop/qtbase/src/corelib/text/qstringconverter.cpp`
- **Purpose:** Core runtime for encoding/decoding between UTF-8/16/32, Latin1, locale encodings, plus converter state handling and codec discovery.
- **Important symbols/config:** `QUtf8/QUtf16/QUtf32`, `QLocal8Bit`, `QStringConverter::State`, `FinalizeResult`; SIMD branches (`SSE2/AVX2/NEON`); ICU paths behind `QT_USE_ICU_CODECS`; Windows code page paths on `Q_OS_WIN`.
- **Dependencies:** `qstringconverter_p.h` traits/functions, endian helpers, SIMD intrinsics, optional ICU (`ucnv_*`), Windows APIs (`MultiByteToWideChar`, `WideCharToMultiByte`).
- **Integration role:** Backend implementation for public `QStringEncoder`/`QStringDecoder` and `QStringConverter` APIs.
- **Risks:** Data-parser critical surface: malformed UTF, partial multibyte state, BOM/endianness detection, platform divergence, callback/state lifetime for ICU converters.
- **Study notes:** Read in order: UTF-8 stateless/stateful conversion, `State::reset/clear`, interface table (`encodingInterfaces`), then `finalize()` behavior (important for chunked streams).

### `sources/desktop/qtbase/src/corelib/text/qstringconverter.h`
- **Purpose:** Public-facing wrapper classes `QStringEncoder` and `QStringDecoder` built on `QStringConverter`.
- **Important symbols/config:** Lazy wrappers `DecodedData`/`EncodedData`; `requiredSpace()`, `appendToBuffer()`, `finalize()`; HTML helper `decoderForHtml()`.
- **Dependencies:** `qstringconverter_base.h`, `qstringbuilder.h` (for `QConcatenable` integration), Qt string core types.
- **Integration role:** Main API developers call for incremental encoding/decoding with stateful chunk processing.
- **Risks:** Invalid converter path marks error via `invalidChars=1`; `requiredSpace()` is upper-bound and misuse can cause buffer assumptions in callers.
- **Study notes:** Pay attention to implicit conversion operators in wrapper structs (can hide work/allocation timing).

### `sources/desktop/qtbase/src/corelib/text/qstringconverter_base.h`
- **Purpose:** Defines shared converter base, enums/flags, state storage, and codec interface function pointers.
- **Important symbols/config:** `Flag` (`Stateless`, `ConvertInvalidToNull`, `WriteBom`, etc.), `State` move-only semantics + `clearFn`, `Interface` function-pointer contract, `Encoding` enum.
- **Dependencies:** Qt core forward declarations, flags, optional compatibility split (`QStringConverterBase` vs `QStringConverter` for pre-Qt7).
- **Integration role:** ABI/API foundation used by `qstringconverter.h/.cpp`.
- **Risks:** Union state (`state_data` vs `d[2]`) and custom clear/reset paths require strict discipline to avoid leaks/stale pointers.
- **Study notes:** Understand `State` lifecycle first; most subtle bugs in converters trace back to state transitions.

### `sources/desktop/qtbase/src/corelib/text/qstringconverter_base_deprecated.h`
- **Purpose:** Compatibility/deprecation shim for including `QStringConverterBase` header path.
- **Important symbols/config:** Compiler warning/pragma messages announcing removal in Qt 7.
- **Dependencies:** Includes `qstringconverter.h`.
- **Integration role:** Transitional include for older codebases.
- **Risks:** Build noise and eventual breakage when deprecated header disappears.
- **Study notes:** Migration target is direct use of `QStringConverter` APIs.

### `sources/desktop/qtbase/src/corelib/text/qstringconverter_p.h`
- **Purpose:** Private internal conversion primitives/traits for UTF/Latin1/local conversions.
- **Important symbols/config:** `QUtf8BaseTraits`, `QUtf8Functions::{toUtf8,fromUtf8,nextUcs4FromUtf8}`, `QUtf8/QUtf16/QUtf32`, `QLocal8Bit`, `DataEndianness`, `qchar8_t` compatibility alias.
- **Dependencies:** `qstring.h`, endian utilities, `qstringconverter.h`, private global headers.
- **Integration role:** Algorithmic core used by `qstringconverter.cpp`; not public API.
- **Risks:** Critical parser logic for malformed sequences, surrogate handling, and trusted/untrusted decoding paths.
- **Study notes:** The trait-based `fromUtf8()`/`toUtf8()` templates are the key entry point for correctness reasoning.

### `sources/desktop/qtbase/src/corelib/text/qstringfwd.h`
- **Purpose:** Forward declarations and namespace layout for Qt string types, including dual `QUtf8StringView` namespaces.
- **Important symbols/config:** `QT_BEGIN_HAS_CHAR8_T_NAMESPACE` / `QT_BEGIN_NO_CHAR8_T_NAMESPACE`; alias behavior changes by Qt version.
- **Dependencies:** Qt config/version macros.
- **Integration role:** Reduces include cost and manages char8_t ABI/source compatibility.
- **Risks:** Namespace/alias expectations differ across Qt 6/7 and bootstrap/doc builds.
- **Study notes:** Useful when debugging template deduction mismatches around `QUtf8StringView`.

### `sources/desktop/qtbase/src/corelib/text/qstringiterator.qdoc`
- **Purpose:** Internal API documentation for `QStringIterator`.
- **Important symbols/config:** Checked vs unchecked iteration APIs; Unicode surrogate handling behavior.
- **Dependencies:** Documentation-only, references iterator implementation and `QString`.
- **Integration role:** Defines intended semantics and UB boundaries for private iterator class.
- **Risks:** Unchecked methods explicitly allow UB on malformed UTF-16 or boundary misuse.
- **Study notes:** Compare claims here with `qstringiterator_p.h` assertions and fallback behavior.

### `sources/desktop/qtbase/src/corelib/text/qstringiterator_p.h`
- **Purpose:** Private Unicode-aware bidirectional iterator over UTF-16 `QString` data.
- **Important symbols/config:** `next/previous`, `peek*`, `advance/recede`, checked and unchecked variants, surrogate pair decoding.
- **Dependencies:** `qstring.h`, private global helpers.
- **Integration role:** Internal utility for code-point iteration without exposing public API surface.
- **Risks:** Boundary correctness and malformed-surrogate behavior differ between checked/unchecked methods; assertions guard debug builds only.
- **Study notes:** `nextOrRawCodeUnit` / `previousOrRawCodeUnit` are useful when partial normalization is desired.

### `sources/desktop/qtbase/src/corelib/text/qstringlist.cpp`
- **Purpose:** Implementation of `QStringList` convenience algorithms (sort/filter/contains/replace/join/index operations).
- **Important symbols/config:** `QtPrivate::QStringList_*` helpers; optional regex paths under `QT_CONFIG(regularexpression)`; duplicate removal via `QDuplicateTracker`.
- **Dependencies:** `QString`, `QStringMatcher`, `QLatin1StringMatcher`, optional `QRegularExpression`.
- **Integration role:** Runtime behavior behind `qstringlist.h` inline API.
- **Risks:** Performance-sensitive loops over potentially large lists; regex operations can be expensive; signed index math (`qsizetype`) requires care.
- **Study notes:** Join/filter paths are allocation hotspots; inspect reserve logic and pre-scan detach avoidance patterns.

### `sources/desktop/qtbase/src/corelib/text/qstringlist.h`
- **Purpose:** `QStringList` API surface (specialized methods layered on `QList<QString>`).
- **Important symbols/config:** Overloads for `QStringView`/`QLatin1StringView`/matchers/regex; case-sensitivity-aware `contains/indexOf/lastIndexOf`; `join/replaceInStrings`.
- **Dependencies:** `qstring.h`, `qstringmatcher.h`, `qlist.h`, optional regex.
- **Integration role:** Primary user-facing container API for string lists.
- **Risks:** Overload resolution surprises across string view types; behavior differences from base `QList` overload set in newer Qt versions.
- **Study notes:** Most methods dispatch to `QtPrivate::QStringList_*` helpers in `.cpp`; read both files together.

### `sources/desktop/qtbase/src/corelib/text/qstringliteral.h`
- **Purpose:** Compatibility header indicating `QStringLiteral` now lives in `QtCore/QString`.
- **Important symbols/config:** Minimal wrapper with include and guard.
- **Dependencies:** `qstring.h`.
- **Integration role:** Include-path stability.
- **Risks:** None significant; compile-time/include indirection only.
- **Study notes:** Treat as migration/compat glue.

### `sources/desktop/qtbase/src/corelib/text/qstringmatcher.cpp`
- **Purpose:** Implements `QStringMatcher` using Boyer-Moore-style skip table for repeated substring search.
- **Important symbols/config:** `bm_init_skiptable`, `bm_find`, fixed 256-byte skip table, `FoldBufferCapacity` (case-insensitive fast path buffer).
- **Dependencies:** `QStringView` operations (`indexOf`, `startsWith`), case-fold helper `foldCase`.
- **Integration role:** Performance-oriented matcher used by `QStringList::filter` and other repeated search use cases.
- **Risks:** Case-insensitive path uses bounded fold buffer then tail-check; correctness depends on fold behavior and surrogate/locale-insensitive assumptions.
- **Study notes:** Compare with plain `QString::indexOf` for one-off searches; this class is optimized for repeated queries.

### `sources/desktop/qtbase/src/corelib/text/qstringmatcher.h`
- **Purpose:** Public class declaration for reusable substring matcher.
- **Important symbols/config:** Constructors from `QString`, `QStringView`, raw `QChar*`; mutable pattern/case-sensitivity; `indexIn`.
- **Dependencies:** `qstring.h`, `qstringview.h`.
- **Integration role:** User-facing API layer over implementation in `.cpp`.
- **Risks:** Holds either owned pattern (`q_pattern`) or view (`q_sv`); callers should understand lifetime when using view constructor.
- **Study notes:** `pattern()` may materialize `q_sv` into `QString` when not owning.

### `sources/desktop/qtbase/src/corelib/text/qstringtokenizer.cpp`
- **Purpose:** Documentation unit for `QStringTokenizer` (lazy tokenization semantics and usage guidance).
- **Important symbols/config:** Emphasizes lazy iteration, sentinel end type, pinning/lifetime rules, `toContainer()` usage.
- **Dependencies:** Docs reference `qstringtokenizer.h` behavior.
- **Integration role:** Clarifies correct usage patterns and pitfalls (especially temporaries).
- **Risks:** Misuse mainly around lifetime/dangling references if users ignore documented pinning constraints.
- **Study notes:** Key conceptual source before reading template-heavy header implementation.

### `sources/desktop/qtbase/src/corelib/text/qstringtokenizer.h`
- **Purpose:** Template implementation of lazy tokenizer over `QStringView`/`QLatin1StringView`-like haystacks and separators.
- **Important symbols/config:** `QStringTokenizerBase`, iterator+sentinel design, `qTokenize` factory, CTAD guides, pinning machinery (`PinFor`, `Pinning`, `HaystackPinning`, `NeedlePinning`), `Qt::SplitBehavior` and `Qt::CaseSensitivity`.
- **Dependencies:** `qstringview.h`, container/type traits, optional C++ deduction guides.
- **Integration role:** Powers `QStringView::tokenize()` patterns with low-allocation streaming token iteration.
- **Risks:** Template/lifetime complexity; empty-needle behavior relies on `extra` state; container conversion constraints can fail with incompatible value types.
- **Study notes:** Read `next(tokenizer_state)` carefully; it encodes all split behavior, including empty-token skipping and zero-length separators.

