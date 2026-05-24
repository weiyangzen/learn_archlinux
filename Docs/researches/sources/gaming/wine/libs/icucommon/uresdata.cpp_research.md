# Research: sources/gaming/wine/libs/icucommon/uresdata.cpp

Source group: `group-020082-aa51bab2aaea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/libs/icucommon/uprops.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/icucommon/uprops.cpp)
- Purpose: Implements ICU Unicode property query APIs (`u_hasBinaryProperty`, `u_getIntPropertyValue`, min/max/source helpers), including non-core properties from `uprops.icu`, normalization-derived properties, emoji properties, and layout properties.
- Important symbols/configuration: `BinaryProperty`/`IntProperty` dispatch tables (`binProps`, `intProps`) are positional mappings keyed by `UProperty`; `UCONFIG_NO_NORMALIZATION` gates many behaviors; `ulayout_load()` lazily loads INPC/INSC/VO tries via `UInitOnce`.
- Dependencies: Core property words from `uchar.c` (`u_getUnicodeProperties`, `uprv_getMaxValues`), bidi (`ubidi_*`), case (`ucase_*`), normalization (`Normalizer2*`/`unorm_*`), emoji (`EmojiProps`), and trie/data loading (`ucptrie`, `udata`).
- Integration role: Central cross-module bridge from public property APIs to multiple data sources (`uprops`, `ucase`, `ubidi`, normalization data, `ulayout`, emoji data).
- Risks: Table-order coupling is strict (must match `UProperty` enums); lazy global state (`gInpcTrie`/etc.) and cleanup sequencing are sensitive; missing optional data silently yields 0/false in some paths; property behavior changes if normalization is compiled out.
- Study notes: Verify how `uprops_getSource()` is used by UnicodeSet/property enumeration; track string-path special case in `u_stringHasBinaryProperty()` (emoji sequence properties only for relevant `which` range).

### [sources/gaming/wine/libs/icucommon/uprops.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/icucommon/uprops.h)
- Purpose: Defines `uprops.icu` data layout, bitfields, masks, numeric-type encoding, and internal property-source enums/APIs used by property query logic.
- Important symbols/configuration: `UPROPS_*_INDEX` slots, vector-word masks/shifts (`UPROPS_BLOCK_MASK`, `UPROPS_GCB_MASK`, etc.), numeric encoding (`UPROPS_NTV_*` + `UPROPS_NTV_GET_TYPE`), script split/merge (`uprops_mergeScriptCodeOrIndex`).
- Dependencies: Consumed by `uprops.cpp` and lower-level `uchar.c`; depends on ICU internal headers (`uset_imp.h`, `udataswp.h`).
- Integration role: Contract header between binary property data format and runtime extraction logic; also classifies source modules via `UPropertySource`.
- Risks: Constants must stay synchronized with data-generation tooling and enum ordering; bitfield misuse would corrupt property decoding.
- Study notes: Note ICU 13+ script high/low split support and historical comments around emoji bits moving out of word 2.

### [sources/gaming/wine/libs/icucommon/ures_cnv.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/icucommon/ures_cnv.cpp)
- Purpose: Provides `ures_openU()` to open resource bundles with a UTF-16 path argument.
- Important symbols/configuration: Fast invariant conversion path (`uprv_isInvariantUString` + `u_UCharsToChars`), fallback via default converter (`ucnv_fromUChars`) when conversion is enabled.
- Dependencies: `ures_open`, conversion APIs (`ucnv`, `ustr_cnv`), invariant-char utilities.
- Integration role: Thin adapter layer for UTF-16 callers into the byte-path `ures_open()` API.
- Risks: Fixed 1024-byte path buffer; conversion disabled builds return `U_UNSUPPORTED_ERROR` for non-invariant paths; strict argument/error handling can reject long paths.
- Study notes: Behavior is intentionally minimal and delegates all bundle/fallback semantics to `ures_open()`.

### [sources/gaming/wine/libs/icucommon/uresbund.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/icucommon/uresbund.cpp)
- Purpose: Main resource-bundle runtime: open/close, cache/refcount management, locale fallback chain construction, alias resolution, traversal/query APIs, and locale/keyword enumeration helpers.
- Important symbols/configuration: Global cache (`UHashtable *cache`) guarded by `resbMutex`; open modes (`UResOpenType`); CLDR-derived fallback tables (`localefallback_data.h`) via `performFallbackLookup()`/`getParentLocaleID()`; alias recursion limit (`URES_MAX_ALIAS_LEVEL`).
- Dependencies: Low-level resource access (`uresdata.*`, `res_*`), locale parsing (`ulocimp_*`, `uloc_*`), converter/string helpers, cleanup/init (`umtx_initOnce`, `ucln_common_registerCleanup`).
- Integration role: High-level API implementation for `unicode/ures.h`, stitching data loading, inheritance, aliasing, and consumer-facing retrieval functions.
- Risks: High complexity with manual ownership/refcount/parent links; correctness depends on mutex discipline and cache state; several TODO-marked fallback paths are partial; alias/path rewriting logic is subtle; potential status-variable mix-up exists in USR-data branch (checks `intStatus` after `usrStatus` call).
- Study notes: Follow `entryOpen()` + `findFirstExisting()` + `loadParentsExceptRoot()` as the core chain builder; follow `init_resb_result()`/`getAliasTargetAsResourceBundle()` for alias semantics and path rebasing.

### [sources/gaming/wine/libs/icucommon/uresdata.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/icucommon/uresdata.cpp)
- Purpose: Low-level resource file reader/access layer: parse `.res` memory, fetch typed values/tables/arrays, path lookup, and byte-order/charset swapping for data portability.
- Important symbols/configuration: Key macros (`RES_GET_KEY16/32`), format acceptance (`isAcceptable`), initialization (`res_init`), pooled string/key handling, no-inheritance marker detection, table binary search helpers, `ures_swap()` with recursive `ures_swapResource()`.
- Dependencies: `udata`, `udataswp`, `resource.h`, `uresimp.h`, tracing (`utracimp`/`ResourceTracer`), optional collation swap (`ucol_swap`).
- Integration role: Backend used by `uresbund.cpp` for actual resource tree access and by tooling/runtime for endian/charset swapping.
- Risks: Format-version branching (1/2/3) and pool limits are easy to break; `res_findResource()` mutates path buffers in place; swap logic must avoid double-swapping shared items and preserve table sort order semantics.
- Study notes: `ResourceDataValue`/`ResourceTable`/`ResourceArray` methods are key C++ wrappers used by higher-level sink-based fallback enumeration.

### [sources/gaming/wine/libs/icucommon/uresdata.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/icucommon/uresdata.h)
- Purpose: Defines internal resource-bundle binary model and API surface for loading, querying, iterating, and swapping resource data.
- Important symbols/configuration: `Resource` bit layout macros (`RES_GET_TYPE`, `RES_GET_OFFSET`), internal type enum (`URES_TABLE32`, `URES_TABLE16`, `URES_STRING_V2`, `URES_ARRAY16`), indexes/attributes (`URES_INDEX_*`, `URES_ATT_*`), `ResourceData` structure.
- Dependencies: Shared by low-level (`uresdata.cpp`) and high-level (`uresbund.cpp`) layers; C++ tracing/value wrappers depend on `resource.h`/`restrace.h`.
- Integration role: Contract header between resource binary format and runtime readers; centralizes format documentation and invariants.
- Risks: Misinterpreting direct vs offset-backed resources or pool-index thresholds can corrupt reads; API callers must respect mutable-path contract of `res_findResource()`.
- Study notes: The long format commentary is authoritative for on-disk layout, especially v2/v3 additions (16-bit units, pool bundles, shared string-v2 offsets).

