# Research: sources/gaming/wine/libs/icui18n/collationfastlatinbuilder.cpp

Source group: `group-020101-1fc738f2c1f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icui18n/collationdatabuilder.h`
- Purpose: Declares the low-level mutable builder that turns `(prefix, string)->CE/CE32` mappings into runtime `CollationData`.
- Important symbols/config: `CollationDataBuilder`, nested `CEModifier`, context handling (`ConditionalCE32`, `contexts`, `contextChars`), range helpers (`maybeSetPrimaryRange`, `setPrimaryRangeAndReturnNext`), fast-path toggle `enableFastLatin()`, `icu4xMode`.
- Dependencies: `CollationData`, `CollationSettings`, `Normalizer2Impl`, `UTrie2`, `UVector*`, `UnicodeSet/String`, and fast Latin builder/iterator helpers.
- Integration role: Central assembly point for tailorings before binary serialization (`CollationDataWriter`) and runtime load (`CollationDataReader`).
- Risks: High complexity around CE32 tag transitions, context-era invalidation (`contextsEra`), and Hangul/Jamo special handling; easy to regress without broad collation tests.
- Study notes: Track CE32 tag flow (`encodeOneCE*`, `copyFromBaseCE32`, `buildContexts`) first, then fast Latin and unsafe-backward generation.

### FILE: `sources/gaming/wine/libs/icui18n/collationdatareader.cpp`
- Purpose: Implements binary deserialization of collation data into `CollationTailoring`/`CollationData`.
- Important symbols/config: `CollationDataReader::read()`, index-table parsing, format checks (`magic1/2`, `isAcceptable`, UCA version match), optional sections (reorder, trie, ces/ce32s, contexts, unsafe set, fast Latin, scripts, compressible bytes), copy-on-write settings update.
- Dependencies: `CollationTailoring`, `CollationData`, `CollationSettings`, `CollationFastLatin`, `utrie2`, serialized UnicodeSet APIs, root elements validators.
- Integration role: Runtime loader for root and tailored collators; bridges packed bytes to executable compare/sort structures.
- Risks: Strict offset/length assumptions; malformed data can trigger many early errors. Reordering and fast-Latin compatibility logic is subtle.
- Study notes: Read in section order matching `IX_*` offsets, then inspect final settings-delta block (early return vs COW update).

### FILE: `sources/gaming/wine/libs/icui18n/collationdatareader.h`
- Purpose: Declares reader API and authoritative on-disk layout/index constants for format version 5.
- Important symbols/config: `IX_*` enum (shared with byte-swapper), `read()`, `isAcceptable()`, extensive in-file format spec.
- Dependencies: ICU data header types (`UDataInfo`) and `CollationTailoring`.
- Integration role: Contract between writer/reader/tools (`ucol_swp.cpp` must stay in sync).
- Risks: Enum drift breaks ABI/data compatibility immediately.
- Study notes: Treat this file as schema; cross-check every writer offset against these indexes.

### FILE: `sources/gaming/wine/libs/icui18n/collationdatawriter.cpp`
- Purpose: Serializes `CollationData`/`CollationSettings` to ICU binary form for root or tailoring payloads.
- Important symbols/config: `writeBase()`, `writeTailoring()`, internal `write()`, header creation (`DataHeader`, `dataInfo`), dynamic `indexesLength`, alignment logic for 64-bit CE blocks, optional section emission.
- Dependencies: `CollationDataReader::IX_*` schema, `utrie2_serialize`, UnicodeSet serialization, reordering utilities, fast Latin data.
- Integration role: Producer counterpart to `CollationDataReader`; also used by `RuleBasedCollator::cloneBinary/cloneRuleData`.
- Risks: Offset math/alignment bugs can silently produce unreadable binaries; partial-tailoring logic is easy to mis-size.
- Study notes: Follow `totalSize` progression and section-by-section `indexes[...]` writes; that is the serialization truth table.

### FILE: `sources/gaming/wine/libs/icui18n/collationdatawriter.h`
- Purpose: Public static API declaration for collation binary writing.
- Important symbols/config: `writeBase()`, `writeTailoring()`, private `write()`/`copyData()`.
- Dependencies: `CollationData`, `CollationSettings`, `CollationTailoring`, ICU error/version types.
- Integration role: Narrow façade over complex serializer implementation.
- Risks: Minimal in header itself; real risk is caller misuse of buffer/capacity and index array sizing.
- Study notes: Pair with reader header to understand full round-trip contract.

### FILE: `sources/gaming/wine/libs/icui18n/collationfastlatin.cpp`
- Purpose: Implements fast-path collation comparison for supported Latin/punctuation subsets in UTF-16 and UTF-8.
- Important symbols/config: `getOptions()`, `compareUTF16()`, `compareUTF8()`, bailout signaling (`BAIL_OUT_RESULT`), lookup/nextPair helpers, per-level mini-CE extraction (`getSecondaries/cases/tertiaries/quaternaries`).
- Dependencies: `CollationData.fastLatinTable`, `CollationSettings`, constants from `collationfastlatin.h`.
- Integration role: Performance accelerator used when table/settings satisfy constraints; falls back to normal comparator otherwise.
- Risks: UTF-16/UTF-8 paths must stay behaviorally synchronized; bailout boundary mistakes can cause incorrect ordering.
- Study notes: Start with `getOptions()` gating logic, then compare loops level-by-level to see exact fallback triggers.

