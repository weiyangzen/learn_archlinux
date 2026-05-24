# Research: sources/gaming/wine/libs/icucommon/ucasemap_titlecase_brkiter.cpp

Source group: `group-020069-d15b8f27900d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icucommon/ubiditransform.cpp`
- **Purpose:** High-level BiDi transformation pipeline (`ubiditransform_transform`) that converts between logical/visual order and LTR/RTL base directions, optionally applying mirroring and Arabic shaping.
- **Important symbols/config:** `UBiDiTransform` state object; `ReorderingScheme` table (`Schemes[16]`) encodes all in/out combinations; action functions (`action_resolve`, `action_reorder`, `action_reverse`, `action_mirror`, `action_shapeArabic`, etc.); `CHECK_LEN` macro and `resolveBaseDirection()`.
- **Dependencies:** ICU BiDi (`ubidi_*`), Arabic shaping (`u_shapeArabic`), UTF-16 helpers (`U16_NEXT/APPEND`), core string memory/util APIs.
- **Integration role:** Orchestrator layer above `ubidi_writeReordered`/`ubidi_writeReverse`; central entry point for callers needing one-shot layout conversion without manually sequencing ICU BiDi/shaping APIs.
- **Risks:** Multi-paragraph limitation explicitly noted (resolved from first paragraph); buffer sizing can be tricky across intermediate steps; `if (action + 1)` condition is always true (likely intended to check for next action pointer), causing unconditional `updateSrc` after any mutating step.
- **Study notes:** Understand this file by tracing one scheme end-to-end (e.g., Logical RTL -> Visual LTR) and then compare with logical-to-logical schemes that use `UBIDI_REORDER_RUNS_ONLY`.

### `sources/gaming/wine/libs/icucommon/ubidiwrt.cpp`
- **Purpose:** Core text emission for BiDi results: reverse-writing runs, mirroring, control removal, numeric mark insertion, and final reordered output (`ubidi_writeReordered`, `ubidi_writeReverse`).
- **Important symbols/config:** `doWriteForward()` and `doWriteReverse()` are the fundamental run writers; option interactions (`UBIDI_DO_MIRRORING`, `UBIDI_REMOVE_BIDI_CONTROLS`, `UBIDI_KEEP_BASE_COMBINING`, `UBIDI_INSERT_LRM_FOR_NUMERIC`, `UBIDI_OUTPUT_REVERSE`).
- **Dependencies:** `UBiDi` internal fields (`text`, `runs`, `dirProps`, reordering mode/options), Unicode char category/mirroring APIs, UTF-16 macros.
- **Integration role:** Low-level engine used by higher APIs (`ubiditransform` and direct BiDi callers) to materialize visual/logical strings from resolved runs.
- **Risks:** Complex option combinatorics and preflight behavior are easy to regress; overlap checks are strict; direct access to `UBiDi` internals tightly couples to implementation layout.
- **Study notes:** Start with no-options path, then inspect the “insert LRM/RLM for inverse BiDi” branches where most subtle behavior lives.

### `sources/gaming/wine/libs/icucommon/ubrk.cpp`
- **Purpose:** C API wrappers around C++ `BreakIterator` implementations (open/close, set text, iterate, clone, locale/query helpers, rule-based constructors).
- **Important symbols/config:** `ubrk_open`, `ubrk_openRules`, `ubrk_openBinaryRules`, `ubrk_safeClone`, `ubrk_setText`/`ubrk_setUText`, `ubrk_getBinaryRules`; guarded by `#if !UCONFIG_NO_BREAK_ITERATION`.
- **Dependencies:** ICU C++ break iterator classes (`BreakIterator`, `RuleBasedBreakIterator`, `RBBIRuleBuilder`), `UText`, locale APIs.
- **Integration role:** Stable C-facing bridge used broadly by components needing word/line/sentence/title segmentation without exposing C++ ABI directly.
- **Risks:** Type assumptions (`reinterpret_cast`/`dynamic_cast`) rely on expected object types; binary-rule APIs need careful preflight and capacity handling; disabled entirely when break iteration is compiled out.
- **Study notes:** Compare behavior differences between `ubrk_setText` (wraps UChar*) and `ubrk_setUText` (caller-managed text abstraction).

