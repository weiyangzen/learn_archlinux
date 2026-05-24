# Research: sources/gaming/wine/libs/icucommon/ucptrie_impl.h

Source group: `group-020076-d99b228260cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icucommon/ucnvscsu.cpp`
- **Purpose**: Implements ICU’s SCSU converter (Standard Compression Scheme for Unicode) in both directions: byte stream `SCSU -> Unicode` and `Unicode -> SCSU`.
- **Important symbols/configuration**:
  - Compile guards: `!UCONFIG_NO_CONVERSION && !UCONFIG_ONLY_HTML_CONVERSION`.
  - SCSU command enums (`SQ0..SQ7`, `SCU`, `SDX`, `UC0..UDX`, etc.), static/dynamic window tables, fixed offsets.
  - Stateful converter context: `SCSUData` (dynamic windows, mode flags, state machine state, LRU window-use policy, locale variant).
  - Public converter hooks via `UConverterImpl` (`_SCSUOpen/_Close/_Reset`, to/from Unicode functions, clone, name).
- **Dependencies**:
  - ICU converter framework (`ucnv.h`, `ucnv_cb.h`, `ucnv_cnv.h`, `ucnv_bld.h`) and UTF helpers (`utf16.h`), plus ICU memory utilities.
- **Integration role**:
  - Registered as shared converter data (`_SCSUData`) and used by ICU conversion APIs when charset is `"SCSU"` (or `SCSU,locale=ja`).
  - Locale impacts initial dynamic-window reuse order (`initialWindowUse` vs `_ja` variant), affecting compression behavior.
- **Risks/maintenance traps**:
  - There are paired implementations with and without offsets (`_WithOffsets` vs plain); comments explicitly warn they must remain identical.
  - Heavy `goto`-driven dual fast/slow loops for performance are correct but fragile to edit.
  - Stateful buffering (`toUBytes`, `fromUChar32`, `charErrorBuffer`) makes boundary/overflow and partial-sequence handling easy to regress.
  - Reserved-command and invalid window definitions intentionally trigger illegal-sequence errors; callback behavior depends on framework handling.
- **Study notes**:
  - Trace by mode first (`single-byte` vs `Unicode mode`), then by state (`readCommand`, quote/define states).
  - For encoder heuristics, focus on `getWindow()`, `getDynamicOffset()`, `useDynamicWindow()` and mode-switch points (`SCU`, `UCn`, `UDn`, `UDX`).

---

### FILE: `sources/gaming/wine/libs/icucommon/ucnvsel.cpp`
- **Purpose**: Implements `UConverterSelector`, a precomputed selector that finds which encodings can represent a given string.
- **Important symbols/configuration**:
  - Core struct: `UConverterSelector` (`trie`, bit-vector table `pv`, encoding names, ownership flags).
  - Builder path: `ucnvsel_open()` -> `generateSelectorData()` (uses converter Unicode sets, writes capability masks into `UPropsVectors`, compacts to `UTrie2`).
  - Query APIs: `ucnvsel_selectForString()` (UTF-16), `ucnvsel_selectForUTF8()`.
  - Serialization and portability: `ucnvsel_serialize()`, `ucnvsel_openFromSerialized()`, internal `ucnvsel_swap()`.
- **Dependencies**:
  - ICU sets/converters/trie/data swap infrastructure: `uniset`, `ucnv`, `utrie2`, `propsvec`, `udataswp`, `ucmndata`, enumeration helpers.
- **Integration role**:
  - Serves as a reusable, serializable accelerator for “which charset(s) can encode this text” decisions.
  - Returns results as ICU `UEnumeration` over encoding names.
- **Risks/maintenance traps**:
  - Bitmask math assumes `encodingsCount` fits `int16_t` paths in enumerator index arrays.
  - Serialized format/version checks are strict; format bumps require coordinated reader/writer/swap updates.
  - `openFromSerialized()` points `pv` and name strings into serialized memory (or swapped copy); lifetime tied to selector object.
- **Study notes**:
  - Understand mask intersection flow: initialize all 1s, intersect per code point, early-exit when mask becomes zero.
  - For portability bugs, inspect index constants and swap order consistency.

---

### FILE: `sources/gaming/wine/libs/icucommon/ucol_data.h`
- **Purpose**: Defines binary layout structs for collation data headers used by common-library swapping code.
- **Important symbols/configuration**:
  - `UCATableHeader` (legacy collation data header with many byte offsets).
  - `InverseUCATableHeader` (inverse UCA table metadata).
  - Magic constant `UCOL_HEADER_MAGIC` for legacy format validation.
- **Dependencies**:
  - ICU core types (`utypes.h`), collation compile guard `!UCONFIG_NO_COLLATION`.
- **Integration role**:
  - Shared contract between collation data producer/consumer and swappers (`ucol_swp.cpp`), avoiding dependency on i18n internals.
- **Risks/maintenance traps**:
  - Layout-sensitive binary ABI: field order/size must remain exact.
  - Offset fields are byte offsets into packed blobs; misuse causes unsafe reads/swaps.
