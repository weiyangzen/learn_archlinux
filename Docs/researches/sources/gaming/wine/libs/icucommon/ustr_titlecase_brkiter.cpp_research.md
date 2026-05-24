# Research: sources/gaming/wine/libs/icucommon/ustr_titlecase_brkiter.cpp

Source group: `group-020083-84cb2b800d9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icucommon/uresimp.h`
- **Purpose:** Internal resource-bundle API/struct definitions for ICU resource loading, fallback, alias/pool handling, and advanced lookup helpers.
- **Important symbols/config:** `UResourceDataEntry` (locale/path/parent/alias/pool + refcount/error), internal `UResourceBundle` fields (`fData`, `fValidLocaleDataEntry`, `fResPath`, magic markers), constants like `kRootLocaleName`, `kPoolBundleName`, `URES_MAX_ALIAS_LEVEL`, stack-object magics `MAGIC1/2`.
- **Dependencies:** `unicode/ures.h`, `unicode/utypes.h`, internal `uresdata.h`; C++ hooks into `icu::ResourceDataValue`/`ResourceSink`.
- **Integration role:** Central header used by resource APIs (`ures_openNoDefault`, `ures_findResource`, fallback getters, version/locale internals). `StackUResourceBundle` provides RAII safety around `ures_close()`.
- **Risks:** Alias/fallback depth and parent-chain logic are complex; incorrect fill-in ownership or stack/heap confusion can leak or double-close; many APIs return warnings as non-fatal status.
- **Study notes:** Trace call paths around `ures_getByKeyWithFallback` and `/LOCALE/...` alias behavior; map when APIs allocate vs fill caller-provided bundles.

## FILE: `sources/gaming/wine/libs/icucommon/ureslocs.h`
- **Purpose:** Defines ICU data-tree names for locale resource subpackages.
- **Important symbols/config:** `U_ICUDATA_LANG`, `U_ICUDATA_REGION`, `U_ICUDATA_CURR`, `U_ICUDATA_ZONE`, `U_ICUDATA_UNIT`.
- **Dependencies:** `unicode/utypes.h`, `unicode/udata.h`, macros like `U_ICUDATA_NAME` and `U_TREE_SEPARATOR_STRING`.
- **Integration role:** Used as canonical package keys when opening resource data by category.
- **Risks:** Pure macro layer; breakage mainly from upstream macro changes or mismatch with packaged data layout.
- **Study notes:** Verify callsites in data loading to confirm expected package path composition.

## FILE: `sources/gaming/wine/libs/icucommon/usc_impl.cpp`
- **Purpose:** Implements script-run iterator (`UScriptRun`) that segments UTF-16 text into contiguous script runs.
- **Important symbols/config:** `PAREN_STACK_DEPTH=32`; paired punctuation table; stack ops `push/pop/fixup`; `uscript_nextRun()` core loop with surrogate handling and script-neutral resolution via `sameScript()`.
- **Dependencies:** `unicode/uscript.h` for `uscript_getScript()`, `cmemory.h` for alloc/free.
- **Integration role:** Low-level segmentation used by layout/text processing needing per-script runs and paired punctuation script inheritance.
- **Risks:** Fixed-depth paren stack can drop older context under heavy nesting; uses local `UErrorCode error` in `uscript_nextRun()` but does not surface it; surrogate boundary rollback logic is subtle.
- **Study notes:** Validate behavior on deep nesting, mixed inherited/common scripts, and malformed surrogate sequences.

## FILE: `sources/gaming/wine/libs/icucommon/usc_impl.h`
- **Purpose:** Public/internal C API declaration for the `UScriptRun` iterator abstraction.
- **Important symbols/config:** Opaque `UScriptRun`; lifecycle APIs `uscript_openRun/closeRun/resetRun/setRunText`; iteration API `uscript_nextRun`.
- **Dependencies:** `unicode/utypes.h`, `unicode/uscript.h`.
- **Integration role:** Contract surface for script-run clients; `.cpp` contains algorithm.
- **Risks:** Caller must keep source buffer alive (explicitly documented); easy misuse if lifecycle/order is wrong.
- **Study notes:** Example in comments has minor typo (`testLength`), but semantic usage pattern is clear.

