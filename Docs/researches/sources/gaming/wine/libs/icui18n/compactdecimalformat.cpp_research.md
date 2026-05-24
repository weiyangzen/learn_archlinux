# Research: sources/gaming/wine/libs/icui18n/compactdecimalformat.cpp

Source group: `group-020102-f279c55e3f63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icui18n/collationrootelements.h`
- **Purpose:** Defines `CollationRootElements`, a read-only view over compact root-collation CE/weight data used to derive boundaries and neighboring primary/secondary/tertiary weights during tailoring.
- **Important symbols/config:** `PRIMARY_SENTINEL`, `SEC_TER_DELTA_FLAG`, `PRIMARY_STEP_MASK`, index enum (`IX_FIRST_*`, `IX_SEC_TER_BOUNDARIES`), and APIs like `getPrimaryBefore/After`, `getSecondaryBefore/After`, `getTertiaryBefore/After`.
- **Dependencies:** ICU core types (`utypes.h`, `uobject.h`), and `collation.h` for CE construction (`Collation::makeCE`) and constants.
- **Integration role:** Sits between root table serialization and tailoring algorithms; parser/builder code can query legal insertion points in root weight space.
- **Risks:** Many methods rely on strict invariants (“p must occur as a root primary”, nonzero/sentinel constraints). Incorrect input table layout or index boundaries can yield wrong ordering logic.
- **Study notes:** The long data-structure comment is key: table starts with index slots, then compact CE runs with optional omitted common sec/ter and optional primary-range compression.

## FILE: `sources/gaming/wine/libs/icui18n/collationruleparser.cpp`
- **Purpose:** Implements ICU collation rule syntax parser (`&`, relations, options in `[...]`, comments, import, starred relations).
- **Important symbols/config:** `parseRuleChain`, `parseResetAndPosition`, `parseRelationOperator`, `parseSetting`, `parseUnicodeSet`, `setParseError`; flags `STRENGTH_MASK`, `STARRED_FLAG`, `OFFSET_SHIFT`.
- **Dependencies:** `Normalizer2` (NFD/NFC checks), `CollationSettings`, `CollationData`, `UParseError`, `UnicodeSet`, locale/tag APIs (`uloc_forLanguageTag` etc.).
- **Integration role:** Front-end from rule text to builder callbacks via `Sink` (`addReset`, `addRelation`, optimize/suppress contractions), plus optional `Importer` recursion.
- **Risks:** Strict syntax and normalization boundary requirements; recursive `[import ...]` parsing can complicate error offsets/context; many failure paths map to `U_INVALID_FORMAT_ERROR`.
- **Study notes:** Starred relation handling enforces NFD-inert code points and rejects surrogates/U+FFFD..FFFF. Settings handling includes reorder, strength, alternate, maxVariable, case/caseLevel, normalization, numeric.

## FILE: `sources/gaming/wine/libs/icui18n/collationruleparser.h`
- **Purpose:** Declares parser API, callback interfaces, and special reset-position encoding contract.
- **Important symbols/config:** `Position` enum, `POS_LEAD` (U+FFFE), `POS_BASE` (Braille base), `Sink`/`Importer` abstract interfaces, `getReorderCode`.
- **Dependencies:** ICU collation/public types (`ucol.h`, `UnicodeSet`, `UnicodeString`), forward declarations for `CollationData`, `CollationSettings`.
- **Integration role:** Defines extension points consumed by tailoring builder/service code; parser itself is stateful (`rules`, `ruleIndex`, `errorReason`).
- **Risks:** `setSink`/`setImporter` are aliasing, non-owning pointers; caller lifetime must outlive parse.
- **Study notes:** Strength/operator packing is internal (`STRENGTH_MASK`, `STARRED_FLAG`, `OFFSET_SHIFT`), mirrored by cpp logic.

## FILE: `sources/gaming/wine/libs/icui18n/collationsets.cpp`
- **Purpose:** Computes tailored differences and enumerates contractions/expansions from collation trie/CE32 data.
- **Important symbols/config:** `TailoredSet::forData/compare`, `comparePrefixes`, `compareContractions`; `ContractionsAndExpansions::forData/handleCE32/handlePrefixes/handleContractions`.
- **Dependencies:** `CollationData`, `Collation` tag helpers, `UCharsTrie` iterators over context tables, `utrie2_enum`, `UTF16CollationIterator`, `UnicodeSet`.
- **Integration role:** Analysis/metadata layer used by tailoring and possibly diagnostics/serialization paths to know what changed or what strings expand/contract.
- **Risks:** Complex CE32 tag branching; assumptions about builder output (e.g., no offset tags in tailoring); prefix reversal handling is subtle and easy to misuse.
- **Study notes:** Two-pass behavior in `ContractionsAndExpansions::forData` for tailored-vs-base exclusion is central for correct merged views.

