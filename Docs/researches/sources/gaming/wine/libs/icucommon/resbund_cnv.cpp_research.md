# Research: sources/gaming/wine/libs/icucommon/resbund_cnv.cpp

Source group: `group-020066-ebde3519a403`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icucommon/rbbirpt.txt`
- **Purpose:** Declarative grammar/state machine for ICU RBBI rule parsing; source of truth for accepted rule syntax.
- **Important symbols/config:** Named states (`start`, `term`, `expr-cont`, `assign-end`, etc.), character classes (`escaped`, `white_space`, `name_char`), parser actions (`doExprStart`, `doRuleChar`, `doEndOfRule`, etc.), push/pop state behavior.
- **Dependencies:** Converted by `rbbicst.pl` into `rbbirpt.h`; action names must match `RBBIRuleScanner::doParseActions()`.
- **Integration role:** Drives scanner control flow in `rbbiscan.cpp` via generated `gRuleParseStateTable`.
- **Risks:** Grammar/action drift between text table and scanner implementation; ordering of row matches is significant (“first match wins”), so edits can silently change language semantics.
- **Study notes:** Best read alongside `parse()` dispatch loop and `doParseActions()` to map each transition/action to tree mutations.

### `sources/gaming/wine/libs/icucommon/rbbiscan.cpp`
- **Purpose:** Executes the RBBI parser state machine, tokenizes rule text (quotes/comments/escapes/sets/variables), and builds parse trees plus UnicodeSet nodes.
- **Important symbols/config:** `RBBIRuleScanner`, `doParseActions()`, `parse()`, `fixOpStack()`, `scanSet()`, `findSetFor()`, rule options (`!!chain`, `!!forward`, `!!lookAheadHardBreak`, literal-mode toggles).
- **Dependencies:** Generated `rbbirpt.h`, `RBBINode`, `RBBISymbolTable`, `UnicodeSet`, `RBBIRuleBuilder`, ICU error/status APIs.
- **Integration role:** Front-end compiler phase feeding set-builder/table-builder with normalized syntax tree and set inventory.
- **Risks:** Fixed parser stacks (`kStackSize=100`), heavy manual ownership, subtle quote/comment indexing rules, approximate UnicodeSet error location, parser behavior coupled to mutable status handling.
- **Study notes:** Follow lifecycle: `nextCharLL()` -> `nextChar()` -> table match in `parse()` -> `doParseActions()` tree edits.

### `sources/gaming/wine/libs/icucommon/rbbiscan.h`
- **Purpose:** Scanner interface/state declaration for RBBI parsing.
- **Important symbols/config:** `RBBIRuleChar`, `kStackSize`, parser stacks (`fStack`, `fNodeStack`), state flags (`fReverseRule`, `fLookAheadRule`, `fNoChainInRule`), `stripRules()`.
- **Dependencies:** `rbbinode.h`, `rbbirpt.h`, ICU containers/hash/symbol APIs.
- **Integration role:** Contract used by `RBBIRuleBuilder` and `RBBITableBuilder` (`numRules()` etc.).
- **Risks:** Stateful mutable object with many cross-field invariants; header still contains legacy-looking member pointers (`gRuleSet_*`) not used in shown implementation.
- **Study notes:** Map private fields directly to parser phases in `rbbiscan.cpp` for quick debugging.

### `sources/gaming/wine/libs/icucommon/rbbisetb.cpp`
- **Purpose:** Converts referenced UnicodeSets into disjoint runtime character categories and builds code point trie mapping.
- **Important symbols/config:** `RBBISetBuilder::buildRanges()`, `buildTrie()`, `addValToSet(s)`, `mergeCategories()`, `RangeDescriptor` splitting/grouping, reserved categories (`0` unused, `1` EOF, `2` BOF).
- **Dependencies:** `RBBINode` set nodes produced by scanner, ICU `UMutableCPTrie/UCPTrie`.
- **Integration role:** Supplies category mapping and trie consumed by DFA table generation/runtime engine.
- **Risks:** Range splitting/grouping complexity, manual linked-list ownership, dictionary detection by variable name string (`"dictionary"`), category renumbering must stay consistent across all references.
- **Study notes:** Understand in sequence: split ranges by each input set -> group by identical membership -> assign category IDs -> append EOF/BOF handling.

### `sources/gaming/wine/libs/icucommon/rbbisetb.h`
- **Purpose:** Public/internal API for set-building and range metadata.
- **Important symbols/config:** `RangeDescriptor`, `RBBISetBuilder` methods (`buildRanges`, `buildTrie`, `serializeTrie`, `getDictCategoriesStart`, `sawBOF`, `mergeCategories`).
- **Dependencies:** `rbbirb.h`, `UCPTrie` APIs, `UVector`.
- **Integration role:** Boundary between syntax-tree layer and DFA/table-builder layer.
- **Risks:** Exposes mutation-heavy steps that must be called in correct order (`buildRanges` before trie serialization).
- **Study notes:** Treat this as execution plan for character-category pipeline.

### `sources/gaming/wine/libs/icucommon/rbbistbl.cpp`
- **Purpose:** Symbol table implementation for `$variable` definitions/references in RBBI rules and UnicodeSet parsing.
- **Important symbols/config:** `lookup()`, `lookupMatcher()`, `parseReference()`, `addEntry()`, `lookupNode()`, `RBBISymbolTableEntry` ownership behavior.
- **Dependencies:** ICU hash table, `RBBINode`, `UnicodeSet` symbol-table interface.
- **Integration role:** Shared resolver used by scanner and UnicodeSet parser so variable references bind consistently.
- **Risks:** `lookup()`/`lookupMatcher()` caching contract is sequence-sensitive; duplicate variable definitions error out; destructor does custom subtree cleanup for var-ref nodes.
- **Study notes:** Key design: single-char stand-in (`0xFFFF`) bridges `UnicodeSet` parser to actual set pointer.

### `sources/gaming/wine/libs/icucommon/rbbitblb.cpp`
- **Purpose:** Builds runtime DFA tables from parse tree (nullable/firstpos/lastpos/followpos algorithm), including look-ahead/tag/accepting metadata and safe reverse table synthesis.
- **Important symbols/config:** `buildForwardTable()`, `calc*Pos()`, `buildStateTable()`, `mapLookAheadRules()`, `flag*States()`, `mergeRuleStatusVals()`, duplicate state/column elimination, `exportTable()/exportSafeTable()`.
- **Dependencies:** `RBBINode` tree, `RBBISetBuilder` category counts/BOF info, runtime table structs (`rbbidata.h`), scanner `numRules()`.
- **Integration role:** Core compiler backend producing serialized transition tables consumed at runtime by break iterator engine.
- **Risks:** Algorithmic/state explosion on large grammars, manual memory/goto cleanup paths, reliance on sorted-set invariants in `UVector`, many cross-step assumptions (must run in strict order).
- **Study notes:** Read in passes: tree normalization -> Aho functions -> chained/BOF fixups -> DFA construction -> metadata flags -> export/compression.

### `sources/gaming/wine/libs/icucommon/rbbitblb.h`
- **Purpose:** Table-builder and state-descriptor declarations.
- **Important symbols/config:** `RBBITableBuilder` API for forward/safe tables, duplicate detection/removal helpers, `RBBIStateDescriptor` fields (`fAccepting`, `fLookAhead`, `fDtran`, etc.).
- **Dependencies:** `rbbidata.h`, `rbbirb.h`, `rbbinode.h`.
- **Integration role:** Defines compiler backend interface used by rule builder orchestration.
- **Risks:** Large mutable surface area; private helper ordering is implicit rather than type-enforced.
- **Study notes:** Good map for tracing where a runtime table field originates.

### `sources/gaming/wine/libs/icucommon/resbund.cpp`
- **Purpose:** C++ `ResourceBundle` wrapper over C `ures_*` APIs (construction, navigation, typed reads, locale/version access).
- **Important symbols/config:** Constructors/open paths, `get*` accessors, iteration (`hasNext/getNext/resetIterator`), key/index lookup, fallback variant `getWithFallback()`.
- **Dependencies:** `uresimp.h`/ICU C resource subsystem, `Locale`, mutex for lazy cached locale object.
- **Integration role:** High-level API facade for binary `.res` resource consumption.
- **Risks:** Mostly shallow wrapper; correctness depends on C layer behavior and caller status handling; lazy `fLocale` allocation in const method uses lock and mutable state.
- **Study notes:** Historical comments describe old text parsing architecture but current code is thin delegation.

### `sources/gaming/wine/libs/icucommon/resbund_cnv.cpp`
- **Purpose:** `ResourceBundle` constructors that accept `UnicodeString` paths; conversion helper for `ures_openU`.
- **Important symbols/config:** `constructForLocale()`, null-termination of `UnicodeString` path before passing buffer.
- **Dependencies:** `ures_open()`/`ures_openU()`, `Locale`.
- **Integration role:** Path-encoding bridge for Unicode path inputs.
- **Risks:** Minimal; relies on proper temporary null-terminated buffer handling.
- **Study notes:** Complements `resbund.cpp`; no additional lookup logic.

### `sources/gaming/wine/libs/icucommon/resource.cpp`
- **Purpose:** Out-of-line virtual destructors for abstract resource interfaces.
- **Important symbols/config:** `ResourceValue::~ResourceValue()`, `ResourceSink::~ResourceSink()`.
- **Dependencies:** `resource.h`.
- **Integration role:** Ensures proper vtable emission/linking for interface types.
- **Risks:** None notable.
- **Study notes:** Boilerplate translation unit.

### `sources/gaming/wine/libs/icucommon/resource.h`
- **Purpose:** Abstract C++ interfaces for resource bundle traversal and typed value access (`ResourceValue`, `ResourceArray`, `ResourceTable`, `ResourceSink`).
- **Important symbols/config:** Type-safe getters, array/table iteration APIs, no-inheritance marker detection, sink callback contract with `noFallback`.
- **Dependencies:** ICU core/resource types (`ures.h`, `UnicodeString`), optional tracing support (`ResourceTracer` field usage).
- **Integration role:** Internal abstraction used by higher-level resource enumeration logic.
- **Risks:** Lifetime constraints are strict (table/array must outlive related value objects for tracing); mutable `ResourceValue` is explicitly not thread-safe.
- **Study notes:** Key contract layer for implementing structured resource visitors.

### `sources/gaming/wine/libs/icucommon/restrace.cpp`
- **Purpose:** Runtime tracing of resource file/resource-path accesses when `U_ENABLE_TRACING` is enabled.
- **Important symbols/config:** `ResourceTracer::trace/traceOpen`, recursive path assembly via parent tracer, `FileTracer::traceOpen*`.
- **Dependencies:** ICU tracing macros (`UTRACE_*`), `CharString`, `UResourceBundle` internals.
- **Integration role:** Observability/debug instrumentation for data-file and resource lookups.
- **Risks:** Holds raw pointers to external objects by design; misuse/lifetime bugs can crash tracing paths.
- **Study notes:** Check comments/asserts around lifetime assumptions; behavior compiled out when tracing disabled.

### `sources/gaming/wine/libs/icucommon/restrace.h`
- **Purpose:** Tracing API declarations with dual build modes (full tracing vs no-op stubs).
- **Important symbols/config:** `ResourceTracer` constructors (bundle/key/index/parent forms), `maybeTrace()`, `FileTracer`.
- **Dependencies:** `U_ENABLE_TRACING` compile-time flag.
- **Integration role:** Keeps call sites simple while eliminating tracing overhead in non-tracing builds.
- **Risks:** In tracing mode, ownership/lifetime responsibility is on caller.
- **Study notes:** Useful to understand conditional instrumentation behavior without `#ifdef` noise at call sites.

