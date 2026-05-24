# Research: sources/gaming/wine/libs/icucommon/udataswp.cpp

Source group: `group-020077-5c8e40e1fafe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/icucommon/ucurr.cpp`
- **Purpose:** Core ICU currency implementation (`ucurr_*` APIs): locale→currency resolution, display names/plurals, parsing from text, fraction/rounding metadata, availability-by-date, and currency enumerations.
- **Important symbols/config:** `LAST_RESORT_DATA`, `POW10`, resource keys (`supplementalData`, `CurrencyMeta`, `CurrencyMap`, `Currencies*`, `CurrencyPlurals`), caches (`gIsoCodes`, `gCurrSymbolsEquiv`, `currCache[10]`), `UInitOnce`/cleanup hooks, `gCurrencyList`.
- **Dependencies:** ICU resource APIs (`ures_*`), locale APIs (`uloc*`), Unicode string/case APIs, `UEnumeration`, `UHashtable`, mutex/cleanup infra, static Unicode sets (`static_unicode_sets.h`) for symbol equivalences.
- **Integration role:** Used by higher-level number/currency formatting and parsing paths; exposes both public C APIs and internal helpers (`uprv_parseCurrency`, `uprv_currencyLeads`, `uprv_getStaticCurrencyName`).
- **Risks:** Heavy manual memory/lifetime management; cache/refcount complexity; locale fallback recursion; hardcoded `MAX_CURRENCY_NAME_LEN=100` truncates parse window; correctness depends on CLDR resource shape; `gCurrencyList` requires strict maintenance ordering/flags.
- **Study notes:** Parsing uses sorted arrays plus binary-range narrowing then linear scan; symbol equivalence builds circular relations (`makeEquivalent` + `EquivIterator`); availability/date logic is driven from `CurrencyMap` `from`/`to` vectors.

### `sources/gaming/wine/libs/icucommon/ucurrimp.h`
- **Purpose:** Internal currency interface shared by ICU components.
- **Important symbols/config:** Declarations for `uprv_getStaticCurrencyName`, `uprv_parseCurrency`, `uprv_currencyLeads`.
- **Dependencies:** `UnicodeString`, `ParsePosition`, `UnicodeSet`, `UErrorCode`.
- **Integration role:** Bridge between public currency APIs and internal formatter/parser codepaths.
- **Risks:** Internal contract requires non-null/valid args; misuse can silently produce partial parse behavior.
- **Study notes:** Documents tie-breaking: longest match wins; display-name match generally preferred over ISO code unless shorter than 3.

### `sources/gaming/wine/libs/icucommon/udata.cpp`
- **Purpose:** High-level ICU data loading subsystem: path search, package/individual-file loading, caching, common-data registration, and open-choice orchestration.
- **Important symbols/config:** `gCommonICUDataArray[10]`, `gCommonDataCache`, `gDataFileAccess`, `extendICUData()`, `UDataPathIterator`, `doOpenChoice()`, `openCommonData()`.
- **Dependencies:** `udatamem`, `ucmndata` (TOC lookup), `umapfile` (mapping), mutex/init-once/cleanup, file/path utilities, `UDataMemoryIsAcceptable` callbacks.
- **Integration role:** Central entry for `udata_open`, `udata_openChoice`, `udata_setCommonData`, `udata_setAppData`; foundational for all ICU data consumers.
- **Risks:** Cache keys use basename (directory collisions possible by design); mixed ownership between cache/common/user mappings is subtle; global file-access mode is documented thread-unsafe to mutate; fallback order changes behavior.
- **Study notes:** Loading order is policy-driven (`PACKAGES_FIRST`, `FILES_FIRST`, etc.); timezone resources have a special override directory path before normal lookup.

### `sources/gaming/wine/libs/icucommon/udatamem.cpp`
- **Purpose:** Implements `UDataMemory` lifecycle and access helpers.
- **Important symbols/config:** `UDataMemory_init`, `UDatamemory_assign`, `UDataMemory_createNewInstance`, `UDataMemory_normalizeDataPointer`, `udata_close`, `udata_getMemory`, `udata_getLength`, `udata_getRawMemory`.
- **Dependencies:** `ucmndata` `DataHeader`, mapping cleanup (`uprv_unmapFile`), memory utilities.
- **Integration role:** Shared low-level handle object used across data loading/caching.
- **Risks:** Pointer normalization assumes optional prepended alignment object; incorrect input pointer/header yields invalid reads; length often unknown (`-1`).
- **Study notes:** `udata_close` behavior differs for heap-allocated vs stack/global `UDataMemory`.

