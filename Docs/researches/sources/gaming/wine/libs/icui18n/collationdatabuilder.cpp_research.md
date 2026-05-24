# Research: sources/gaming/wine/libs/icui18n/collationdatabuilder.cpp

Source group: `group-020100-0bfb3dfa2e8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icui18n/coll.cpp`

- **Purpose:** Main ICU C++ `Collator` front-door: instance creation, service registration hooks, locale availability, keyword-driven attribute setup, and legacy API wrappers.
- **Important symbols/config:** `Collator::createInstance()`, `Collator::makeInstance()`, `setAttributesFromKeywords()`, `collAttributes[]`, `collAttributeValues[]`, `collReorderCodes[]`, `availableLocaleList`, `gService`, `UInitOnce`, `UCONFIG_NO_SERVICE`, `UCONFIG_NO_COLLATION`.
- **Dependencies:** ICU service/resource/runtime plumbing (`servloc.h`, `uresimp.h`, `umutex.h`, `ucol_imp.h`, `collationroot.h`, `collationdata.h`, `collationtailoring.h`, `tblcoll.h`).
- **Integration role:** Bridges locale/resource/service layers to concrete `RuleBasedCollator` instances; applies locale keyword overrides after loading root/tailored collation data; exposes registration APIs for custom collators.
- **Risks:** Global static state + init/cleanup ordering; unsupported/deprecated keywords return hard errors; strict parsing for reorder codes/scripts; failure paths depend on correct refcount balancing (`CollationCacheEntry::removeRef()`).
- **Study notes:** Trace creation path in order: `createInstance()` -> service or `makeInstance()` -> `setAttributesFromKeywords()`; review handling of unsupported attributes (`kv`, `colReorder`, deprecated keys) and service fallback behavior.

## FILE: `sources/gaming/wine/libs/icui18n/collation.cpp`

- **Purpose:** Implements low-level arithmetic for primary-weight generation and stepping.
- **Important symbols/config:** `incTwoBytePrimaryByOffset()`, `incThreeBytePrimaryByOffset()`, `decTwoBytePrimaryByOneStep()`, `decThreeBytePrimaryByOneStep()`, `getThreeBytePrimaryForOffsetData()`, `unassignedPrimaryFromCodePoint()`.
- **Dependencies:** `Collation` constants from `collation.h`, `U_ASSERT`.
- **Integration role:** Shared helper math used by builders/runtime when deriving primaries for OFFSET-tag mappings and implicit/unassigned code points.
- **Risks:** Byte-range arithmetic is delicate (compressible vs non-compressible ranges 251/254); assumptions about no further overflow/underflow are explicit and must hold at call sites.
- **Study notes:** Verify formulas against comments on reserved bytes (`PRIMARY_COMPRESSION_LOW_BYTE`) and ensure callers constrain offsets/steps.

## FILE: `sources/gaming/wine/libs/icui18n/collation.h`

- **Purpose:** Core collation v2 schema: CE/CE32 encoding model, tag definitions, masks, constants, and static helper APIs.
- **Important symbols/config:** CE32 tag enum (`LONG_PRIMARY_TAG`, `EXPANSION_TAG`, `CONTRACTION_TAG`, `OFFSET_TAG`, etc.), masks (`SECONDARY_MASK`, `ONLY_TERTIARY_MASK`), special values (`FALLBACK_CE32`, `UNASSIGNED_CE32`), encode/decode helpers (`tagFromCE32()`, `ceFromCE32()`, `makeCE32FromTagIndexAndLength()`).
- **Dependencies:** ICU base types only (`utypes.h`); consumed broadly by runtime and builder modules.
- **Integration role:** Contract layer every collation component relies on for interpreting encoded weights/data-table references.
- **Risks:** Bit-layout coupling across many files; any change to constants/tags can silently corrupt interpretation of serialized/runtime data.
- **Study notes:** Treat as canonical spec for CE32 semantics; read alongside `collationdata.*` and `collationdatabuilder.*` for producer/consumer symmetry.

