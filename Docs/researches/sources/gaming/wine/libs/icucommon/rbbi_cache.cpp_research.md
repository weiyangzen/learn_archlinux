# Research: sources/gaming/wine/libs/icucommon/rbbi_cache.cpp

Source group: `group-020065-1415b40ebb54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icucommon/putil.cpp`
- **Purpose:** ICU “platform utilities” implementation: time/clock, floating-point helpers, locale/codepage discovery, timezone name resolution, data-directory configuration, and dynamic library loading wrappers.
- **Important symbols/configuration:** `uprv_getUTCtime`, `uprv_getRawUTCtime`, `uprv_tzname`, `uprv_getDefaultLocaleID`, `uprv_getDefaultCodepage`, `u_setDataDirectory`, `u_getDataDirectory`, `u_getTimeZoneFilesDirectory`; compile-time gates like `U_PLATFORM_*`, `U_POSIX_LOCALE`, `IEEE_754`, `U_ENABLE_DYLOAD`, `U_DEBUG_FAKETIME`.
- **Dependencies:** ICU core utilities (`umutex`, `ucln_cmn`, `cstring`, `charstr`, `uprefs`) + heavy OS headers (`windows.h`, POSIX time/dir APIs, Android system properties).
- **Integration role:** Central low-level abstraction layer used broadly by ICU common/runtime; many higher-level APIs rely on these defaults and wrappers.
- **Risks:** Many global mutable caches (`gDataDirectory`, timezone buffers, locale cache) with mixed thread-safety assumptions; platform-conditional branches are complex and fragile; timezone autodetection heuristics (`/etc/localtime` link/file matching) can be expensive or environment-dependent.
- **Study notes:** Read alongside `putilimp.h` macro defaults; trace initialization/cleanup (`ucln_common_registerCleanup`) and one-time init paths (`UInitOnce`).

## FILE: `sources/gaming/wine/libs/icucommon/putilimp.h`
- **Purpose:** Internal platform-configuration header for `putil` internals and utility declarations.
- **Important symbols/configuration:** feature macros (`U_HAVE_NL_LANGINFO_CODESET`, `U_TZSET`, `U_TIMEZONE`, `U_TZNAME`, `U_HAVE_DIRENT_H`, `U_HAVE_MMAP`, `U_HAVE_POPEN`), arithmetic-shift assumption (`U_SIGNED_RIGHT_SHIFT_IS_ARITHMETIC`), `IEEE_754`, `U_MAX_PTR`, `pinCapacity<T>()`.
- **Dependencies:** `unicode/utypes.h`, `unicode/putil.h`; exposes contracts implemented in `putil.cpp`.
- **Integration role:** Compile-time compatibility shim controlling which libc/platform APIs ICU expects; also declares numerous internal utility APIs consumed across ICU common.
- **Risks:** Macro-driven behavior can diverge subtly per platform/toolchain; fallback typedef for `uintptr_t` reflects legacy portability constraints.
- **Study notes:** Treat as the authoritative map of portability assumptions before reading `putil.cpp` branches.

## FILE: `sources/gaming/wine/libs/icucommon/rbbi.cpp`
- **Purpose:** Runtime engine and public API implementation for `RuleBasedBreakIterator`.
- **Important symbols/configuration:** constructors from rules/binary/UDataMemory, `handleNext`/`handleSafePrevious` templated DFA execution, cache orchestration (`BreakCache`, `DictionaryCache`), language-engine factory plumbing, `getRuleStatus*`.
- **Dependencies:** `rbbidata`, `rbbi_cache`, `brkeng`, `ucptrie`, `utext`, ICU cleanup/init utilities.
- **Integration role:** Core boundary iteration path (grapheme/word/line/sentence style rules); bridges compiled RBBI data to per-text iteration behavior.
- **Risks:** Assignment/copy paths have TODOs (partial cache/engine cloning); correctness depends on cache invariants and lookahead bookkeeping (`fLookAheadMatches`); global factory state (`gLanguageBreakFactories`) adds shared-state complexity.
- **Study notes:** Follow call chain `next()/previous()/following()/preceding()` → cache methods → `handleNext` state machine for real behavior.