## FILE: `sources/gaming/wine/libs/icucommon/uscript.cpp`
- **Purpose:** Implements `uscript_getCode()` and locale-to-script resolution helpers.
- **Important symbols/config:** Static multi-script mappings (`JAPANESE`, `KOREAN`, `HAN_BOPO`); `getCodesFromLocale()`; likely-subtags fallback via `ulocimp_addLikelySubtags`; TODO marks API as “bad”.
- **Dependencies:** Unicode property APIs (`u_getPropertyValueEnum`), locale APIs (`uloc_*`), internal likely-subtag utility (`ulocimp.h`).
- **Integration role:** Bridges script names/abbreviations/locales to one or more `UScriptCode` values.
- **Risks:** Legacy API semantics (mixed “name or locale”) are ambiguous; fixed-size lang/script buffers rely on locale APIs handling truncation/warnings correctly.
- **Study notes:** Prefer newer APIs when available; confirm behavior for locales with explicit script tags vs inferred likely subtags.

## FILE: `sources/gaming/wine/libs/icucommon/uscript_props.cpp`
- **Purpose:** Provides script metadata queries (sample character, usage, RTL, line-break-between-letters, casedness).
- **Important symbols/config:** Large `SCRIPT_PROPS[]` bit-packed table; flags `RTL`, `LB_LETTERS`, `CASED`; usage bits (`UNKNOWN/EXCLUSION/LIMITED_USE/RECOMMENDED`).
- **Dependencies:** `unicode/uscript.h`, UTF-16 macros, `u_terminateUChars`.
- **Integration role:** Fast property lookup for script-level UI/processing decisions.
- **Risks:** Table must stay synchronized with `UScriptCode` enum ordering; out-of-sync updates can silently misreport properties.
- **Study notes:** Generated-data comment references parser script; verify update pipeline rather than hand-editing table.

## FILE: `sources/gaming/wine/libs/icucommon/uset.cpp`
- **Purpose:** C API wrappers over C++ `UnicodeSet`, plus serialized-set utilities.
- **Important symbols/config:** CRUD wrappers (`uset_add/remove/...`), query APIs (`contains/span/...`), item iteration helpers, serialization format handling via `USerializedSet`.
- **Dependencies:** `unicode/uniset.h`, `unicode/uset.h`, `UnicodeString`, parse/string helpers.
- **Integration role:** Exposes `UnicodeSet` functionality to C callers and performance-sensitive serialized membership checks.
- **Risks:** Many unchecked casts from `USet*` to `UnicodeSet*`; caller ownership/lifetime mistakes are possible; serialized format parsing assumes valid boundary conditions and can be error-prone.
- **Study notes:** Pay attention to APIs returning lengths with overflow/status behavior and to mixed code-point/string item semantics.

## FILE: `sources/gaming/wine/libs/icucommon/uset_imp.h`
- **Purpose:** Internal callback interface (`USetAdder`) decoupling low-level code from concrete `USet` implementation.
- **Important symbols/config:** Function pointer typedefs (`USetAdd`, `USetAddRange`, etc.) and struct `USetAdder`.
- **Dependencies:** `unicode/uset.h`.
- **Integration role:** Allows parser/transform code to mutate sets through an abstract adapter.
- **Risks:** ABI-style interface: null callback pointers or mismatched function signatures can fail at runtime.
- **Study notes:** Find producers/consumers of `USetAdder` to understand dynamic binding points.

## FILE: `sources/gaming/wine/libs/icucommon/uset_props.cpp`
- **Purpose:** C wrappers for `UnicodeSet` pattern/property operations implemented in C++ core.
- **Important symbols/config:** `uset_openPattern`, `uset_openPatternOptions`, `uset_applyPattern`, `uset_applyIntPropertyValue`, `uset_applyPropertyAlias`, `uset_toPattern`, `uset_closeOver`.
- **Dependencies:** `unicode/uniset.h`, `UnicodeString`, `ParsePosition`.
- **Integration role:** Entry point for pattern syntax/property-driven set construction from C APIs.
- **Risks:** Pattern parsing is option-sensitive and error-status-driven; invalid input can partially consume text (`uset_applyPattern` returns parse index).
- **Study notes:** `uset_resemblesPattern()` has custom fast check for `[` before deferring to `UnicodeSet::resemblesPattern`.

