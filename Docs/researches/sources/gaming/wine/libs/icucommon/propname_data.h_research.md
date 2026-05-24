# Research: sources/gaming/wine/libs/icucommon/propname_data.h

Source group: `group-020064-a882a78baa24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icucommon/propname_data.h`
- **Purpose:** Machine-generated ICU data blob for Unicode property names/aliases, compiled only when `INCLUDED_FROM_PROPNAME_CPP` is defined.
- **Important symbols/configuration:**  
  - `PropNameData::indexes[8]` offsets into other tables.  
  - `valueMaps[1424]` maps property/value ids to name group/trie offsets.  
  - `bytesTries[15412]` compressed trie bytes for fast name lookup/parsing.  
  - `nameGroups[23100]` packed null-terminated alias/name strings.
- **Dependencies:** `propname.cpp`/`PropNameData` definitions and ICU namespace macros.
- **Integration role:** Core static lookup payload for Unicode property name parsing/normalization in ICU common.
- **Risks:** Large static footprint; very hard to audit manually; correctness depends entirely on generator/version sync (`genprops/pnamesbuilder.cpp`).
- **Study notes:** Treat as generated binary-like source; meaningful review is schema/consumer logic, not table contents.

### `sources/gaming/wine/libs/icucommon/propsvec.cpp`
- **Purpose:** Implements mutable property-range vectors (`UPropsVectors`) and compaction into deduplicated rows + trie row-index mapping.
- **Important symbols/configuration:**  
  - `UPropsVectors { v, columns, maxRows, rows, prevRow, isCompacted }`.  
  - Capacity tiers: `UPVEC_INITIAL_ROWS`, `UPVEC_MEDIUM_ROWS`, `UPVEC_MAX_ROWS`.  
  - `_findRow()` uses locality fast-path + binary search.  
  - `upvec_setValue()` splits overlapping ranges and applies masked writes.  
  - `upvec_compact()` sorts rows by value columns, deduplicates, emits callbacks.  
  - `upvec_compactToUTrie2WithRowIndexes()` + handler builds frozen 16-bit `UTrie2`.
- **Dependencies:** ICU memory/sort/trie utilities (`cmemory.h`, `uarrsort.h`, `utrie2.h`, `uassert.h`) and constants/types from `propsvec.h`.
- **Integration role:** Builder layer used while generating Unicode property tables; converts interval properties into compact vectors and trie-addressable row indexes.
- **Risks:**  
  - Not thread-safe for concurrent reads: `upvec_getValue()` mutates `prevRow` via cast-away const.  
  - `upvec_compact()` is destructive; post-compact mutation/read APIs intentionally restricted.  
  - Row index must fit 16-bit for trie path (`>0xffff` => `U_INDEX_OUTOFBOUNDS_ERROR`).
- **Study notes:** Key behavior is range splitting + sort/dedup contract with callback phases (special pseudo-CP phase, then real ranges).

### `sources/gaming/wine/libs/icucommon/propsvec.h`
- **Purpose:** Public/internal API contract for Unicode property vectors and compaction callbacks.
- **Important symbols/configuration:**  
  - Pseudo code points: `UPVEC_INITIAL_VALUE_CP`, `UPVEC_ERROR_VALUE_CP`, `UPVEC_START_REAL_VALUES_CP`.  
  - Lifecycle APIs: `upvec_open/close`, `set/get`, `compact`, `getArray/cloneArray`, trie compaction helpers.  
  - `UPVecCompactHandler` callback protocol defines two-phase delivery.
- **Dependencies:** ICU core types + trie headers.
- **Integration role:** Declares data model and state transitions used by ICU property-data build pipeline.
- **Risks:** Misuse across lifecycle boundaries (calling setters/getters after compaction) returns errors/null/0 by design.
- **Study notes:** Read this first before `propsvec.cpp`; comments precisely define compaction semantics and callback guarantees.

### `sources/gaming/wine/libs/icucommon/punycode.cpp`
- **Purpose:** ICU implementation of Punycode encode/decode (`u_strToPunycode`, `u_strFromPunycode`) with UTF-16 handling and ICU error/reporting conventions.
- **Important symbols/configuration:**  
  - Bootstring constants: `BASE=36`, `TMIN=1`, `TMAX=26`, `SKEW=38`, `DAMP=700`, `INITIAL_BIAS=72`, `INITIAL_N=0x80`.  
  - Helpers: `digitToBasic`, `decodeDigit`, `asciiCaseMap`, `adaptBias`.  
  - Input limits (ICU-13727): `ENCODE_MAX_CODE_UNITS=1000`, `DECODE_MAX_CHARS=2000` to bound O(n²) cost.
- **Dependencies:** ICU UTF utilities (`utf16.h`, `ustring.h`, `ustr_imp.h`), memory/string helpers, and `punycode.h`.
- **Integration role:** IDNA-related low-level codec in ICU common; compiled when `!UCONFIG_NO_IDNA`.
- **Risks:**  
  - Strict surrogate validation; unmatched surrogates fail.  
  - Long inputs rejected by hard limits (performance/safety tradeoff).  
  - Arithmetic overflow checks are central; regressions here are high impact.
- **Study notes:** Compare behavior against RFC 3492/ICU tests, especially case flag handling and delimiter split logic.

### `sources/gaming/wine/libs/icucommon/punycode.h`
- **Purpose:** API declaration and usage contract for Punycode encode/decode.
- **Important symbols/configuration:**  
  - Functions: `u_strToPunycode`, `u_strFromPunycode`.  
  - Guarded by `#if !UCONFIG_NO_IDNA`.
- **Dependencies:** `unicode/utypes.h`.
- **Integration role:** External interface consumed by ICU IDNA/string components.
- **Risks:** Comment drift vs implementation: documented error codes/limits are older and do not fully reflect current `U_INPUT_TOO_LONG_ERROR` behavior in `.cpp`; typo in comment (`FASLE`).
- **Study notes:** Trust `.cpp` for exact runtime behavior; treat header comments as partially stale documentation.