### `sources/gaming/wine/libs/icucommon/udatamem.h`
- **Purpose:** Definition of `UDataMemory` struct and internal helpers.
- **Important symbols/config:** `vFuncs`, `pHeader`, `toc`, `heapAllocated`, `mapAddr`, `map`, `length`.
- **Dependencies:** `unicode/udata.h`, `ucmndata.h`.
- **Integration role:** Contract between data loader, mapping layer, and callers.
- **Risks:** ABI-sensitive struct; fields encode ownership/unmap semantics and must be kept consistent.
- **Study notes:** `length` is advisory and may be `-1`; unmap is driven by `mapAddr/map`.

### `sources/gaming/wine/libs/icucommon/udataswp.cpp`
- **Purpose:** Implements data byte-order/charset transformation primitives and swapper runtime.
- **Important symbols/config:** `udata_openSwapper*`, `udata_swapDataHeader`, `udata_swapInvStringBlock`, array swap/copy helpers for 16/32/64-bit units.
- **Dependencies:** `UDataSwapper` API, `DataHeader`/`UDataInfo`, invariant-char conversion helpers from putil.
- **Integration role:** Used by tooling/runtime paths that need cross-endian or ASCII/EBCDIC data compatibility.
- **Risks:** Strict input validation; malformed headers fail with unsupported/index errors; alignment assumptions are explicit.
- **Study notes:** Function pointers in `UDataSwapper` are selected at open-time, minimizing branching during swaps.

### `sources/gaming/wine/libs/icucommon/udataswp.h`
- **Purpose:** Public/internal contract for data swapping infrastructure.
- **Important symbols/config:** `UDataSwapper` struct, swap/read/write/comparison callback typedefs, swap APIs, invariant-char conversion declarations, trie swap declarations.
- **Dependencies:** `unicode/utypes.h`, varargs, trie swap units.
- **Integration role:** Shared header for data format transformers and generators.
- **Risks:** API allows preflight (`length=-1`) vs transform mode; implementations must respect that contract exactly.
- **Study notes:** Encodes both platform conversion primitives and higher-level format swap hooks.

### `sources/gaming/wine/libs/icucommon/uelement.h`
- **Purpose:** Common element/key/value token type for `UHashtable`/`UVector`.
- **Important symbols/config:** `union UElement` (`pointer`/`integer`), comparator/assigner typedefs, UnicodeString comparator declarations.
- **Dependencies:** `unicode/utypes.h`.
- **Integration role:** Avoids direct `uhash.h` dependency for vector users while preserving hash token compatibility.
- **Risks:** Union-based pointer/int representation requires careful usage on mixed-width architectures.
- **Study notes:** Passed by value intentionally (pointer-sized token abstraction).

### `sources/gaming/wine/libs/icucommon/uenum.cpp`
- **Purpose:** Generic `UEnumeration` base behavior and default char/UChar bridging.
- **Important symbols/config:** `_getBuffer` baseContext allocator, `uenum_unextDefault`, `uenum_nextDefault`, `uenum_close/count/next/unext/reset`.
- **Dependencies:** `uenumimp.h`, memory utilities, char/UChar conversion helpers.
- **Integration role:** Used by concrete enumerators across ICU (including currency enumeration paths).
- **Risks:** Base buffer realloc failures propagate via `U_MEMORY_ALLOCATION_ERROR`; close semantics rely on correct callback ownership discipline.
- **Study notes:** Defaults enable implementing only one of `next` or `uNext` and auto-converting the other.

### `sources/gaming/wine/libs/icucommon/uenumimp.h`
- **Purpose:** Internal `UEnumeration` vtable and callback type definitions.
- **Important symbols/config:** `UEnumClose/Count/UNext/Next/Reset` typedefs; `struct UEnumeration` layout.
- **Dependencies:** `unicode/uenum.h`.
- **Integration role:** Shared ABI for ICU-internal enumerator implementations.
- **Risks:** Function pointer nullability maps to `U_UNSUPPORTED_ERROR`; mismatched implementations can break API semantics.
- **Study notes:** `baseContext` reserved for core conversion buffer, `context` for implementation-specific state.

### `sources/gaming/wine/libs/icucommon/uhash.cpp`
- **Purpose:** ICU hashtable implementation (open addressing + double hashing) with pointer/int key/value support.
- **Important symbols/config:** prime table `PRIMES[]`, resize policies/watermarks, sentinel hashcodes (`HASH_EMPTY`, `HASH_DELETED`), `_uhash_find/_put/_remove/_rehash`.
- **Dependencies:** `uhash.h`, `ustr_imp` hash helpers, memory/assert utilities.
- **Integration role:** Core container used broadly (currency caches, data caches, many internal maps).
- **Risks:** Not inherently thread-safe; table must never fill completely (guarded but can fail under memory pressure); deleter callbacks must match stored ownership.
- **Study notes:** `NULL` pointer values are treated as remove; special `AllowZero` variants exist for integer-value maps where `0` is meaningful.

