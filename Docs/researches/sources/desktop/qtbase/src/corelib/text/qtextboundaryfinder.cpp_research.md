# Research: sources/desktop/qtbase/src/corelib/text/qtextboundaryfinder.cpp

Source group: `group-014247-011deb55d8c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/text/qstringview.cpp`
- **Purpose:** QDoc-only documentation unit for `QStringView`; describes semantics, overload set, and API contracts rather than implementing logic.
- **Important symbols/config:** Documents constructors, slicing APIs, compare/search/count, regex overloads (`QT_CONFIG(regularexpression)`), numeric conversions, `tokenize()`, `_sv` literal behavior, and null vs empty semantics.
- **Dependencies:** Tied to declarations/inline behavior in `qstringview.h` and related docs snippets (`qstring.qdocinc`).
- **Integration role:** Canonical user/developer guidance for the UTF-16 non-owning view API used across Qt Core.
- **Risks:** Many operations are explicitly UB on invalid indices/empty access; lifetime of referenced storage is the main correctness hazard.
- **Study notes:** Treat this as contract documentation; verify implementation details in `qstringview.h`/`qstring.h` when behavior details matter.

## `sources/desktop/qtbase/src/corelib/text/qstringview.h`
- **Purpose:** Core implementation of `QStringView` (non-owning UTF-16 view) with STL/Qt-compatible API and fast string operations.
- **Important symbols/config:** `QtPrivate::IsCompatible*` traits; constructors from pointers/arrays/containers/`QString`; `verify()` preconditions (`Q_PRE`); `compare/startsWith/indexOf/count/lastIndexOf`; `qToStringViewIgnoringNull`; literal `operator""_sv`; Qt 6/7 member layout guards.
- **Dependencies:** `qchar`, `qstringalgorithms`, `qcompare`, container traits/utilities, optional `QRegularExpression`.
- **Integration role:** Foundational interface type across Qt text APIs; avoids `QString` allocation while preserving broad interoperability.
- **Risks:** Dangling views, null/empty distinction pitfalls, UB when preconditions fail, and conditional ASCII-comparison paths controlled by cast macros.
- **Study notes:** Check out-of-line/inlined definitions in `qstring.h` and algorithms in `qstringalgorithms` for full behavior/perf characteristics.

## `sources/desktop/qtbase/src/corelib/text/qt_attribution.json`
- **Purpose:** Third-party attribution metadata for Unicode data sources used by Qt Core.
- **Important symbols/config:** Entries for `unicode-character-database` and `unicode-cldr`, including usage, files, versions, license IDs, and update hints.
- **Dependencies:** Compliance/release tooling and documentation pipelines.
- **Integration role:** Legal/compliance traceability for Unicode-derived generated/runtime tables.
- **Risks:** Metadata drift vs generated data/version updates can create compliance or audit gaps.
- **Study notes:** Update flow is explicitly referenced in `qtbase/util/unicode/README` and locale DB scripts.

## `sources/desktop/qtbase/src/corelib/text/qtextboundaryfinder.cpp`
- **Purpose:** Runtime implementation of `QTextBoundaryFinder` for grapheme/word/sentence/line boundary traversal.
- **Important symbols/config:** `init()` maps `BoundaryType` to `QUnicodeTools::CharAttributeOptions`; constructors support owned `QString` or external `QStringView` + optional caller buffer; navigation via `toNextBoundary()/toPreviousBoundary()`, classification via `isAtBoundary()/boundaryReasons()`.
- **Dependencies:** `QUnicodeTools` (`initScripts/initCharAttributes`), `QCharAttributes`, manual memory (`malloc/realloc/free`).
- **Integration role:** User-facing boundary iterator built on lower-level Unicode break computation.
- **Risks:** External buffer/string lifetime requirements, manual allocation paths, sentinel `pos = -1` behavior, and edge-case correctness at boundaries.
- **Study notes:** Good entry point for understanding how Unicode break attributes are consumed by higher-level APIs.

## `sources/desktop/qtbase/src/corelib/text/qtextboundaryfinder.h`
- **Purpose:** Public class declaration for boundary finding with copy/move/swap and boundary reason flags.
- **Important symbols/config:** `BoundaryType`, `BoundaryReason` bitflags, overloads for `QString`/raw chars/`QStringView`, `isValid()`, and Qt 7 ABI-oriented member layout (`reserved`, relocated `freeBuffer/t`).
- **Dependencies:** `qchar`, `qstring`, internal `QCharAttributes`.
- **Integration role:** Stable QtCore API surface wrapping internal Unicode boundary machinery.
- **Risks:** Object validity depends on initialized attribute buffer; ABI-sensitive private layout differs across Qt major versions.
- **Study notes:** Pair with `.cpp` to understand ownership and moved-from-state guarantees.

