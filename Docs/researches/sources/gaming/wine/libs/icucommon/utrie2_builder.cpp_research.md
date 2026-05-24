# Research: sources/gaming/wine/libs/icucommon/utrie2_builder.cpp

Source group: `group-020086-08685c16dff8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/utrie2.cpp`
- **Purpose:** Runtime-side `UTrie2` implementation: lookup, UTF-8 helper indexing, open/close/serialize, and value-range enumeration for frozen and mutable tries.
- **Important symbols/config:** `get32()`, `utrie2_get32()`, `utrie2_openFromSerialized()`, `utrie2_openDummy()`, `utrie2_serialize()`, `enumEitherTrie()`, `utrie2_enumForLeadSurrogate()`.
- **Dependencies:** `utrie2.h` public macros/types, `utrie2_impl.h` serialized header/signature constants, ICU UTF helpers (`utf8_nextCharSafeBody`, `U16/U8 macros`), ICU memory wrappers.
- **Integration role:** Core read path used by many ICU properties/tables; bridges mutable builder representation (`newTrie`) and frozen serialized representation.
- **Risks:** Fast macros assume frozen trie; invalid alignment/length/signature handling is strict; surrogate handling differs for lead code unit vs code point; out-of-range returns `errorValue`.
- **Study notes:** Trace lookup path split by storage width (`data16`/`data32`) and `highStart` shortcut; enumerate logic has block-level dedup optimizations worth understanding before modifying.

## `sources/gaming/wine/libs/icucommon/utrie2.h`
- **Purpose:** Public/internal API contract for `UTrie2` creation, mutation, freezing, lookup, serialization, and UTF-8/UTF-16 optimized macros.
- **Important symbols/config:** `UTrie2`, `UTrie2ValueBits`, `UTRIE2_GET*` and `_UTRIE2_*` macro families, constants (`SHIFT_*`, block sizes, offsets), callback typedefs for enumeration.
- **Dependencies:** ICU base types/macros, `putilimp.h`, UTF headers; internal builder/runtime share same constants.
- **Integration role:** Single source of truth for trie layout assumptions across runtime (`utrie2.cpp`), builder (`utrie2_builder.cpp`), and data-swapping code.
- **Risks:** Heavy macro API can be misused (especially on unfrozen tries); constant changes can silently break builder/runtime compatibility.
- **Study notes:** Read constant block carefully first; many algorithms in cpp files are direct consequences of these offsets and shifts.

## `sources/gaming/wine/libs/icucommon/utrie2_builder.cpp`
- **Purpose:** Mutable trie construction, range setting, compaction, freeze-to-serialized conversion, cloning/thawing, and v1 `UTrie` conversion.
- **Important symbols/config:** `utrie2_open()`, `utrie2_set32()`, `utrie2_setRange32()`, `compactData()`, `compactIndex2()`, `compactTrie()`, `utrie2_freeze()`, `findHighStart()`.
- **Dependencies:** `utrie2.h`/`utrie2_impl.h`; optional `UCPTRIE_DEBUG` cross-check path; legacy `utrie.h` for conversion.
- **Integration role:** Authoritative write path; produces frozen structure consumed by runtime fast macros and serialization APIs.
- **Risks:** Complex reference-count/free-list management for data blocks; compaction overlap logic is subtle; limit checks (`UTRIE2_MAX_*`) gate serializability.
- **Study notes:** Start with allocation/reference-count flow (`getDataBlock`/`setIndex2Entry`), then compaction phases, then freeze layout writing.

## `sources/gaming/wine/libs/icucommon/utrie2_impl.h`
- **Purpose:** Shared internal definitions for runtime/builder: serialized header format, signatures, build-time structure sizes, and `UNewTrie2`.
- **Important symbols/config:** `UTRIE2_SIG`, `UTRIE2_OE_SIG`, `UTrie2Header`, `UTRIE2_OPTIONS_VALUE_BITS_MASK`, `UNewTrie2` fields, `UNEWTRIE2_*` sizing constants.
- **Dependencies:** `utrie2.h`, optional debug mutable CP trie.
- **Integration role:** ABI bridge for data files and in-memory builder; used by swapper and serializer/deserializer.
- **Risks:** Any struct/layout change is binary-compat sensitive; map array dual-use (refcounts vs remap table) is easy to misuse.
- **Study notes:** Keep this header synchronized mentally with `utrie2_freeze()` and `utrie2_openFromSerialized()` field semantics.