### `sources/gaming/wine/libs/icucommon/ubrkimpl.h`
- **Purpose:** Minimal internal break-iterator data-path constant definition.
- **Important symbols/config:** `U_ICUDATA_BRKITR` combines ICU data package name with `"brkitr"` tree separator.
- **Dependencies:** Build-time ICU data naming macros.
- **Integration role:** Centralized macro for locating break-iterator data resources.
- **Risks:** Mostly configuration-level; wrong data naming/packaging breaks runtime resource lookup.
- **Study notes:** Small but important for diagnosing “missing break rules data” deployment issues.

### `sources/gaming/wine/libs/icucommon/ucase.cpp`
- **Purpose:** Core Unicode casing logic: simple/full lower/upper/title/fold mappings, locale/context-sensitive rules, case closure, and property predicates.
- **Important symbols/config:** Trie-driven property lookup (`ucase_props_singleton.trie`), exception-slot decoding macros (`GET_SLOT_VALUE`, `HAS_SLOT`), locale resolver (`ucase_getCaseLocale`), context-condition helpers (Final Sigma, Turkic/Lithuanian dot rules), full-mapping APIs (`ucase_toFullLower/Upper/Title/Folding`), Latin fast tables namespace.
- **Dependencies:** Generated data (`ucase_props_data.h`), `UTrie2`, Unicode type/mirroring/category APIs, set-adder interfaces.
- **Integration role:** Foundational casing backend used by both code point APIs (`u_tolower`, etc.) and string-level mappers (`ustrcase`/`ucasemap`).
- **Risks:** Dense special-casing logic is correctness-critical and locale-sensitive; return-value encoding (`~c` for unchanged, length for string) is subtle and easy to misuse.
- **Study notes:** Learn the result contract (`negative=unchanged`, `>UCASE_MAX_STRING_LENGTH=single cp`, `<=max=string length`) before touching callers.

### `sources/gaming/wine/libs/icucommon/ucase.h`
- **Purpose:** Internal/public-facing declarations and constants for low-level case properties and mapping services.
- **Important symbols/config:** Locale enums (`UCASE_LOC_*`), option masks (`_FOLD_CASE_OPTIONS_MASK`, `_STRCASECMP_OPTIONS_MASK`), `UCaseContextIterator` protocol, `UCaseProps` data layout, property-word bit definitions (`UCASE_*`), Latin fast-path table declarations.
- **Dependencies:** ICU core types, trie/data-swap headers, set internals.
- **Integration role:** Contract layer that multiple ICU subsystems consume (character properties, string compare/fold, case mapping services).
- **Risks:** Macro/bitfield semantics are part of ABI-like internal contracts; mismatches with generated data format can corrupt mappings.
- **Study notes:** Treat this as the schema for `ucase_props_data.h` and for interpreting `ucase.cpp` logic.

### `sources/gaming/wine/libs/icucommon/ucase_props_data.h`
- **Purpose:** Machine-generated, versioned casing data blob embedded in C++ source form.
- **Important symbols/config:** `ucase_props_indexes`, giant trie arrays, exceptions/unfold tables, `ucase_props_singleton` initializer, data version (`0xf.0.0.0`) and format version `{4,0,0,0}`.
- **Dependencies:** Included only from `ucase.cpp` (`INCLUDED_FROM_UCASE_CPP` guard); interpreted via `ucase.h` bitfield/index constants.
- **Integration role:** Runtime data source for all low-level case property and mapping decisions.
- **Risks:** Regeneration/version skew against code constants is high-impact; manual edits are unsafe.
- **Study notes:** Do not reason character behavior from raw table values first; start in `ucase.cpp` and only inspect data rows when validating specific code points.