## FILE: `sources/gaming/wine/libs/icui18n/collationsets.h`
- **Purpose:** Declares `TailoredSet` and `ContractionsAndExpansions` utility classes.
- **Important symbols/config:** Callback-facing public methods intended for trie enumeration; prefix reversal helpers; `CESink` for CE/expansion callbacks.
- **Dependencies:** `UnicodeSet`, `CollationData`, `Collation::MAX_EXPANSION_LENGTH`.
- **Integration role:** Shared interface between low-level collation data and higher-level consumers needing tailored string sets and expansion inventories.
- **Risks:** Many methods are public only for callback access; not a safety-oriented API. Caller must manage `UnicodeSet*`/sink lifetimes.
- **Study notes:** `checkTailored` tri-state (`0`, `-1`, `+1`) controls behavior in base/tailoring combined enumeration.

## FILE: `sources/gaming/wine/libs/icui18n/collationsettings.cpp`
- **Purpose:** Implements mutable collation runtime options, equality/hash, and script-reordering table/range management.
- **Important symbols/config:** `resetReordering`, `aliasReordering`, `setReordering`, `setReorderArrays`, `reorderEx`, `setStrength`, `setFlag`, `setCaseFirst`, `setAlternateHandling`, `setMaxVariable`.
- **Dependencies:** `CollationData::makeReorderRanges`, `UVector32`, memory helpers (`uprv_malloc/free/memcpy`), `ucol.h`.
- **Integration role:** Core settings object used by collators/tailorings; supports aliasing mmap data or owning copied reordering blobs.
- **Risks:** Ownership mode depends on `reorderCodesCapacity`; incorrect alias/ownership transitions can leak or dangle. Reorder invariants are asserted, not always runtime-guarded.
- **Study notes:** Reorder data packs codes+ranges+256-byte table into one allocation for locality and simplified lifetime.

## FILE: `sources/gaming/wine/libs/icui18n/collationsettings.h`
- **Purpose:** Declares bitfield-based collation options and reordering data structures.
- **Important symbols/config:** Option bits (`CHECK_FCD`, `NUMERIC`, `CASE_LEVEL`, `BACKWARD_SECONDARY`, masks/shifts), `MaxVariable` enum, `reorder()` fast path + split-byte fallback.
- **Dependencies:** `SharedObject`, `Collation` masks/constants, ICU attribute enums.
- **Integration role:** Shared state container for collator behavior (strength, case, alternate handling, numeric, reordering).
- **Risks:** Public fields expose internals; misuse can violate invariants expected by methods.
- **Study notes:** `getTertiaryMask()` and case-bit logic are central to tertiary-level comparison semantics.

## FILE: `sources/gaming/wine/libs/icui18n/collationtailoring.cpp`
- **Purpose:** Implements lifecycle/versioning helpers for `CollationTailoring` container.
- **Important symbols/config:** Constructor ref-counting of `settings`, `ensureOwnedData`, `makeBaseVersion`, `setVersion`, `getUCAVersion`, destructor cleanup of owned resources.
- **Dependencies:** `CollationData`, `CollationSettings`, `Normalizer2Factory`, ICU data/resource/trie/hash APIs.
- **Integration role:** Runtime object encapsulating base or tailored collation data, rules, locale, and auxiliary caches.
- **Risks:** Mixed ownership (owned pointers + aliased `data`); correctness depends on consistent initialization and cleanup paths.
- **Study notes:** Version packing scheme combines builder, UCA, and rules versions into 4-byte `UVersionInfo` for runtime compatibility checks.

## FILE: `sources/gaming/wine/libs/icui18n/collationtailoring.h`
- **Purpose:** Declares immutable-style shared tailoring container and cache entry wrapper.
- **Important symbols/config:** Public fields (`data`, `settings`, `rules`, `actualLocale`, `version`, owned resources), `ensureOwnedData`, version methods, deleted copy ctor.
- **Dependencies:** `SharedObject`, `Locale`, `CollationSettings`, unified cache support.
- **Integration role:** Service/cache boundary object returned by collation loading/building flows.
- **Risks:** Public mutability is by convention (“logically immutable”); thread-safe usage depends on external discipline.
- **Study notes:** `actualLocale` is mutable to allow post-construction service registration updates.