## `sources/gaming/wine/libs/icucommon/utrie_swap.cpp`
- **Purpose:** Endianness/data swapping for serialized trie generations (`UTrie` v1, `UTrie2` v2, `UCPTrie` v3), plus auto-detect dispatcher.
- **Important symbols/config:** `utrie_swap()`, `utrie2_swap()`, `ucptrie_swap()`, `utrie_swapAnyVersion()`, internal `getVersion()`.
- **Dependencies:** `udataswp.h` swap callbacks, trie headers/constants from `utrie.h`, `utrie2_impl.h`, `ucptrie_impl.h`.
- **Integration role:** Data packaging/runtime loading path for cross-endian ICU data portability.
- **Risks:** Validation must match each format spec exactly; wrong size computation can over/under-read; signature detection depends on alignment and minimum length.
- **Study notes:** Compare each swap function’s header validation and size math; v2/v3 parse options bitfields differently.

## `sources/gaming/wine/libs/icucommon/uts46.cpp`
- **Purpose:** Full UTS #46 / IDNA processing implementation (ASCII/Unicode label and domain conversions, UTF-8 and UTF-16 paths, validation/context/BiDi checks).
- **Important symbols/config:** `UTS46` class, `process()`/`processUTF8()`/`processUnicode()`, `processLabel()`, `mapDevChars()`, `markBadACELabel()`, `checkLabelBiDi()`, `isLabelOkContextJ()`, `checkLabelContextO()`, `asciiData[]`.
- **Dependencies:** ICU `IDNA`, `Normalizer2` (`uts46` data), script/bidi APIs, punycode helpers, UTF macros, C API wrappers (`uidna_*`).
- **Integration role:** Core IDNA engine exposed through ICU C/C++ APIs; used wherever domain-name canonicalization/validation is required.
- **Risks:** Security-sensitive normalization and validation rules; tricky transitional vs nontransitional mapping flags; severe error handling and replacement logic must remain exact.
- **Study notes:** Follow pipeline order: ASCII fastpath → normalization/mapping → per-label checks → punycode encode/decode/roundtrip constraints → final BiDi/domain-length checks.

## `sources/gaming/wine/libs/icucommon/utypeinfo.h`
- **Purpose:** Compatibility wrapper around `<typeinfo>` for problematic toolchains (notably MSVC with exceptions disabled).
- **Important symbols/config:** conditional `<exception>` include and `using std::exception`; glibc++ forward declaration workaround.
- **Dependencies:** compiler macros `_MSC_VER`, `_HAS_EXCEPTIONS`, `__GLIBCXX__`.
- **Integration role:** Included where `typeid` is needed without triggering platform-specific compile failures.
- **Risks:** Narrowly targeted workaround; build-config specific behavior can regress with compiler updates.
- **Study notes:** Small but important for portability; keep include ordering and guards intact.

## `sources/gaming/wine/libs/icucommon/utypes.cpp`
- **Purpose:** Maps `UErrorCode` enum values to stable string names via `u_errorName()`.
- **Important symbols/config:** static name tables (`_uErrorName`, `_uTransErrorName`, etc.), range checks by enum intervals.
- **Dependencies:** `unicode/utypes.h` error code constants/ranges.
- **Integration role:** Diagnostic/logging support across ICU; many callers rely on readable error names.
- **Risks:** Table/range drift if enums change without updating arrays; returns fallback `"[BOGUS UErrorCode]"` for unknown values.
- **Study notes:** Validate array lengths against enum limit deltas during upgrades.