## FILE: `sources/gaming/wine/libs/icucommon/rbbi_cache.cpp`
- **Purpose:** Implements two caches used by RBBI runtime: dictionary-segment boundary cache and main circular break-boundary cache.
- **Important symbols/configuration:** `DictionaryCache::populateDictionary`, `BreakCache::populateNear`, `populateFollowing`, `populatePreceding`, fixed `CACHE_SIZE` interactions from header.
- **Dependencies:** `RuleBasedBreakIterator` internals, `LanguageBreakEngine`, trie category lookups, `UVector32`.
- **Integration role:** Performance and correctness layer between API calls and expensive DFA/dictionary segmentation; unifies dictionary and non-dictionary boundaries.
- **Risks:** Complex edge handling around safe reverse points; linear scans in dictionary cache; buffer-eviction policy and retained-position semantics can be subtle under random access.
- **Study notes:** Understand invariants of `fStartBufIdx/fEndBufIdx/fBufIdx/fTextIdx`; many API correctness guarantees depend on these.

## FILE: `sources/gaming/wine/libs/icucommon/rbbi_cache.h`
- **Purpose:** Declares `RuleBasedBreakIterator::DictionaryCache` and `BreakCache`.
- **Important symbols/configuration:** `CACHE_SIZE=128` (power-of-two static assert), circular-buffer helpers, `UpdatePositionValues` policy, public cache methods used by iterator API.
- **Dependencies:** ICU `rbbi` class declarations and `UVector32`.
- **Integration role:** Defines caching contract used by `rbbi.cpp` runtime methods.
- **Risks:** Internal fields are tightly coupled to `RuleBasedBreakIterator` state; misuse can desync `fPosition`/status vs cache indices.
- **Study notes:** Header comments are strong design documentation; read before implementation for intent.

## FILE: `sources/gaming/wine/libs/icucommon/rbbidata.cpp`
- **Purpose:** Runtime wrapper for compiled RBBI binary data plus swap/validation utilities.
- **Important symbols/configuration:** `RBBIDataWrapper::init`, data-format checks (`fMagic`, `RBBI_DATA_FORMAT_VERSION`), `ucptrie_openFromBinary`, refcount (`addReference/removeReference`), `ubrk_swap`.
- **Dependencies:** ICU data-memory (`udata`), trie APIs, atomic mutex ops, byte-swap framework (`UDataSwapper`).
- **Integration role:** Decodes/owns rule tables consumed by `RuleBasedBreakIterator`; provides safe sharing across iterators.
- **Risks:** `hashCode()` is weak (`fFTableLen` only); `operator==` can be expensive (`memcmp` over full data); binary-format strictness means version mismatches fail hard.
- **Study notes:** `ubrk_swap` is important for cross-endian/build tooling and explains exact serialized layout assumptions.

## FILE: `sources/gaming/wine/libs/icucommon/rbbidata.h`
- **Purpose:** Defines serialized RBBI data structures, constants, and wrapper class interface.
- **Important symbols/configuration:** `RBBIDataHeader`, `RBBIStateTable`, row templates (`RBBIStateTableRow8/16`), flags (`RBBI_LOOKAHEAD_HARD_BREAK`, `RBBI_BOF_REQUIRED`, `RBBI_8BITS_ROWS`), `ACCEPTING_UNCONDITIONAL`.
- **Dependencies:** ICU core types, `ucptrie`, `udata`, swap interfaces.
- **Integration role:** Shared contract between rule compiler (`rbbirb`) and runtime (`rbbi`).
- **Risks:** Layout is ABI/data-format critical; any structural change requires coordinated generator/runtime/swap updates.
- **Study notes:** Use as canonical schema when tracing table offsets in `flattenData()` and `ubrk_swap()`.