## FILE: `sources/gaming/wine/libs/icucommon/usetiter.cpp`
- **Purpose:** Implements `UnicodeSetIterator` for per-codepoint/per-range iteration plus string members.
- **Important symbols/config:** `next()` vs `nextRange()` behavior; `IS_STRING` sentinel in `codepoint`; lazy `cpString` allocation in `getString()`.
- **Dependencies:** `unicode/uniset.h`, `unicode/unistr.h`, internal `UVECTOR`-backed string storage.
- **Integration role:** Iterator utility used by clients needing ordered traversal over mixed ranges and strings.
- **Risks:** Iterator assumes stable underlying `UnicodeSet`; mutation during iteration is likely unsafe.
- **Study notes:** Ordering guarantees: all code points/ranges first, then strings, each sorted.

## FILE: `sources/gaming/wine/libs/icucommon/ushape.cpp`
- **Purpose:** Full Arabic shaping/deshaping engine (`u_shapeArabic`) with letter-form shaping, lam-alef composition/expansion, tashkeel handling, and digit shaping.
- **Important symbols/config:** Extensive tables (`araLink`, `presALink`, `presBLink`, conversion maps), shaping option masks (`U_SHAPE_*`), helper pipeline (`shapeUnicode`, `deShapeUnicode`, `expandCompositChar*`, `_shapeToArabicDigitsWithContext`).
- **Dependencies:** bidi classes (`ubidi_props.h`), string utils, ICU error/status conventions, shaping option constants from `unicode/ushape.h`.
- **Integration role:** Core implementation for Arabic presentation transformation in legacy/rendering workflows.
- **Risks:** High complexity and many option combinations; file itself notes UTF-16-awareness limitations; heavy manual buffer/index logic increases risk of edge-case bugs and `U_NO_SPACE_AVAILABLE` paths.
- **Study notes:** Start from `u_shapeArabic()` option validation and flow switches; test logical vs visual modes separately; verify overlap restrictions and preflight behaviors.

## FILE: `sources/gaming/wine/libs/icucommon/usprep.cpp`
- **Purpose:** StringPrep profile loading/caching and processing (`usprep_prepare`) including map, normalize, prohibit, and bidi checks.
- **Important symbols/config:** Global profile cache (`SHARED_DATA_HASHTABLE` + mutex/initOnce), profile-name table by `UStringPrepProfileType`, data-format validator (`SPRP`), trie-based mapping (`getValues`, `usprep_map`), `usprep_swap` for data endian swap.
- **Dependencies:** Enabled only when `!UCONFIG_NO_IDNA`; uses `Normalizer2`, `UTrie`, `udata`, `uhash`, bidi props, cleanup framework.
- **Integration role:** Supplies RFC profile-based preparation for IDNA/SASL/etc. by loading `.spp` data and applying profile flags (`doNFKC`, `checkBiDi`).
- **Risks:** Shared mutable cache with refcounting and lock choreography; misuse of open/close can pin cache entries; strict data-version checks can reject incompatible data at runtime.
- **Study notes:** Trace `usprep_getProfile()` double-checked insert path; verify bidi rule enforcement against profile expectations.

## FILE: `sources/gaming/wine/libs/icucommon/ustack.cpp`
- **Purpose:** Simple stack abstraction (`UStack`) layered on `UVector`.
- **Important symbols/config:** `pop()` (object pointer via orphan), `popi()` (int), `search()` returning stack-style distance.
- **Dependencies:** `uvector.h`.
- **Integration role:** Utility container used where LIFO operations are needed with existing `UVector` infrastructure.
- **Risks:** `popi()` returns `0` for empty stack, which can be ambiguous; ownership semantics depend on `UVector` deleter/orphan behavior.
- **Study notes:** Confirm callers distinguish empty result from valid zero values for integer stacks.