## FILE: `sources/gaming/wine/libs/icui18n/collationbuilder.cpp`

- **Purpose:** Full tailoring compiler: parses rules, builds tailored CE graph, performs canonical closure, assigns final weights, and materializes `CollationTailoring`.
- **Important symbols/config:** `RuleBasedCollator::internalBuildTailoring()`, `CollationBuilder::parseAndBuild()`, node-graph ops (`findOrInsert*`, `insertTailoredNodeAfter()`), closure functions (`addWithClosure()`, `addOnlyClosure()`, `addTailComposites()`), `makeTailoredCEs()`, `finalizeCEs()`, `ucol_openRules()`, `ucol_getUnsafeSet()`.
- **Dependencies:** Parser (`collationruleparser.h`), data builder (`collationdatabuilder.h`), root data/elements/settings, normalization/canonical iteration (`Normalizer2`, `CanonicalIterator`), fast-latin and iterator/runtime helpers.
- **Integration role:** Build-time path for rule-based collators and locale-tailoring synthesis; feeds runtime data structures through `CollationDataBuilder`.
- **Risks:** Complex stateful graph algorithm with many unsupported-edge checks (Hangul/Jamo contextual limits, before-strength boundaries, gap exhaustion); high sensitivity to normalization/FCD correctness; potential error propagation via `parserErrorReason`.
- **Study notes:** Best entry path: `parseAndBuild()` -> `addReset()`/`addRelation()` callbacks -> `makeTailoredCEs()` -> `finalizeCEs()`; focus on temporary CE encoding and later replacement.

## FILE: `sources/gaming/wine/libs/icui18n/collationbuilder.h`

- **Purpose:** Declares `CollationBuilder` API and documents the internal node graph/temporary CE encoding strategy.
- **Important symbols/config:** `CollationBuilder` (implements `CollationRuleParser::Sink`), node bit flags (`HAS_BEFORE2`, `HAS_BEFORE3`, `IS_TAILORED`), temp CE helpers (`tempCEFromIndexAndStrength()`, `isTempCE()`), graph storage (`UVector32 rootPrimaryIndexes`, `UVector64 nodes`).
- **Dependencies:** Parser sink interface, root elements, ICU vectors/unicode strings/sets.
- **Integration role:** Defines builder contract used by `RuleBasedCollator` construction and data rewrite/finalization flow.
- **Risks:** Encoded-index limits (`MAX_INDEX` 20-bit); correctness depends on stable node indexes and linked-list invariants.
- **Study notes:** The long node-structure comment is key; read it before debugging `collationbuilder.cpp`.

## FILE: `sources/gaming/wine/libs/icui18n/collationcompare.cpp`

- **Purpose:** Runtime comparison engine through quaternary level using precomputed CEs and settings.
- **Important symbols/config:** `CollationCompare::compareUpToQuaternary()`, handling of variable weighting (`ALTERNATE_MASK`/`variableTop`), backward secondary (`BACKWARD_SECONDARY`), case level (`CASE_LEVEL`, `UPPER_FIRST`), tertiary masking/reordering.
- **Dependencies:** `CollationIterator`, `CollationSettings`, `Collation` constants, `ucol.h` result enums.
- **Integration role:** Core compare routine likely used by rule-based collator comparison APIs after CE iteration setup.
- **Risks:** Multi-level early-exit logic is intricate; correctness depends on CE invariants (merge separators, NO_CE markers, case bits); reordering must be consistently applied at primary/quaternary differences.
- **Study notes:** Follow pass order: primary scan/buffering -> secondary (forward/backward) -> case -> tertiary -> quaternary; each stage assumes previous-level tie.

## FILE: `sources/gaming/wine/libs/icui18n/collationcompare.h`