### FILE: `sources/gaming/wine/libs/icui18n/collationfastlatin.h`
- Purpose: Defines fast-Latin table format, encoding constants, and static comparison API.
- Important symbols/config: format `VERSION=2`, supported char ranges, mini-CE bit layout/masks, contraction/expansion encodings, level constants, `BAIL_OUT`.
- Dependencies: `CollationData` and `CollationSettings` for runtime option computation.
- Integration role: Shared spec for builder (`collationfastlatinbuilder`) and runtime comparator (`collationfastlatin.cpp`).
- Risks: Constant changes require version bump and table regeneration; mismatch causes invalid comparisons.
- Study notes: Understand mask taxonomy first (`SHORT_PRIMARY_MASK`, `INDEX_MASK`, `CASE_MASK`, etc.), then table-format comment block.

### FILE: `sources/gaming/wine/libs/icui18n/collationfastlatinbuilder.cpp`
- Purpose: Builds compact fast-Latin mini-CE table from full `CollationData`.
- Important symbols/config: `forData()`, `loadGroups()`, CE extraction (`getCEsFromCE32*`), uniqueness set + mini encoding (`encodeUniqueCEs`), output assembly (`encodeCharCEs`, `encodeContractions`), overflow handling (`shortPrimaryOverflow`).
- Dependencies: `CollationData`, CE32 tagging (`Collation::*`), `UCharsTrie` for contractions, `UVector64`.
- Integration role: Compile/build-time optimizer producing `fastLatinTable` consumed by runtime fast compare.
- Risks: Many rejection conditions; unsupported CE forms force bailout entries. Primary-range packing overflows can disable fast path.
- Study notes: Trace pipeline order: collect CEs -> dedupe/encode mini CEs -> emit fixed char table -> emit expansions/contractions.

### FILE: `sources/gaming/wine/libs/icui18n/collationfastlatinbuilder.h`
- Purpose: Declares builder object/state for constructing fast-Latin table.
- Important symbols/config: `forData()`, output accessors (`getTable()`, `lengthOfTable()`), internal buffers (`charCEs`, `contractionCEs`, `uniqueCEs`, `miniCEs`), group thresholds (`firstDigitPrimary`, `firstShortPrimary`), `CONTRACTION_FLAG`.
- Dependencies: `CollationFastLatin` constants and `CollationData`.
- Integration role: Stateful one-shot builder feeding collation data assembly.
- Risks: Not reusable by design (`forData` checks `result.isEmpty()`), ownership/memory of `miniCEs` manual.
- Study notes: Use with implementation file to map each private stage method to one output section.

### FILE: `sources/gaming/wine/libs/icui18n/collationfcd.cpp`
- Purpose: Contains generated lookup tables for fast FCD boundary checks.
- Important symbols/config: static arrays `lcccIndex/lcccBits/tcccIndex/tcccBits`.
- Dependencies: Used by inline predicates in `collationfcd.h`.
- Integration role: Data-only acceleration for normalization-safe collation iteration.
- Risks: Generated artifact; manual edits are unsafe and likely to desync from Unicode data generator.
- Study notes: Treat as immutable data blob; behavior is in header helpers.

### FILE: `sources/gaming/wine/libs/icui18n/collationfcd.h`
- Purpose: Provides inline fast tests for leading/trailing canonical combining classes used in FCD checks.
- Important symbols/config: `hasLccc()`, `hasTccc()`, `mayHaveLccc()`, Tibetan special-case helpers (`maybeTibetanCompositeVowel`, `isFCD16OfTibetanCompositeVowel`).
- Dependencies: Generated tables from `collationfcd.cpp`, UTF-16 surrogate helpers.
- Integration role: Hot-path prefilter for iterator/comparison normalization handling.
- Risks: Intentional over-approximation for supplementary handling; correctness relies on conservative behavior.
- Study notes: Pay attention to surrogate logic and Tibetan comments; they explain why fast FCD is not fully precise.

### FILE: `sources/gaming/wine/libs/icui18n/collationiterator.cpp`
- Purpose: Core CE iterator implementation over text, including context matching, contractions, Hangul decomposition, numeric collation, and backward-safe iteration.
- Important symbols/config: `nextCE() pipeline via appendCEsFromCE32()`, `SkippedState` for discontiguous contractions, `previousCE()/previousCEUnsafe()`, numeric encoder (`appendNumericCEs/appendNumericSegmentCEs`), prefix/contraction resolvers.
- Dependencies: `CollationData`, `CollationFCD`, `UCharsTrie`, normalization/FCD metadata, `UVector32`.
- Integration role: Central producer of CEs for compare and sort-key generation.
- Risks: Very stateful logic (forward/backward cursor, skipped marks, numCpFwd limit); subtle edge cases around contractions and surrogate handling.
- Study notes: Map CE32 tags to handling branches first, then study discontiguous contraction algorithm (`nextCE32FromDiscontiguousContraction`) separately.

