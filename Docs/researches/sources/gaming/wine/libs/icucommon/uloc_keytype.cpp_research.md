# Research: sources/gaming/wine/libs/icucommon/uloc_keytype.cpp

Source group: `group-020078-934e20cdef71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/uhash.h`
- **Purpose:** Public C API and data layout for ICU’s generic hashtable (`void*`/`int32_t` keys & values), including ownership, iteration, and resizing behavior.
- **Important symbols/config:** `UHashtable`, `UHashElement`, `UHashFunction`, `UKeyComparator`, `UValueComparator`, `UHashResizePolicy` (`U_GROW`, `U_GROW_AND_SHRINK`, `U_FIXED`), plus typed APIs (`uhash_puti`, `uhash_iputiAllowZero`, etc.).
- **Dependencies:** `unicode/utypes.h`, `cmemory.h` deleter types, `uelement.h` (`UHashTok`), `unicode/localpointer.h`.
- **Integration role:** Core container used by higher-level ICU internals (for example locale key/type mapping) where C and C++ layers need shared hash behavior.
- **Risks:** Ownership mistakes with deleters can leak or double-free; `NULL`/`0` semantics imply remove-by-default; behavior during mutation while iterating is intentionally limited.
- **Study notes:** Pair with hashtable implementation source to verify probing strategy, tombstone handling, and resize thresholds referenced by `highWaterMark/lowWaterMark`.

## `sources/gaming/wine/libs/icucommon/uhash_us.cpp`
- **Purpose:** Provides one C API deleter bridge for C++ `Hashtable` objects.
- **Important symbols/config:** `uhash_deleteHashtable(void*)` casts and `delete`s `Hashtable*`.
- **Dependencies:** `hash.h` (C++ class), ICU export macros.
- **Integration role:** Lets C-style containers own/delete C++ hashtable instances safely via function pointer deleters.
- **Risks:** Type/allocator mismatch if non-`Hashtable*` is passed; relies on ABI consistency for `delete`.
- **Study notes:** Trace call sites that register this deleter to confirm object provenance.

## `sources/gaming/wine/libs/icucommon/uidna.cpp`
- **Purpose:** Legacy IDNA2003-style label/domain conversion between Unicode and ASCII (Punycode + Nameprep).
- **Important symbols/config:** `ACE_PREFIX` (`xn--`), max lengths (`63` label / `255` domain), `_internal_toASCII`, `_internal_toUnicode`, public APIs `uidna_toASCII`, `uidna_toUnicode`, `uidna_IDNToASCII`, `uidna_IDNToUnicode`, `uidna_compare`.
- **Dependencies:** `uidna.h`, `usprep.h` (`USPREP_RFC3491_NAMEPREP`), `punycode.h`, `ustring`, ICU memory/error utilities.
- **Integration role:** Compatibility layer for older IDN workflows and APIs expecting RFC3490/3491 behavior.
- **Risks:** Standards-age mismatch (IDNA2003 behavior), subtle “ToUnicode never fails” masking, fixed-size stack buffers with realloc fallback, strict ASCII/STD3 checks can diverge from modern UTS46 expectations.
- **Study notes:** Compare behavior against newer ICU IDNA APIs (`UIDNA` object APIs) before using in modern security-sensitive domain handling.

## `sources/gaming/wine/libs/icucommon/uinit.cpp`
- **Purpose:** Process-wide ICU one-time initialization entrypoint.
- **Important symbols/config:** `gICUInitOnce`, `initData(UErrorCode&)`, `u_init(UErrorCode*)`, cleanup callback `uinit_cleanup`.
- **Dependencies:** plugin init (`icuplug`), converter I/O init (`ucnv_io_countKnownConverters`), cleanup registry (`ucln_cmn`), one-time mutex init (`umtx_initOnce`), tracing.
- **Integration role:** Central startup hook used implicitly/explicitly so ICU subsystems and cleanup registration are ready.
- **Risks:** Partial init is status-driven; feature macros (`UCONFIG_*`) change side effects across builds.
- **Study notes:** Follow into `uclean`/cleanup chain to understand lifecycle and reset behavior.