## FILE: `sources/gaming/wine/libs/icui18n/collationweights.cpp`
- **Purpose:** Implements heuristic allocation of `n` CE weights between exclusive bounds for tailoring builder.
- **Important symbols/config:** Byte manipulation helpers, `initForPrimary/Secondary/Tertiary`, `getWeightRanges`, `allocWeights*`, `nextWeight`.
- **Dependencies:** `Collation` byte constants, ICU sort helper (`uprv_sortArray`), assertions.
- **Integration role:** Builder utility for creating legal intermediate weights while respecting byte constraints/compression rules.
- **Risks:** Algorithm-heavy code with edge-case sensitivity (prefix limits, range merging, overflow guard for `0xFF` lead byte).
- **Study notes:** Uses up to 7 candidate ranges (lower/middle/upper by length) then narrows/splits/lengthens to satisfy requested count.

## FILE: `sources/gaming/wine/libs/icui18n/collationweights.h`
- **Purpose:** Declares `CollationWeights` allocator API and internal `WeightRange`.
- **Important symbols/config:** `lengthOfWeight`, `allocWeights`, `nextWeight`, byte bounds arrays, range buffers.
- **Dependencies:** ICU base types/object base.
- **Integration role:** Small focused component used by tailoring construction, not general runtime comparison.
- **Risks:** Stateful iterator (`nextWeight`) mutates internal ranges; caller must follow init/alloc/iterate sequence.
- **Study notes:** `middleLength` differs by level (primary vs secondary/tertiary) and shapes legal byte-space.

## FILE: `sources/gaming/wine/libs/icui18n/collunsafe.h`
- **Purpose:** Generated static data blob of “unsafe” code point ranges/entries for collation processing.
- **Important symbols/config:** `COLLUNSAFE_ICU_VERSION`, `COLLUNSAFE_COLL_VERSION`, `unsafe_serializedCount`, `unsafe_serializedData[]`.
- **Dependencies:** Included by `collationdatareader.cpp`; produced by `gencolusb`.
- **Integration role:** Build-time generated lookup payload used during collation data loading.
- **Risks:** Version skew between generated data and runtime parser can cause subtle behavior mismatches.
- **Study notes:** Marked machine-generated; edits should happen in generator/input data, not here.

## FILE: `sources/gaming/wine/libs/icui18n/compactdecimalformat.cpp`
- **Purpose:** Shim/compat implementation of `CompactDecimalFormat` on top of `DecimalFormat` with property wiring.
- **Important symbols/config:** Constructor sets `compactStyle`, `groupingSize=-2`, `minimumGroupingDigits=2`; parse methods mostly unsupported/no-op.
- **Dependencies:** `number_mapper.h`, `number_decimfmtprops.h`, `DecimalFormatSymbols`.
- **Integration role:** Legacy API surface mapped onto newer number formatting internals.
- **Risks:** Parsing is intentionally unsupported (`U_UNSUPPORTED_ERROR` / `nullptr`), so consumers expecting round-trip parse/format can break.
- **Study notes:** Minimal logic by design; most behavior delegated through shared decimal formatting property pipeline.

## FILE: `sources/gaming/wine/libs/icui18n/coptccal.cpp`
- **Purpose:** Implements Coptic calendar behavior using CECalendar framework.
- **Important symbols/config:** `COPTIC_JD_EPOCH_OFFSET`, `handleGetExtendedYear`, `handleComputeFields`, default-century lazy init globals.
- **Dependencies:** `CECalendar`, `Calendar::getNow`, `umtx_initOnce`.
- **Integration role:** Calendar subtype used by ICU date/time APIs when locale/calendar=`coptic`.
- **Risks:** Global default-century initialization is one-time and silent on failure; fallback values may persist.
- **Study notes:** BCE/CE conversion uses extended-year mapping (`year = 1 - eyear` for BCE).

## FILE: `sources/gaming/wine/libs/icui18n/coptccal.h`
- **Purpose:** Declares `CopticCalendar` class, month/era enums, and calendar framework overrides.
- **Important symbols/config:** `EMonths` (TOUT..NASIE), `EEras` (`BCE`, `CE`), overrides for extended-year/fields/default-century/epoch offset.
- **Dependencies:** `Calendar`, `CECalendar`.
- **Integration role:** Public/internal calendar type metadata and polymorphic integration (`getType`, class ID APIs).
- **Risks:** API comments indicate some withheld ICU4C APIs (`#if 0` blocks), so behavior may differ from ICU4J expectations.
- **Study notes:** Month enum names map to Coptic month terminology for higher-level date formatting usage.