## FILE: `sources/gaming/wine/libs/icucommon/ustr_cnv.cpp`
- **Purpose:** String conversion helpers between `char*` and `UChar*` using a cached default `UConverter`.
- **Important symbols/config:** Global `gDefaultConverter`; cache APIs `u_getDefaultConverter/u_releaseDefaultConverter/u_flushDefaultConverter`; copy functions `u_uastrcpy`, `u_uastrncpy`, `u_austrcpy`, `u_austrncpy`.
- **Dependencies:** Built when `!UCONFIG_NO_CONVERSION`; `ucnv`, mutex (`umtx_lock`), termination/error helpers.
- **Integration role:** Shared low-level conversion path for C and C++ string utilities needing default-codepage conversion.
- **Risks:** Uses process-global converter cache (thread-safe via lock but single-slot contention); conversions depend on default converter charset and can be locale/environment-sensitive.
- **Study notes:** Pay attention to `U_BUFFER_OVERFLOW_ERROR` treated as partial success in `*_ncpy` routines.

## FILE: `sources/gaming/wine/libs/icucommon/ustr_cnv.h`
- **Purpose:** Internal declarations for default-converter cache APIs.
- **Important symbols/config:** `u_getDefaultConverter`, `u_releaseDefaultConverter`, `u_flushDefaultConverter`.
- **Dependencies:** `unicode/ucnv.h`; gated by `!UCONFIG_NO_CONVERSION`.
- **Integration role:** Shared header for modules that need converter cache access.
- **Risks:** Internal API misuse can leak converter handles or bypass reset/cleanup expectations.
- **Study notes:** Validate all callsites pair get/release on all error paths.

## FILE: `sources/gaming/wine/libs/icucommon/ustr_imp.h`
- **Purpose:** Internal string utility declarations/macros (comparison, hashing, termination, UTF-8 helpers).
- **Important symbols/config:** `uprv_strCompare`, hash funcs (`ustr_hash*`), `u_asciiToUpper`, `u_terminate*` family, UTF-8 byte-count macros `U8_COUNT_BYTES*`, C++ `UTF8::isValidTrail`.
- **Dependencies:** `unicode/utf8.h`, ICU core types/macros.
- **Integration role:** Shared internal primitives used across common library text code.
- **Risks:** Macro-based UTF-8 helpers can be misused if caller passes invalid lead-byte types repeatedly; termination helpers rely on strict capacity/length discipline.
- **Study notes:** Central place for “preflight + terminate” contract semantics used throughout ICU C APIs.

## FILE: `sources/gaming/wine/libs/icucommon/ustr_titlecase_brkiter.cpp`
- **Purpose:** BreakIterator-based titlecasing glue moved to break dependency cycles, including whole-string iterator option.
- **Important symbols/config:** `WholeStringBreakIterator` minimal implementation; factory `ustrcase_getTitleBreakIterator`; API entries `CaseMap::toTitle`, `u_strToTitle`, `ucasemap_toTitle`.
- **Dependencies:** Built when `!UCONFIG_NO_BREAK_ITERATION`; `BreakIterator`, `CaseMap`, `ucasemap`, `utext`, internal `ucasemap_imp.h`.
- **Integration role:** Selects/defaults title boundary strategy (word/sentence/whole string) and routes to shared case-mapping engine.
- **Risks:** `WholeStringBreakIterator` intentionally leaves many methods unsupported; misuse outside expected setText/first/next flow can hit unsupported/unreachable paths.
- **Study notes:** Check option mask interactions (`U_TITLECASE_ITERATOR_MASK`) and illegal combination (`options` + explicit `iter`).

## FILE: `sources/gaming/wine/libs/icucommon/ustr_wcs.cpp`
- **Purpose:** Implements `u_strToWCS()` and `u_strFromWCS()` across platform wchar representations.
- **Important symbols/config:** Compile-time paths for `U_WCHAR_IS_UTF16`, `U_WCHAR_IS_UTF32`, or generic conversion fallback; stack-buffer growth helpers for generic path.
- **Dependencies:** `unicode/ustring.h`, conversion helpers (`ustr_cnv.h`), C wide-char conversion (`uprv_mbstowcs` / `uprv_wcstombs` wrappers).
- **Integration role:** Interop boundary between ICU UTF-16 strings and platform `wchar_t` APIs.
- **Risks:** Generic non-UTF16/32 path is complex and allocation-heavy; behavior depends on C runtime multibyte/wide-char conversion and locale state; embedded NUL handling is delicate.
- **Study notes:** On modern platforms, UTF-16/UTF-32 fast paths are simpler and safer; test generic path only where `wchar_t` encoding is neither UTF-16 nor UTF-32.