## `sources/gaming/wine/libs/icucommon/uinvchar.cpp`
- **Purpose:** Invariant-character infrastructure for ASCII/EBCDIC portability, conversion, validation, and data-swap helpers.
- **Important symbols/config:** lookup tables (`asciiFromEbcdic`, `ebcdicFromAscii`, lowercase variant), invariant bitset `invariantChars`, macros `UCHAR_IS_INVARIANT`, conversion/check APIs (`u_charsToUChars`, `uprv_isInvariantString`, swap fns).
- **Dependencies:** `udataswp.h` (swap/error reporting), `ustring`, `cstring`, `cmemory`, asserts.
- **Integration role:** Ensures ICU data/tooling can validate and transform invariant strings across charset families.
- **Risks:** Non-invariant chars may map to `0`; some protections are assert-only; EBCDIC edge behavior is table-dependent and easy to regress.
- **Study notes:** Review with `udataswp` callers; note diagnostic string formatting typo risk in one error message path.

## `sources/gaming/wine/libs/icucommon/uinvchar.h`
- **Purpose:** Public/internal declarations and charset-family macros for invariant-char operations.
- **Important symbols/config:** `uprv_isInvariantString/UString`, ordinal macros (`U_UPPER_ORDINAL`), C++ helpers `uprv_upperOrdinal/lowerOrdinal`, `uprv_isAtSign`, ASCII-order compare macros/functions.
- **Dependencies:** `utypes.h`, optional C++ `unistr.h`, ICU string helpers.
- **Integration role:** Shared header contract for invariant-safe parsing/comparison logic used in multiple ICU internals.
- **Risks:** Macro behavior differs by charset family; callers must validate ordinal return ranges.
- **Study notes:** Prefer C++ validated helpers over raw ordinal macros in new code.

## `sources/gaming/wine/libs/icucommon/uiter.cpp`
- **Purpose:** Implements `UCharIterator` adapters for multiple backing sources (UTF-16 strings, UTF-16BE bytes, UTF-8, `CharacterIterator`, `Replaceable`) plus helper code-point iteration.
- **Important symbols/config:** iterator vtables (`noopIterator`, `stringIterator`, `utf16BEIterator`, `utf8Iterator`, wrappers), setup APIs (`uiter_setString`, `uiter_setUTF8`, etc.), state APIs (`uiter_getState/setState`), `uiter_current32/next32/previous32`.
- **Dependencies:** ICU UTF macros (`utf8.h`, `utf16.h`), `chariter.h`, `rep.h`, `ustring`.
- **Integration role:** Critical abstraction layer letting C APIs consume heterogeneous text sources uniformly.
- **Risks:** UTF-8 iterator state is complex (unknown index mode, surrogate split state via `reservedField`); invalid UTF-8 normalization to U+FFFD can hide input corruption.
- **Study notes:** Add/inspect tests around `setState`, supplementary boundaries, and odd-aligned UTF-16BE.

## `sources/gaming/wine/libs/icucommon/ulayout_props.h`
- **Purpose:** Defines binary data format constants/indexes for layout properties data (`ulayout`).
- **Important symbols/config:** `ULAYOUT_DATA_NAME/TYPE`, format magic bytes (`"Layo"`), indexes enum (`ULAYOUT_IX_*`), max value shifts (`INPC/INSC/VO`).
- **Dependencies:** `unicode/utypes.h` only.
- **Integration role:** Contract between generated binary data and runtime loader/parsers for layout property tries.
- **Risks:** Any mismatch between enum offsets/count and data generator/reader breaks deserialization.
- **Study notes:** Validate against the corresponding reader implementation and data build scripts.