## FILE: `sources/gaming/wine/libs/icui18n/cpdtrans.cpp`
- **Purpose:** Implements `CompoundTransliterator`, chaining multiple transliterators and compound-ID parsing/instantiation.
- **Important symbols/config:** `init(...)`, `set/adoptTransliterators`, `toRules`, `handleTransliterate`, `computeMaximumContextLength`, `%Pass` handling.
- **Dependencies:** `TransliteratorIDParser`, `UVector`, `UnicodeFilter`, base `Transliterator` APIs.
- **Integration role:** Core transliteration composition mechanism used by registry and rule parsing.
- **Risks:** Manual memory management of cloned/adopted transliterators; assignment cleanup path contains a suspicious `uprv_free(trans[n])` on objects (should be `delete`), worth deeper audit.
- **Study notes:** Incremental transliteration mode narrows downstream `limit` to committed output, which is critical for streaming behavior.

## FILE: `sources/gaming/wine/libs/icui18n/cpdtrans.h`
- **Purpose:** Declares `CompoundTransliterator` API and constructors used by registry/parser internals.
- **Important symbols/config:** `getCount/getTransliterator`, `toRules`, `handleTransliterate`, private constructors for alias/parser paths, `PASS_STRING`.
- **Dependencies:** `unicode/translit.h`, `UVector`.
- **Integration role:** Public class contract for composed transliterators plus friend access for transliterator infrastructure.
- **Risks:** Ownership semantics differ between `setTransliterators` (clone) and `adoptTransliterators` (take ownership); misuse can leak/double free.
- **Study notes:** ID composition is semicolon-delimited and reconstructed under reverse-direction init when requested.

## FILE: `sources/gaming/wine/libs/icui18n/csdetect.cpp`
- **Purpose:** Implements charset detection engine orchestration: recognizer registry init, matching, sorting, and enumerable detectable charset lists.
- **Important symbols/config:** Global recognizer table (`fCSRecognizers`), one-time init/cleanup, `CharsetDetector::detect/detectAll`, customizable enable flags.
- **Dependencies:** Recognizer implementations (`csrutf8`, `csrmbcs`, `csrsbcs`, `csr2022`, etc.), `InputText`, `CharsetMatch`, ICU cleanup and enumeration APIs.
- **Integration role:** Main internal backend behind ICU charset detection C/C++ APIs.
- **Risks:** Global mutable recognizer state + per-instance enabled-array indirection; thread-safety relies on init discipline and immutability of recognizer list after setup.
- **Study notes:** `fEnabledRecognizers` is settable but matching loop currently iterates all recognizers without checking it; this looks like a behavior gap worth confirming in surrounding code/API layers.

## FILE: `sources/gaming/wine/libs/icui18n/csdetect.h`
- **Purpose:** Declares `CharsetDetector` object API for input setup, detect/detectAll, strip-tags option, and detectable-charset enumeration/config.
- **Important symbols/config:** `setText`, `setDeclaredEncoding`, `setStripTagsFlag`, `setDetectableCharset`, `getAllDetectableCharsets`.
- **Dependencies:** `uenum.h`, forward decls for detector internals.
- **Integration role:** High-level detection facade around recognizer set and prepared input.
- **Risks:** Stateful (`fFreshTextSet`) object; callers reusing instance must understand when results are recomputed.
- **Study notes:** Static `setRecognizers` centralizes lazy global recognizer bootstrap.

## FILE: `sources/gaming/wine/libs/icui18n/csmatch.cpp`
- **Purpose:** Implements `CharsetMatch` result object behavior.
- **Important symbols/config:** `set(...)`, `getName/getLanguage/getConfidence`, `getUChars` via `ucnv_toUChars`.
- **Dependencies:** `CharsetRecognizer`, `InputText`, ICU converter API (`ucnv_open/close`).
- **Integration role:** Per-recognizer match payload returned by `CharsetDetector`.
- **Risks:** `getUChars` assumes `ucnv_open` success path via status; malformed status handling by caller can propagate failures.
- **Study notes:** Name/language can be supplied explicitly by recognizer or defaulted from recognizer methods.