## FILE: `sources/gaming/wine/libs/icucommon/rbbinode.cpp`
- **Purpose:** Implements parse-tree node behavior for rule compilation.
- **Important symbols/configuration:** tree cloning (`cloneTree`), variable/set flattening (`flattenVariables`, `flattenSets`), node discovery (`findNodes`), debug printers.
- **Dependencies:** `rbbirb`, UnicodeSet/String, `UVector`.
- **Integration role:** Intermediate representation manipulated during parse/compile pipeline before DFA table building.
- **Risks:** Explicit TODO notes potential undefined behavior (`delete this` in `flattenVariables`); ownership rules differ by node type (`varRef`, `setRef`) and are easy to break.
- **Study notes:** Memory ownership conventions here are crucial for safe modifications in parser/builder stages.

## FILE: `sources/gaming/wine/libs/icucommon/rbbinode.h`
- **Purpose:** Declares `RBBINode` structure-like class and parse-tree metadata.
- **Important symbols/configuration:** `NodeType`, operator precedence enum, nullable/position/follow-pos fields, rule flags (`fRuleRoot`, `fChainIn`, `fLookAheadEnd`).
- **Dependencies:** ICU object/string types.
- **Integration role:** Core AST node contract shared by scanner, set builder, table builder.
- **Risks:** Public mutable fields encourage direct manipulation; correctness depends on maintaining parent/child and position-set consistency.
- **Study notes:** Field comments encode compiler algorithm assumptions (Aho-style nullable/first/last/follow sets).

## FILE: `sources/gaming/wine/libs/icucommon/rbbirb.cpp`
- **Purpose:** Top-level RBBI rule compiler implementation (`RBBIRuleBuilder`).
- **Important symbols/configuration:** pipeline: parse (`RBBIRuleScanner`) → set/category building (`RBBISetBuilder`) → forward table (`RBBITableBuilder`) → table/category optimization → safe reverse table → trie serialization → `flattenData`.
- **Dependencies:** `rbbiscan`, `rbbisetb`, `rbbitblb`, `rbbidata`, ICU string/parse APIs.
- **Integration role:** Produces `RBBIDataHeader` binary consumed by runtime iterators and stored in ICU data.
- **Risks:** Status propagation is central; optimization merges classes/states and mutates earlier assumptions; serialization offsets/sizes must remain aligned and consistent.
- **Study notes:** `optimizeTables()` loop and `flattenData()` layout logic are the highest-value paths to understand compiler output fidelity.

## FILE: `sources/gaming/wine/libs/icucommon/rbbirb.h`
- **Purpose:** Declarations for rule-builder subsystem classes and shared compile-time structures.
- **Important symbols/configuration:** `RBBIRuleBuilder`, `RBBISymbolTable`, `RBBISymbolTableEntry`, `RBBISetTableEl`, `IntPair`, debug print macros.
- **Dependencies:** `SymbolTable` interface, UnicodeSet parsing, hash/vector utilities.
- **Integration role:** Defines interfaces used across scanner/set-builder/table-builder modules.
- **Risks:** Builder exposes extensive mutable internal state for cross-module access; tight coupling increases maintenance cost.
- **Study notes:** Read together with implementation files to map ownership/responsibility between scanner, set builder, and table builder.

## FILE: `sources/gaming/wine/libs/icucommon/rbbirpt.h`
- **Purpose:** Generated parser state-table header for RBBI rule language scanner/parser.
- **Important symbols/configuration:** character classes (`kRuleSet_*`), parse actions enum (`RBBI_RuleParseAction`), transition table `gRuleParseStateTable`, optional debug state names.
- **Dependencies:** Consumed by rule scanner (`rbbiscan`), generated from `rbbirpt.txt` via `rbbicst.pl`.
- **Integration role:** Encodes parser automaton behavior without handwritten parser logic.
- **Risks:** Generated artifact; manual edits are unsafe and will be overwritten; parser bugs usually require source grammar/table-generator fixes.
- **Study notes:** Best used as reference when debugging scanner state/action transitions, not as an edit target.