### `sources/gaming/wine/libs/icucommon/ucasemap.cpp`
- **Purpose:** UTF-8 case-mapping service implementation (`UCaseMap` object + C/C++ APIs), including lower/upper/fold/title flows and optional edit tracking.
- **Important symbols/config:** `UCaseMap` ctor/dtor and locale/options setters; `ucasemap_mapUTF8` overloads (ByteSink and buffer); fast/slow UTF-8 mapping loops (`toLower`, `toUpper`), context iterator for conditional mapping, Greek-special uppercase path, Dutch IJ titlecase handling.
- **Dependencies:** `ucase` core APIs/data, `ByteSink`/`CheckedArrayByteSink`, `Edits`, UTF-8/UTF-16 macros, optional BreakIterator path (`!UCONFIG_NO_BREAK_ITERATION`).
- **Integration role:** Main UTF-8 casing frontend for C API (`ucasemap_utf8To*`) and C++ `CaseMap`.
- **Risks:** Complex fast-path heuristics (ASCII/Latin/CJK skips) must stay behavior-equivalent to slow path; malformed UTF-8 handling and overlap/preflight semantics can cause subtle API regressions.
- **Study notes:** Verify transformations with `Edits` enabled and disabled; code has branches gated by `U_OMIT_UNCHANGED_TEXT` and titlecase options.

### `sources/gaming/wine/libs/icucommon/ucasemap_imp.h`
- **Purpose:** Internal glue declarations/macros for UTF-16/UTF-8 case mapping implementations and titlecase break-iterator integration.
- **Important symbols/config:** `UCaseMap` struct layout, break-iterator conditional macros (`UCASEMAP_BREAK_ITERATOR_*`), mapper function typedefs (`UStringCaseMapper`, `UTF8CaseMapper`), helper option validators (`ustrcase_checkTitleAdjustmentOptions`), GreekUpper data/state constants.
- **Dependencies:** `ucase.h`, `ucasemap.h`, `uchar.h`, C++ ICU classes forward declarations.
- **Integration role:** Shared internal contract between `ucasemap.cpp`, titlecase-specific file, and UTF-16 casing implementation files.
- **Risks:** Macro indirection around `UCONFIG_NO_BREAK_ITERATION` can hide compile-time behavior differences; internal API drift can break multiple translation units.
- **Study notes:** This header is the best map of function boundaries before diving into implementation files.

### `sources/gaming/wine/libs/icucommon/ucasemap_titlecase_brkiter.cpp`
- **Purpose:** Titlecase APIs that require `BreakIterator`, split out to avoid dependency cycles.
- **Important symbols/config:** `CaseMap::utf8ToTitle` overloads; C APIs `ucasemap_getBreakIterator`, `ucasemap_setBreakIterator`, `ucasemap_utf8ToTitle`; creates/adopts iterator via `ustrcase_getTitleBreakIterator`.
- **Dependencies:** `BreakIterator`, `UText` UTF-8 wrappers, `ucasemap_mapUTF8`, `ucasemap_internalUTF8ToTitle`; compiled only when break iteration enabled.
- **Integration role:** Completes UTF-8 titlecasing path; bridges object-owned or caller-supplied iterators.
- **Risks:** Iterator ownership/adoption semantics must be respected to avoid leaks/double-delete; failure paths must always close `UText`.
- **Study notes:** Compare this with non-title UTF-8 mapping in `ucasemap.cpp` to isolate what requires segmentation context.

### `sources/gaming/wine/libs/icucommon/ucat.cpp`
- **Purpose:** ICU implementation of message catalog-style APIs (`u_catopen`, `u_catgets`, `u_catclose`) backed by resource bundles.
- **Important symbols/config:** Key format uses `set_num%msg_num` via `_catkey`; fallback-on-error behavior in `u_catgets` returns caller default string `s`.
- **Dependencies:** `ures_open/getStringByKey/close`, `T_CString_integerToString`, `u_strlen`.
- **Integration role:** Compatibility layer for catalog lookup semantics, likely used by legacy code expecting nl_catd-like behavior.
- **Risks:** API comment says numeric values should be `>=0`, but function does not enforce it; key collisions/format assumptions depend on shared producer conventions.
- **Study notes:** Error handling is intentionally fail-soft; test coverage should include missing key/resource and invalid `UErrorCode` input paths.