## FILE: `sources/gaming/wine/libs/icui18n/csmatch.h`
- **Purpose:** Declares `CharsetMatch` data model and accessors.
- **Important symbols/config:** Stores `InputText*`, confidence int, charset/language const char*.
- **Dependencies:** Forward decls only.
- **Integration role:** Lightweight immutable-ish view object after recognizer `set`.
- **Risks:** Holds raw pointers into detector-owned input; lifetime tied to detector internals.
- **Study notes:** Confidence `>0` means possible/legal match per recognizer comment contract.

## FILE: `sources/gaming/wine/libs/icui18n/csr2022.cpp`
- **Purpose:** Implements ISO-2022 family recognizers (JP/KR/CN) using escape-sequence hit/miss scoring.
- **Important symbols/config:** `match_2022`, static escape sequence tables, quality adjustments for low sequence counts/shifts.
- **Dependencies:** `CharsetMatch`, memory/string helpers.
- **Integration role:** Specialized recognizers plugged into global charset detector recognizer list.
- **Risks:** Heuristic approach can mis-rank short samples; depends heavily on escape-sequence prevalence.
- **Study notes:** Returns zero when no hits; KR/CN classes are conditionally excluded under `UCONFIG_ONLY_HTML_CONVERSION`.

## FILE: `sources/gaming/wine/libs/icui18n/csr2022.h`
- **Purpose:** Declares abstract `CharsetRecog_2022` and concrete JP/KR/CN recognizers.
- **Important symbols/config:** Pure virtual dtor in base, shared `match_2022` helper signature, recognizer overrides.
- **Dependencies:** `csrecog.h`.
- **Integration role:** Type hierarchy for ISO-2022-specific detection logic.
- **Risks:** Compile-time feature gating changes available recognizers and detectable charset count.
- **Study notes:** Class split keeps shared scoring logic centralized while allowing per-encoding escape tables.

## FILE: `sources/gaming/wine/libs/icui18n/csrecog.cpp`
- **Purpose:** Minimal base-class implementation for charset recognizers.
- **Important symbols/config:** `CharsetRecognizer::~CharsetRecognizer`, default `getLanguage()` returns empty string.
- **Dependencies:** `csrecog.h`.
- **Integration role:** Common polymorphic base for all recognizer implementations.
- **Risks:** None significant; intentionally thin.
- **Study notes:** Language is optional metadata, not required for matching.

## FILE: `sources/gaming/wine/libs/icui18n/csrecog.h`
- **Purpose:** Declares abstract recognizer interface.
- **Important symbols/config:** Pure virtual `getName()` and `match(...)`, virtual `getLanguage()`.
- **Dependencies:** `inputext.h`, forward `CharsetMatch`.
- **Integration role:** Contract used by detector registry and all concrete recognizers.
- **Risks:** Recognizers must obey match contract (false for incompatible bytes) for detector quality sorting to be meaningful.
- **Study notes:** Header comment notes future need for multi-name recognizers in public detectable-charset enumeration.

## FILE: `sources/gaming/wine/libs/icui18n/csrmbcs.cpp`
- **Purpose:** Implements multibyte charset recognizers and shared heuristic (`match_mbcs`) for Shift_JIS, EUC-JP/KR, Big5, GB18030.
- **Important symbols/config:** `IteratedChar`, encoding-specific `nextChar()` parsers, common-character frequency tables, confidence computation with penalties/log scaling.
- **Dependencies:** `CharsetMatch`, math (`log`), recognizer base classes.
- **Integration role:** Main East Asian MBCS detection subsystem under charset detector.
- **Risks:** Heuristic confidence and hardcoded frequent-char tables may degrade on modern/domain-specific corpora; parser tolerance decisions affect false positives.
- **Study notes:** Early bailout on high invalid-byte ratio improves speed and avoids overconfidence on incompatible data.

## FILE: `sources/gaming/wine/libs/icui18n/csrmbcs.h`
- **Purpose:** Declares MBCS recognizer framework and concrete recognizer classes.
- **Important symbols/config:** `IteratedChar` state carrier, abstract `CharsetRecog_mbcs::nextChar`, derived recognizers for SJIS/EUC/Big5/GB18030.
- **Dependencies:** `csrecog.h`.
- **Integration role:** Shared infrastructure enabling per-encoding byte-iteration logic with common scoring routine.
- **Risks:** Interface assumes raw-byte iteration semantics; derived implementations must maintain `error/done/index` correctly.
- **Study notes:** Explicit note: for Asian charsets detection uses raw input rather than markup-stripped input because multi-byte patterns dominate signal.