## `sources/gaming/wine/libs/icucommon/uvector.cpp`
- **Purpose:** `UVector` implementation (`UElement`-backed dynamic container for pointers/ints) with optional ownership semantics and sorting helpers.
- **Important symbols/config:** constructors with deleter/comparer, `addElement` vs `adoptElement`, `ensureCapacity()`, `sortedInsert()`, `sort()/sorti()/sortWithUComparator()`, `orphanElementAt()`.
- **Dependencies:** `uvector.h`, `cmemory`, `uarrsort`, `uelement`.
- **Integration role:** Widely used ICU internal utility container for legacy Java-like patterns and mixed pointer/int storage.
- **Risks:** Pointer/int mixing relies on conventions/asserts; deleter behavior affects ownership transfer and failure paths; linear operations can be costly.
- **Study notes:** Ownership model is central: adopt paths delete on insertion failure, `orphan` transfers ownership out cleanly.

## `sources/gaming/wine/libs/icucommon/uvector.h`
- **Purpose:** API definition for `UVector` and `UStack` wrappers.
- **Important symbols/config:** deleter/comparer-driven semantics, Java-style vector methods, stack convenience APIs, RTTI hooks, deleted copy/assign.
- **Dependencies:** ICU base/object/sort/element headers.
- **Integration role:** Contract consumed by many ICU internals requiring lightweight containers without STL.
- **Risks:** API allows both pointer and int storage; misuse can be subtle; many methods intentionally soft-fail on bounds errors.
- **Study notes:** Read comments on ownership and error handling; they explain non-obvious call-site patterns.

## `sources/gaming/wine/libs/icucommon/uvectr32.cpp`
- **Purpose:** `UVector32` implementation: int32-only dynamic vector/stack-like helpers with optional max capacity.
- **Important symbols/config:** `_init()`, `expandCapacity()`, `setMaxCapacity()`, `sortedInsert()`, `reserveBlock()/popFrame()` support in header.
- **Dependencies:** `uvectr32.h`, ICU memory/util helpers.
- **Integration role:** Performance/simple alternative to `UVector` when only integers are needed.
- **Risks:** Some methods tolerate out-of-range softly; `removeElementAt()` only checks `index>=0` (no upper-bound guard) and relies on caller discipline.
- **Study notes:** Capacity growth and overflow checks are careful; max-capacity behavior may silently cap growth.

## `sources/gaming/wine/libs/icucommon/uvectr32.h`
- **Purpose:** Declaration and inline-heavy API for int32 vector with stack operations.
- **Important symbols/config:** `ensureCapacity()` inline fastpath, `setMaxCapacity()`, stack-style `push/popi/reserveBlock/popFrame`.
- **Dependencies:** ICU base/object/assert/hash headers.
- **Integration role:** Internal container contract for integer-heavy algorithms.
- **Risks:** Bounds behavior is permissive (returns `0` for invalid index in `elementAti`); callers must handle ambiguity between valid `0` and failure.
- **Study notes:** Compare with `UVector` for ownership differences: no deleter/comparer complexity here.

## `sources/gaming/wine/libs/icucommon/uvectr64.cpp`
- **Purpose:** `UVector64` implementation, analogous to `UVector32` but for `int64_t`.
- **Important symbols/config:** `_init()`, `expandCapacity()`, `setMaxCapacity()`, `setSize()`, basic insertion/remove-all, `operator==`.
- **Dependencies:** `uvectr64.h`, ICU memory/util helpers.
- **Integration role:** 64-bit integer storage utility where `UVector32` is insufficient.
- **Risks:** Reduced feature set vs `UVector32`; same soft error semantics; equality operator is non-`const` (API quirk).
- **Study notes:** Useful when algorithms need wide counters/offsets but still want ICU-style container behavior.

## `sources/gaming/wine/libs/icucommon/uvectr64.h`
- **Purpose:** API and inlines for `UVector64`, a minimal subset container plus stack-like operations.
- **Important symbols/config:** inline `addElement`, `elementAti`, `ensureCapacity`, `push/popi`, `reserveBlock/popFrame`; deleted copy operations.
- **Dependencies:** ICU base/object/assert/hash headers.
- **Integration role:** Header-level contract for 64-bit vector use in ICU internals.
- **Risks:** Sparse API can encourage direct buffer use (`getBuffer()`), increasing caller responsibility; permissive error returns can hide bugs.
- **Study notes:** Treat as low-level utility; call-site invariants matter more than container safeguards.

