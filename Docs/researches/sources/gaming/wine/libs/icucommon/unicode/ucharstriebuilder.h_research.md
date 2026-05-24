# Research: sources/gaming/wine/libs/icucommon/unicode/ucharstriebuilder.h

Source group: `group-020091-95aa0767ff1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/unicode/uchar.h`

- **Purpose:** Core ICU C API header for Unicode character properties, classification, naming, numeric conversion, case mapping, and related metadata lookup.
- **Important symbols/configuration:**  
  `U_UNICODE_VERSION` (compile-time default, with warning to use `u_getUnicodeVersion()` for runtime truth), code point bounds (`UCHAR_MIN_VALUE`, `UCHAR_MAX_VALUE`), massive `UProperty` enum partitioned by ranges (`UCHAR_BINARY_START`, `UCHAR_INT_START`, etc.), and many property/value enums (`UCharCategory`, `UCharDirection`, `UBlockCode`, break classes, joining classes, etc.).  
  API surface includes generic property access (`u_hasBinaryProperty`, `u_getIntPropertyValue`, `u_getIntPropertyMap`, `u_getBinaryPropertySet`) plus compatibility helpers (`u_isalpha`, `u_isspace`, `u_tolower`, etc.).
- **Dependencies:** `unicode/utypes.h`, `unicode/stringoptions.h`, `unicode/ucpmap.h`; forward-declares `USet`; conditional behavior via macros like `U_HIDE_DEPRECATED_API` and `UCONFIG_NO_NORMALIZATION`.
- **Integration role:** Foundational contract used by higher ICU text APIs and consumers (e.g., tokenization, identifier validation, bidi handling, normalization workflows, property-name parsing, UnicodeSet/property-map based engines).
- **Risks:**  
  Deprecated `*_COUNT`/`*_LIMIT` constants are explicitly unstable over time.  
  Multiple similar whitespace/alpha APIs have intentionally different semantics (Unicode vs Java vs POSIX migration behavior), which can cause subtle bugs.  
  Some APIs rely on runtime data version, so compile-time assumptions can drift.
- **Study notes:** Treat this as taxonomy + query API: understand property families and enum ranges first, then generic query calls, then legacy convenience functions. Prefer property-driven APIs over POSIX-style wrappers for correctness.

---

## `sources/gaming/wine/libs/icucommon/unicode/ucharstrie.h`

- **Purpose:** C++ read/traversal API for a compact `char16_t`-serialized trie mapping UTF-16 unit sequences to non-negative integer values.
- **Important symbols/configuration:**  
  `UCharsTrie` stateful traversal (`first`, `next`, `nextForCodePoint`, `current`, `getValue`), resumable state (`State`, `getState64`/`resetToState64`), branching/int encoding internals (`kMinLinearMatch`, `kValueIsFinal`, delta/value encoding thresholds), and nested `Iterator` for full enumeration.
- **Dependencies:** `utypes.h`, `unistr.h`, `uobject.h`, `ustringtrie.h`; forward declarations for `Appendable`, `UCharsTrieBuilder`, `UVector32`; compiled only with `U_SHOW_CPLUSPLUS_API`.
- **Integration role:** Runtime lookup engine paired with `UCharsTrieBuilder`; used where fast incremental prefix matching on UTF-16 data is needed (dictionary-like lookup, token/state machines, compact table-driven logic).
- **Risks:**  
  Public constructor aliases external serialized buffer (lifetime/immutability must be guaranteed by caller).  
  State restoration assumes same underlying trie; misuse can corrupt traversal logic.  
  Iterator truncation may emit value `-1` indistinguishable from real `-1` per docs.
- **Study notes:** Read as a compact VM over serialized nodes. Focus on node types (branch/linear/final value), then state machine transitions, then iterator backtracking stack behavior.

---

## `sources/gaming/wine/libs/icucommon/unicode/ucharstriebuilder.h`

- **Purpose:** C++ builder that constructs serialized `UCharsTrie` data from unique `(UnicodeString, int32)` pairs.
- **Important symbols/configuration:**  
  `UCharsTrieBuilder::add`, `build`, `buildUnicodeString`, `clear`; overrides from `StringTrieBuilder` for element access and node writing; internal storage (`strings`, `elements`, `uchars`) and reverse-growth serialization buffer strategy.
- **Dependencies:** `utypes.h`, `stringtriebuilder.h`, `ucharstrie.h`, `unistr.h`; gated by `U_SHOW_CPLUSPLUS_API`.
- **Integration role:** Authoring/serialization side of the trie system; produces either owned runtime trie objects or raw serialized UTF-16 trie blobs for embedding/reuse.
- **Risks:**  
  Input keys must be unique; duplicate handling is error-path dependent via `UErrorCode`.  
  Ownership semantics differ between `build()` and `buildUnicodeString()` and can surprise callers if buffer lifetime assumptions are wrong.  
  No copying/assignment support, so misuse in container patterns requires care.
- **Study notes:** Understand builder lifecycle (`add*` → `build*` → optional `clear`) and ownership transfer rules first; then inspect write-path methods for encoding compatibility with `UCharsTrie` reader constants.

---

## `sources/gaming/wine/libs/icucommon/unicode/uchriter.h`

- **Purpose:** C++ concrete `CharacterIterator` over aliased `char16_t` buffers, supporting both code-unit and code-point navigation.
- **Important symbols/configuration:**  
  `UCharCharacterIterator` constructors with range/position variants; navigation API families (`first/last/current/next/previous` and `*32` code-point variants); mutation helpers (`setIndex`, `setIndex32`, `move`, `move32`, `setText`).
- **Dependencies:** `utypes.h`, `chariter.h`; enabled only under `U_SHOW_CPLUSPLUS_API`.
- **Integration role:** Adapter layer for ICU components expecting `CharacterIterator` polymorphism while operating over raw UTF-16 arrays.
- **Risks:**  
  Constructors document undefined behavior for invalid ranges/positions (no defensive guarantees in API contract).  
  Buffer is aliased, not owned; caller must preserve backing memory lifetime.  
  Mixed code-unit/code-point movement can introduce off-by-one or surrogate-boundary bugs if misused.
- **Study notes:** Choose one traversal model per algorithm (`char16_t` units vs code points) and stay consistent; `*PostInc`/`hasNext` patterns are intended for efficient forward scans.

---

## `sources/gaming/wine/libs/icucommon/unicode/uclean.h`

- **Purpose:** ICU process-level initialization and teardown API, including optional system hooks for custom memory behavior (and deprecated mutex/atomic hooks).
- **Important symbols/configuration:**  
  `u_init(UErrorCode*)`, `u_cleanup()`, memory hook typedefs (`UMemAllocFn`, `UMemReallocFn`, `UMemFreeFn`) and `u_setMemoryFunctions(...)`; many sections conditional on `U_HIDE_SYSTEM_API` / `U_HIDE_DEPRECATED_API`.
- **Dependencies:** `utypes.h` plus ICU calling/export macros.
- **Integration role:** Operational boundary for embedding ICU in host runtimes that need explicit startup checks, deterministic leak-tool cleanliness, or allocator substitution.
- **Risks:**  
  `u_cleanup()` is not thread-safe and invalidates open ICU objects; incorrect timing can cause undefined behavior.  
  Custom memory/mutex setup is only valid in early unused state (before ICU use/init).  
  Deprecated mutex/atomic override APIs are no longer supported and return unsupported errors.
- **Study notes:** Prefer default lazy ICU init unless process constraints require explicit control; if using cleanup, enforce strict global shutdown ordering and zero live ICU handles.

