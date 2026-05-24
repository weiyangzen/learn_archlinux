# Research: sources/gaming/wine/libs/icui18n/remtrans.cpp

Source group: `group-020118-e984e6c1168e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icui18n/rematch.cpp`

- **Purpose**: Implements `RegexMatcher`, ICU’s runtime regex engine and high-level matcher API (`find`, `matches`, `lookingAt`, groups, replace/split, region/bounds, callbacks, limits).
- **Important symbols/configuration**:
  - `DEFAULT_BACKTRACK_STACK_CAPACITY`, `TIMER_INITIAL_VALUE` control backtracking memory and timeout granularity.
  - `isLineTerminator()` centralizes Unicode line-break handling.
  - Lifecycle/init: `init()`, `init2()`, `reset()`, `resetPreserveRegion()`, destructor ownership cleanup.
  - Public API core: `find*`, `matches*`, `lookingAt*`, `group*`, `start*/end*`, `replaceAll/replaceFirst`, `appendReplacement/appendTail`, `split`.
  - Safety knobs: `setTimeLimit`, `setStackLimit`, `setMatchCallback`, `setFindProgressCallback`.
  - Engine internals: `MatchAt()` and `MatchChunkAt()` interpret compiled opcodes (`URX_*`) using `REStackFrame` backtracking state.
- **Dependencies**:
  - ICU text/Unicode runtime: `UText`, `UnicodeString`, `UnicodeSet`, `BreakIterator`, `uchar/utf16` helpers.
  - Compiled regex metadata/opcodes from `regeximp.h`, `regexst.h`, and `RegexPattern` fields (`fCompiledPat`, `fGroupMap`, `fSets`, `fStartType`, etc.).
  - ICU containers/utilities: `UVector64`, `UVector32`, allocation helpers, hash/set utilities.
- **Integration role**:
  - Consumes `RegexPattern` compile output and executes matching over mutable/immutable text sources.
  - Bridges Java-like matcher semantics (regions, anchoring/transparent bounds, zero-length match progression, replacement/group semantics) into ICU C++ API.
  - Exposes interruption and timeout hooks used by host applications to bound regex work.
- **Risks**:
  - Very large, stateful interpreter with duplicated logic (`MatchAt` vs `MatchChunkAt`) increases divergence/regression risk.
  - Complex boundary/index math across UTF-16/native indexing and region/look bounds is bug-prone.
  - Heavy dynamic allocation/copying paths in replacement/split/group extraction can impact performance/memory.
  - Backtracking engine can still be expensive on pathological patterns; mitigated but not eliminated by stack/time limits and callbacks.
- **Study notes**:
  - Read in order: object lifecycle/init → `find()` start optimizations (`START_*`) → replacement/group APIs → internal opcode loop.
  - Track core mutable state fields (`fMatch*`, `fActive*`, `fAnchor*`, `fLook*`, `fFrame`, `fData`, `fStack`) while stepping.
  - Compare `MatchAt`/`MatchChunkAt` opcode cases side-by-side to understand optimization assumptions and parity expectations.

## FILE: `sources/gaming/wine/libs/icui18n/remtrans.cpp`

- **Purpose**: Implements `RemoveTransliterator`, a transliterator that deletes matched text spans.
- **Important symbols/configuration**:
  - `CURR_ID` = `"Any-Remove"` canonical transliterator ID.
  - `registerIDs()` registers factory and inverse mapping (`Remove` ↔ `Null`).
  - `handleTransliterate()` replaces `[index.start, index.limit)` with empty string and updates `UTransPosition`.
- **Dependencies**:
  - ICU transliteration framework (`Transliterator`, `Replaceable`, registry hooks).
  - Enabled only when `!UCONFIG_NO_TRANSLITERATION`.
- **Integration role**:
  - Plug-in transliterator component available via ICU registry/factory lookup.
  - Typically composed with filters/rules; this class performs pure deletion on already-filtered ranges.
- **Risks**:
  - Semantics are intentionally destructive; misuse in pipelines can silently erase data.
  - Correctness depends on accurate `UTransPosition` updates after deletion.
- **Study notes**:
  - Minimal implementation; most behavior comes from base `Transliterator` filtering/dispatch.
  - Confirm registry ID/inverse behavior in transliterator resolution tests.

## FILE: `sources/gaming/wine/libs/icui18n/remtrans.h`

- **Purpose**: Declares `RemoveTransliterator` API and overridable hooks.
- **Important symbols/configuration**:
  - Class derives from `Transliterator`.
  - Declares `registerIDs`, `clone`, `handleTransliterate`, and ICU RTTI hooks (`getDynamicClassID`, `getStaticClassID`).
  - Guarded by `!UCONFIG_NO_TRANSLITERATION`.
- **Dependencies**:
  - ICU transliteration public headers (`unicode/translit.h`).
- **Integration role**:
  - Public contract used by registry/factory and runtime polymorphism in transliteration pipelines.
- **Risks**:
  - ABI/API stability matters; signature changes affect registry and subclass behavior.
- **Study notes**:
  - Pair with `remtrans.cpp` for behavior; header itself is straightforward interface definition.

## FILE: `sources/gaming/wine/libs/icui18n/repattrn.cpp`

- **Purpose**: Implements `RegexPattern`, the compiled regex object: compile, clone/copy, matcher creation, split helpers, pattern metadata/debug dump.
- **Important symbols/configuration**:
  - Lifecycle/state: `init()`, `zap()`, copy ctor/assignment, destructor.
  - Compile entry points: multiple `compile()` overloads for `UnicodeString`/`UText`, with flag validation and `UREGEX_CANON_EQ` rejection (`U_REGEX_UNIMPLEMENTED`).
  - Runtime handoff: `matcher()` constructs `RegexMatcher` bound to this pattern.
  - Metadata structures: `fCompiledPat`, `fGroupMap`, `fSets`/`fSets8`, start-optimization fields, `fNamedCaptureMap`.
  - Utility APIs: `pattern()`, `patternText()`, `groupNumberFromName()`, `split()`, debug dumps (`dumpOp`, `dumpPattern` under `REGEX_DEBUG`).
- **Dependencies**:
  - Compiler backend `RegexCompile` and opcode/static-set definitions (`regexcmp.h`, `regeximp.h`, `regexst.h`).
  - ICU containers/hash/types: `UVector*`, `UnicodeSet`, `UHash`.
- **Integration role**:
  - Compile-time half of ICU regex system; feeds immutable compiled program and metadata to `RegexMatcher`.
  - Stores optimization hints used by matcher fast paths (`START_*`, min match length, initial chars/string).
- **Risks**:
  - Manual deep-copy logic across multiple owned pointers/containers is fragile.
  - Error-path handling relies on deferred status and careful cleanup; easy to leak or leave partial state if modified.
  - Named capture map ownership rules (allocated keys, hash deleters) require strict consistency.
- **Study notes**:
  - Start with `compile()` + `RegexCompile` invocation path, then inspect how produced fields are consumed in `RegexMatcher`.
  - Focus on ownership boundaries (`fPatternString` vs `fPattern`, sets/hash vectors) before changing copy/assignment semantics.