## `sources/desktop/qtbase/src/corelib/text/qtformat_impl.h`
- **Purpose:** Compile-time feature gate for optional `std::format` integration.
- **Important symbols/config:** Defines `QT_SUPPORTS_STD_FORMAT` only when not disabled and when `__cpp_lib_format >= 202106L`.
- **Dependencies:** `qsystemdetection.h`, `qtconfigmacros.h`, `<format>` when available.
- **Integration role:** Central switch for enabling format-backed implementations while preserving compatibility on older toolchains/standards.
- **Risks:** Build-configuration divergence; comment warns against making ABI-relevant out-of-line helpers depend on this macro.
- **Study notes:** Inspect call sites guarded by `QT_SUPPORTS_STD_FORMAT` to track fallback behavior.

## `sources/desktop/qtbase/src/corelib/text/qtliterals.qdoc`
- **Purpose:** Documentation for Qt literal-operator namespaces (`QtLiterals`, `Qt::Literals`, `Qt::Literals::StringLiterals`).
- **Important symbols/config:** Guidance on `using namespace` choices and visibility scope for literal operators.
- **Dependencies:** QDoc documentation system.
- **Integration role:** Explains how string literal operators (e.g., `_sv`) are intentionally surfaced.
- **Risks:** Namespace-wide imports can create symbol conflicts; docs explicitly discourage broad `using namespace Qt`.
- **Study notes:** Useful context when reviewing API ergonomics for string literal use in client code.

## `sources/desktop/qtbase/src/corelib/text/qunicodetables_p.h`
- **Purpose:** Autogenerated internal Unicode table interface (declares property lookups and break-class helpers).
- **Important symbols/config:** `UNICODE_DATA_VERSION`, packed `Properties` (16-byte static_assert), break-class enums (grapheme/word/sentence/line), IDNA and East Asian width APIs.
- **Dependencies:** Generated data implementation (`qunicodetables.cpp`), `qchar`, `qspan`, internal globals.
- **Integration role:** Data backbone for Unicode parsing/segmentation/conversion across QtCore text code.
- **Risks:** Generated/internal header may change without API guarantees; bitfield layout assumptions and version synchronization are critical.
- **Study notes:** Track generator inputs when Unicode version updates occur; this file defines the classification vocabulary used by `qunicodetools.cpp`.

## `sources/desktop/qtbase/src/corelib/text/qunicodetools.cpp`
- **Purpose:** Main Unicode text analysis engine for character attributes and script runs.
- **Important symbols/config:** Implements GR/WB/SB/LB algorithms with large transition tables/state machines; `initCharAttributes()` option flags (`GraphemeBreaks`, `LineBreaks`, `HangulLineBreakTailoring`, `DontClearAttributes`); script tailoring handlers (Indic/Thai/Tibetan/Myanmar/Khmer); `initScripts()` segmentation; global test hook `qt_initcharattributes_default_algorithm_only`.
- **Dependencies:** `qunicodetables_p.h`, `qstringiterator_p.h`, `qvarlengtharray`, optional `QLibrary` for runtime `libthai`.
- **Integration role:** Core parser/segmenter consumed by `QTextBoundaryFinder` and likely other text layout/search components.
- **Risks:** High-complexity parser logic (critical security surface), many edge-rule branches/surrogate cases, correctness sensitivity to Unicode spec revisions, dynamic library behavior for Thai tailoring.
- **Study notes:** Focus regression testing around Unicode rule updates (TR14/TR29), surrogate handling, and script-specific tailoring paths; attribute buffer must be `len + 1`.

## `sources/desktop/qtbase/src/corelib/text/qunicodetools_p.h`
- **Purpose:** Internal declarations for Unicode attribute computation interfaces.
- **Important symbols/config:** `QCharAttributes` bitfield layout; `ScriptItem`/`ScriptItemArray`; `CharAttributeOption` flags and exported `initCharAttributes/initScripts`.
- **Dependencies:** `qglobal_p.h`, `qchar`, `qvarlengtharray`.
- **Integration role:** Contract between high-level consumers (`QTextBoundaryFinder`) and low-level algorithm implementation (`qunicodetools.cpp`).
- **Risks:** Internal API (no stability guarantees); caller must provide correctly-sized attribute storage (`string length + 1`).
- **Study notes:** Minimal but central; read with `.cpp` to understand option interactions.

## `sources/desktop/qtbase/src/corelib/text/qutf8stringview.h`
- **Purpose:** Defines `QBasicUtf8StringView`/`QUtf8StringView` as non-owning UTF-8 byte views with Qt/STL interop.
- **Important symbols/config:** Compatibility traits for `char`/`uchar`/`signed char`/`char8_t`; constructors from pointers/arrays/containers/`QByteArray`; slicing/chopping API; `isValidUtf8()`; strong ordering overloads with UTF-8/Latin-1/UTF-16/ASCII views; conversions to `std::string_view` and `std::u8string_view` when available.
- **Dependencies:** `qstringalgorithms`, `qbytearrayview`, comparison/container utilities, C++ feature macros.
- **Integration role:** UTF-8 counterpart to `QStringView`, enabling allocation-free API surfaces and cross-encoding comparisons.
- **Risks:** Non-owning lifetime hazards, byte-indexed operations (not code-point indexed), many bounds checks are `Q_ASSERT` (debug-time), and encoding validity is opt-in (`isValidUtf8()`).
- **Study notes:** Compare with `QStringView` semantics to avoid mixing UTF-16 code-unit and UTF-8 byte assumptions.