### `sources/gaming/wine/libs/icucommon/ruleiter.cpp`
- **Purpose:** Generic rule-character iterator with variable expansion, escape parsing, whitespace skipping, and position save/restore.
- **Important symbols/config:** `next(options, isEscaped, ec)`, flags (`PARSE_VARIABLES`, `PARSE_ESCAPES`, `SKIP_WHITESPACE`), buffer indirection for expanded variables.
- **Dependencies:** `SymbolTable`, `ParsePosition`, `UnicodeString::unescapeAt`, `PatternProps`.
- **Integration role:** Utility iterator used by parsers needing rule-text scanning semantics independent of specific grammar.
- **Risks:** Variable expansion and outer text position coupling is subtle; malformed escapes/undefined variables propagate via status.
- **Study notes:** Understand `buf`/`bufPos` switching to debug iterator position anomalies.

### `sources/gaming/wine/libs/icucommon/ruleiter.h`
- **Purpose:** Interface contract for `RuleCharacterIterator`.
- **Important symbols/config:** iterator options, `Pos` snapshot struct, lookahead/jumpahead utilities, `DONE` sentinel.
- **Dependencies:** forward declarations for `UnicodeString`, `ParsePosition`, `SymbolTable`.
- **Integration role:** Reusable scanning primitive for rule-like grammars.
- **Risks:** API allows state rewinds and mixed lookahead/advance patterns; misuse can desync parse logic.
- **Study notes:** Read with `.cpp` to internalize exact behavior of variable dereference vs source index movement.