## `sources/gaming/wine/libs/icucommon/ulist.cpp`
- **Purpose:** Small doubly-linked list utility with optional per-node owned-data free, plus `UEnumeration` adapter helpers.
- **Important symbols/config:** `UList`, `UListNode`, `forceDelete`, operations (`ulist_addItemEndList`, `ulist_removeString`, `ulist_getNext`, etc.), keyword iterator bridge functions.
- **Dependencies:** `cmemory`, `cstring`, `uenumimp`.
- **Integration role:** Lightweight container used by ICU components that expose enumerations over collected strings/items.
- **Risks:** Ownership flag misuse can free foreign pointers; not thread-safe; API returns `-1` for null-list size (caller must handle).
- **Study notes:** Verify iterator reset (`ulist_resetList`) usage before enumeration to avoid empty reads.

## `sources/gaming/wine/libs/icucommon/ulist.h`
- **Purpose:** C API declarations for the internal `UList` utility and its `UEnumeration` bridge.
- **Important symbols/config:** constructor/destructor, add/remove/contains/iteration primitives, keyword-iterator callbacks.
- **Dependencies:** `unicode/utypes.h`, `unicode/uenum.h`.
- **Integration role:** Header contract for modules that construct list-backed enumerations.
- **Risks:** `void*` payloads are untyped; ownership policy entirely caller-driven via `forceDelete`.
- **Study notes:** Keep lifecycle clear: create → add → reset → iterate → delete/close iterator.

## `sources/gaming/wine/libs/icucommon/uloc.cpp`
- **Purpose:** Main ICU C locale ID engine: parsing, canonicalization, keyword handling, ISO code mapping tables, LCID conversion, default locale access.
- **Important symbols/config:** large static tables (`LANGUAGES`, `COUNTRIES`, `_3`, deprecated/replacement maps), `_canonicalize`, `ulocimp_getLanguage/Script/Country`, keyword APIs (`uloc_getKeywordValue`, `uloc_setKeywordValue`, `uloc_openKeywords`), and public locale APIs (`uloc_getName`, `uloc_canonicalize`, etc.).
- **Dependencies:** many ICU internals (`ulocimp`, `bytesink`, `locmap`, `uarrsort`, `uenumimp`, `putilimp`, `charstr`, mutex/util layers).
- **Integration role:** Foundational locale identifier logic used broadly across formatting, resources, and locale-option plumbing.
- **Risks:** High complexity and many legacy edge cases (POSIX forms, deprecated tags, BCP47 conversions, keyword normalization); table drift vs CLDR/standards is a long-term maintenance hazard.
- **Study notes:** Focus first on `_canonicalize` option flags and keyword parsing/sorting rules, then map modern BCP47 flow through `uloc_forLanguageTag`/conversion helpers.

## `sources/gaming/wine/libs/icucommon/uloc_keytype.cpp`
- **Purpose:** Builds lazy, resource-driven mappings between legacy locale keyword/type IDs and BCP47 Unicode extension key/types.
- **Important symbols/config:** globals `gLocExtKeyMap`, `gLocExtKeyMapInitOnce`; structs `LocExtKeyData`, `LocExtType`; special type flags (`CODEPOINTS`, `REORDER_CODE`, `RG_KEY_VALUE`); conversion APIs `ulocimp_toBcpKey/Type`, `ulocimp_toLegacyKey/Type`.
- **Dependencies:** `uhash`, `uresimp` resource bundles (`keyTypeData`), `umutex` init-once, cleanup registry, memory pools, invariant compare helpers.
- **Integration role:** Backend for public `uloc_toUnicodeLocaleKey/Type` and reverse conversions in locale APIs.
- **Risks:** Initialization/data loading failures disable conversions; alias/timezone normalization (`:`↔`/`) is subtle; global mutable state requires strict cleanup ordering.
- **Study notes:** Inspect `keyTypeData` resources and alias sections to understand observed mappings and special-type pass-through behavior.