### FILE: `sources/gaming/wine/libs/icui18n/collationiterator.h`
- Purpose: Declares abstract iterator interface plus shared CE-buffer logic.
- Important symbols/config: `nextCE()`, `previousCE()`, abstract code-point movement methods, `CEBuffer`, builder hooks (`getDataCE32`, `getCE32FromBuilderData`), numeric mode flag.
- Dependencies: `CollationData`, CE32 constants, platform template export for `MaybeStackArray`.
- Integration role: Base class for concrete UTF-16/UTF-8/string iterators and builder-time iterators.
- Risks: Subclasses must honor reset/offset contracts precisely or CE stream correctness breaks.
- Study notes: Understand public contract (`nextCodePoint/previousCodePoint`, offset semantics) before reading subclasses.

### FILE: `sources/gaming/wine/libs/icui18n/collationkeys.cpp`
- Purpose: Builds multi-level sort-key byte streams from CE iteration.
- Important symbols/config: `SortKeyByteSink` append/resize behavior, `SortKeyLevel` scratch buffers, `writeSortKeyUpToQuaternary()`, per-level common-weight compression constants/flows, callback-gated level emission.
- Dependencies: `CollationIterator`, `CollationSettings`, `Collation` weight semantics.
- Integration role: Converts CE sequence to stable binary sort keys used by key-based comparisons/indexing.
- Risks: Compression state machines are dense; mistakes in common-run folding or separators can alter ordering compatibility.
- Study notes: Follow level order (primary -> secondary -> case -> tertiary -> quaternary) and how options alter each level.

### FILE: `sources/gaming/wine/libs/icui18n/collationkeys.h`
- Purpose: Declares sort-key sink abstraction and static key writer API.
- Important symbols/config: `SortKeyByteSink` buffering/overflow contract, `CollationKeys::LevelCallback`, `writeSortKeyUpToQuaternary()`, compression constants.
- Dependencies: ICU `ByteSink`, `Collation`, settings/iterator forward declarations.
- Integration role: API surface for sort-key generation with pluggable output buffers and selective level writing.
- Risks: Sink subclasses must implement `AppendBeyondCapacity`/`Resize` correctly to avoid truncation/corruption.
- Study notes: Understand sink semantics (`IgnoreBytes`, `Overflowed`, `IsOk`) before extending.

### FILE: `sources/gaming/wine/libs/icui18n/collationroot.cpp`
- Purpose: Loads and caches the root collation tailoring (`ucadata`) as a process singleton.
- Important symbols/config: `rootSingleton`, `UInitOnce initOnce`, cleanup hook, `loadFromFile()` vs `udata_openChoice()`, `CollationDataReader::read()` invocation.
- Dependencies: ICU data APIs, file mapping (`umapfile`), `CollationTailoring`, `CollationDataReader`, mutex/init framework.
- Integration role: Entry point for obtaining root `CollationData`/`CollationSettings` reused by all tailorings.
- Risks: Global lifetime/thread-safety concerns; failure paths depend on correct error propagation and header validation.
- Study notes: Trace one-time init and ownership transfer (`LocalPointer` -> `CollationCacheEntry`) to understand memory model.

### FILE: `sources/gaming/wine/libs/icui18n/collationroot.h`
- Purpose: Declares static root-collation provider APIs.
- Important symbols/config: `getRootCacheEntry/getRoot/getData/getSettings`, `forceLoadFromFile`.
- Dependencies: `UDataMemory` and core collation structs.
- Integration role: Minimal façade used by higher-level collator setup.
- Risks: Low in header; caller must handle `UErrorCode` and singleton init timing.
- Study notes: Pair with `.cpp` for init/cleanup behavior.

### FILE: `sources/gaming/wine/libs/icui18n/collationrootelements.cpp`
- Purpose: Implements navigation/query logic over compact root-elements tables (primary/secondary/tertiary boundaries and neighbors).
- Important symbols/config: `lastCEWithPrimaryBefore`, `firstCEWithPrimaryAtLeast`, `getPrimaryBefore/After`, `getSecondaryBefore/After`, `getTertiaryBefore/After`, binary-search helpers `findPrimary/findP`.
- Dependencies: `Collation` constants, packed `elements[]` format (via `CollationRootElements`).
- Integration role: Supports incremental weight computations and boundary lookups used in collation algorithms/builders.
- Risks: Packed-array invariants are strict; range-end and delta-flag handling is error-prone.
- Study notes: Understand sentinel/index invariants and `SEC_TER_DELTA_FLAG`/`PRIMARY_STEP_MASK` semantics before modifying logic.