### `sources/gaming/wine/libs/icucommon/schriter.cpp`
- **Purpose:** `StringCharacterIterator` implementation wrapping `UnicodeString` for character iteration APIs.
- **Important symbols/config:** constructors with range/position variants, assignment/equality, `setText/getText`, cloned iterator semantics.
- **Dependencies:** `UCharCharacterIterator`, `UnicodeString`, RTTI.
- **Integration role:** Adapter from `UnicodeString` storage to legacy/abstract iterator interfaces.
- **Risks:** Must keep base-class raw buffer pointer synchronized with owned `UnicodeString` copy (explicitly handled after copies/assignment).
- **Study notes:** Equality intentionally bypasses base pointer-equality check and compares string content/state.

### `sources/gaming/wine/libs/icucommon/serv.cpp`
- **Purpose:** ICU service framework core: keys, factories, listener hooks, registration, fallback lookup, caching of instantiated services and visible IDs/display names.
- **Important symbols/config:** `ICUService`, `ICUServiceKey`, `SimpleFactory`, `CacheEntry` refcounting, `getKey()` fallback loop, cache invalidation on registration changes.
- **Dependencies:** ICU mutex/event/listener infra, `Hashtable`, `UVector`, locale/display-name APIs.
- **Integration role:** Generic plugin/service locator used by ICU subsystems to resolve implementations by descriptor with fallback semantics.
- **Risks:** Complex shared mutable caches under global mutex; reentrancy workaround (`XMutex`) indicates delicate locking assumptions; ownership transfer paths are error-prone.
- **Study notes:** For debugging resolution issues, trace `currentDescriptor()` creation, fallback progression, and cache population order.