- **Study notes**:
  - Treat this as wire-format schema; pair it with swap logic to understand each offset’s referenced segment.

---

### FILE: `sources/gaming/wine/libs/icucommon/ucol_swp.cpp`
- **Purpose**: Endianness/charset swapping and validation for ICU collation binary data (`ucadata` collation parts and inverse UCA data).
- **Important symbols/configuration**:
  - `ucol_looksLikeCollationBinary()` format sniffing.
  - Two format paths:
    - `swapFormatVersion3()` for legacy header-less v3 payloads.
    - `swapFormatVersion4()` for indexed v4/v5 payloads using index slots (`IX_*`).
  - Public APIs: `ucol_swap()` and `ucol_swapInverseUCA()`.
- **Dependencies**:
  - ICU swap infrastructure (`udataswp`, `udata_swapDataHeader`), trie swappers (`utrie_swap`, `utrie2_swap`), and `ucol_data.h`.
- **Integration role**:
  - Enables cross-platform data loading/build pipelines by converting binary collation assets between platform representations.
- **Risks/maintenance traps**:
  - Strict index/length validation; incorrect metadata causes hard failures (`U_INDEX_OUTOFBOUNDS_ERROR`, `U_UNSUPPORTED_ERROR`).
  - Reserved index areas in v4 path are intentionally rejected if populated.
  - Pointer casts to read small header counts (`uint16_t*`) assume valid alignment and trustworthy input format.
- **Study notes**:
  - Follow “validate -> copy -> swap sections in on-disk order”.
  - Keep constants in sync with collation data reader format (comment explicitly warns about this coupling).

---

### FILE: `sources/gaming/wine/libs/icucommon/ucol_swp.h`
- **Purpose**: Internal declarations for collation-data swap helpers.
- **Important symbols/configuration**:
  - APIs: `ucol_looksLikeCollationBinary`, `ucol_swap`, `ucol_swapInverseUCA`.
  - Guarded by `!UCONFIG_NO_COLLATION`.
- **Dependencies**:
  - `utypes.h`, `udataswp.h`.
- **Integration role**:
  - Public internal interface consumed by ICU data toolchain/runtime for collation payload portability checks and conversion.
- **Risks/maintenance traps**:
  - Must remain signature-compatible with `ucol_swp.cpp`; any mismatch breaks linkage/ABI.

---

### FILE: `sources/gaming/wine/libs/icucommon/ucptrie.cpp`
- **Purpose**: Runtime implementation of ICU CodePointTrie (`UCPTrie`) load, query, range iteration, and serialization.
- **Important symbols/configuration**:
  - Binary load/validation: `ucptrie_openFromBinary()` checks signature/options/type/value-width and computes payload length.
  - Lookup APIs: `ucptrie_get()`, internal index helpers for small/UTF-8 reverse lookup.
  - Range APIs: `ucptrie_getRange()` + surrogate-handling wrapper `ucptrie_internalGetRange()`.
  - Serialization: `ucptrie_toBinary()`.
  - `UCPMap` wrapper functions forward to trie logic.
- **Dependencies**:
  - ICU UTF utilities (`utf8`, `utf16`, safe backtracking), memory/assert helpers, and internal format constants from `ucptrie_impl.h`.
- **Integration role**:
  - Core property/value map primitive used by higher-level ICU components for fast code point classification/value retrieval.
- **Risks/maintenance traps**:
  - Loaded trie references caller-provided binary memory (index/data pointers point into input blob); caller must preserve blob lifetime.
  - No byte-order swap in this loader path; input must match native serialized form expectations.
  - Complex multi-stage indexing and special null/high-value block optimizations are performance-critical but easy to break.
- **Study notes**:
  - Start with `UCPTrieHeader` decoding, then trace `_UCPTRIE_CP_INDEX`-style data-index derivation.
  - For iteration correctness, review null-block shortcuts and surrogate-range merge rules.

---

### FILE: `sources/gaming/wine/libs/icucommon/ucptrie_impl.h`
- **Purpose**: Internal CodePointTrie format/spec header: binary header struct, constants, and internal helper declarations.
- **Important symbols/configuration**:
  - `UCPTrieHeader` wire fields (`signature`, packed `options`, index/data lengths, null offsets, `shiftedHighStart`).
  - Signature constants: `UCPTRIE_SIG` / opposite-endian `UCPTRIE_OE_SIG`.
  - Bit masks and structural constants (`SHIFT_*`, block sizes, limits, null-offset sentinels).
  - Internal API declarations for range handling/debug helpers.
- **Dependencies**:
  - Public trie API (`unicode/ucptrie.h`), optional mutable trie debug include.
- **Integration role**:
  - Canonical shared contract between trie builder/serializer/runtime readers; documents memory-mappable binary layout in detail.
- **Risks/maintenance traps**:
  - Any constant drift from implementation can silently corrupt lookups/serialization compatibility.
  - Packed option bits and split length/null-offset fields are easy to mishandle when extending format.
- **Study notes**:
  - Treat this as the authoritative spec when auditing `openFromBinary()`/`toBinary()` and index math in `ucptrie.cpp`.