- **Purpose:** Minimal declaration for static comparison helper class.
- **Important symbols/config:** `CollationCompare::compareUpToQuaternary(...)`.
- **Dependencies:** Forward declarations (`CollationIterator`, `CollationSettings`) and `ucol.h`.
- **Integration role:** Lightweight interface boundary separating compare algorithm implementation from callers.
- **Risks:** Thin header; risk is mostly ABI/signature drift with implementation.
- **Study notes:** Use as map to locate compare entrypoint, then inspect `.cpp` for behavior.

## FILE: `sources/gaming/wine/libs/icui18n/collationdata.cpp`

- **Purpose:** Runtime `CollationData` behavior: CE32 indirection resolution, single-CE extraction, script-group lookup, and reorder-range generation.
- **Important symbols/config:** `getIndirectCE32()`, `getFinalCE32()`, `getSingleCE()`, `getFirst/LastPrimaryForGroup()`, `getGroupForPrimary()`, `getEquivalentScripts()`, `makeReorderRanges()`, `addLowScriptRange()`, `addHighScriptRange()`.
- **Dependencies:** `Collation` encoding helpers, script/reorder constants (`ucol.h`, `uscript.h`), `UVector32`.
- **Integration role:** Read-side interpreter of immutable collation tables for iteration, reordering, and API queries.
- **Risks:** `getSingleCE()` intentionally rejects many special-tag cases; reorder-range construction has strict argument semantics and can overflow available lead-byte space.
- **Study notes:** Compare `getSingleCE()` logic with builder equivalent to verify producer/consumer parity.

## FILE: `sources/gaming/wine/libs/icui18n/collationdata.h`

- **Purpose:** Defines immutable runtime collation-data container layout and accessor helpers.
- **Important symbols/config:** Data members (`trie`, `ce32s`, `ces`, `contexts`, `base`, `jamoCE32s`, script tables, fast-latin table), helper methods (`getCE32()`, `isDigit()`, `isUnsafeBackward()`, `getCEFromOffsetCE32()`, reordering APIs), constants (`JAMO_CE32S_LENGTH`, reorder reserved codes).
- **Dependencies:** Trie/normalization/unicode-set infrastructure (`utrie2.h`, `normalizer2impl.h`, `uniset.h`) and `collation.h`.
- **Integration role:** Shared runtime payload passed into iterators/comparators/settings; also used as base during tailoring.
- **Risks:** Many raw pointer fields require strict lifetime management by loaders/builders; misaligned lengths/pointers can break decoding silently.
- **Study notes:** Treat as memory-layout reference when auditing loader/deserializer code.

## FILE: `sources/gaming/wine/libs/icui18n/collationdatabuilder.cpp`

- **Purpose:** Build-time assembler for `CollationData`: trie mappings, context/prefix/contraction tries, CE/CE32 pools, Hangul/Jamo handling, digit/lead-surrogate tagging, and optional fast-latin table.
- **Important symbols/config:** `ConditionalCE32`, `DataBuilderCollationIterator`, `addCE32()`, `encodeCEs()/encodeExpansion*()`, `copyFromBaseCE32()`, `buildContext()/buildContexts()`, `buildMappings()`, `setDigitTags()`, `setLeadSurrogates()`, `getJamoCE32s()`, `copyFrom(...)`.
- **Dependencies:** ICU trie builders, Unicode sets/tries, collation runtime classes, normalization impl, fast-latin builder, vectors.
- **Integration role:** Producer counterpart to `CollationData`; consumed by `CollationBuilder` to materialize tailored runtime data and by copying/finalization passes.
- **Risks:** High complexity around contextual mapping lists and cached built contexts (`contextsEra` invalidation); ICU4X mode introduces divergent constraints and rejection paths; index limits (`Collation::MAX_INDEX`) can overflow with large tailorings.
- **Study notes:** Key mental model is two-phase build: mutable builder structures (including builder-only CE32 tags) -> `buildMappings()` normalization into frozen runtime trie/data.

