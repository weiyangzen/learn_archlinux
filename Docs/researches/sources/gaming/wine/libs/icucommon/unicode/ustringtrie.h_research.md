# Research: sources/gaming/wine/libs/icucommon/unicode/ustringtrie.h

Source group: `group-020096-60ee7494c07e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icucommon/unicode/usetiter.h`
- **Purpose:** C++ iterator wrapper over `UnicodeSet`, supporting iteration by single code point (`next()`), by disjoint ranges (`nextRange()`), and then by multichar strings.
- **Important symbols/configuration:** `UnicodeSetIterator`, sentinel `IS_STRING=-1`, state fields (`codepoint`, `codepointEnd`, `string`), `skipToStrings()`, `reset()`, `loadRange()`, `U_SHOW_CPLUSPLUS_API` gate.
- **Dependencies:** `utypes.h`, `uobject.h`, `unistr.h`; forward deps on `UnicodeSet`/`UnicodeString`.
- **Integration role:** Bridge for consumers that need uniform traversal of mixed set contents (scalar code points + string elements) from ICU set data structures.
- **Risks:** Undefined behavior if mixing `next()` and `nextRange()` without `reset()`, lifetime coupling to source `UnicodeSet`, transient ownership of returned string references, exposed mutable iteration state can be misused.
- **Study notes:** Track the state machine: ranges first, then strings; `isString()` is strictly `codepoint < 0`; `skipToStrings()` rewires internal range indices.

---

### FILE: `sources/gaming/wine/libs/icucommon/unicode/ushape.h`
- **Purpose:** C API for Arabic text shaping/deshaping and digit transformations for legacy/plain-text workflows (`u_shapeArabic`).
- **Important symbols/configuration:** Large flag bitfield family: length/LamAlef (`U_SHAPE_LENGTH_*`, `U_SHAPE_LAMALEF_*`), direction (`U_SHAPE_TEXT_DIRECTION_*`), letters (`U_SHAPE_LETTERS_*`), digits (`U_SHAPE_DIGITS_*`, `U_SHAPE_DIGIT_TYPE_*`), Tashkeel/Seen/YehHamza/Tail options and masks.
- **Dependencies:** `utypes.h`; error signaling via `UErrorCode` and constants like `U_NO_SPACE_AVAILABLE`.
- **Integration role:** Policy surface for protocol/rendering conversion layers that must map between abstract Arabic Unicode text and presentation/legacy forms.
- **Risks:** Flag combinations are dense and easy to misconfigure; fixed-length modes can fail with space-allocation constraints; logical vs visual direction alters behavior materially; shaping is not equivalent to modern glyph shaping engines.
- **Study notes:** Treat options as orthogonal bit ranges via masks; first learn `LENGTH_MASK`, `LETTERS_MASK`, `DIGITS_MASK`, then advanced 4.2+ options (`SEEN`, `YEHHAMZA`, `TASHKEEL`, relative spaces).

---

### FILE: `sources/gaming/wine/libs/icucommon/unicode/usprep.h`
- **Purpose:** StringPrep API (RFC 3454 family) for network/protocol string normalization pipelines (map, normalize, prohibit, bidi checks).
- **Important symbols/configuration:** `UStringPrepProfile`, `UStringPrepProfileType` enum (Nameprep, SASLprep, LDAP, XMPP, etc.), `USPREP_DEFAULT`, `USPREP_ALLOW_UNASSIGNED`, open/close/prepare functions.
- **Dependencies:** `utypes.h`, `parseerr.h`; build gating via `!UCONFIG_NO_IDNA`; optional C++ local pointer helper under `U_SHOW_CPLUSPLUS_API`.
- **Integration role:** Pluggable profile-based preparation before identity/auth/protocol comparisons; central for legacy IDNA/stringprep-era behavior.
- **Risks:** Standards age mismatch (StringPrep tied to Unicode 3.2-era model); profile selection errors cause interoperability bugs; unassigned-code-point option changes acceptance surface.
- **Study notes:** Trace lifecycle: `usprep_open*()` -> `usprep_prepare()` -> `usprep_close()`; inspect profile type mapping to RFC expectations in callers.

---

### FILE: `sources/gaming/wine/libs/icucommon/unicode/ustring.h`
- **Purpose:** Core ICU C API for UTF-16 (`UChar`) string operations: length/search/compare/case-map/tokenize/encoding conversions.
- **Important symbols/configuration:** Massive function surface (`u_str*`, `u_mem*`, `u_strTo*`, `u_strFrom*`), macros `U_STRING_DECL`/`U_STRING_INIT`, conversion gates via `!UCONFIG_NO_CONVERSION`, titlecasing gate `!UCONFIG_NO_BREAK_ITERATION`.
- **Dependencies:** `utypes.h`, `putil.h`, `uiter.h`; optional `UBreakIterator` typedef shim; many routines depend on broader ICU case mapping/conversion internals.
- **Integration role:** Foundation API used pervasively by higher-level ICU and embedding projects for UTF-16-safe string manipulation and transcoding.
- **Risks:** Mixed semantics (code unit vs code point order), null-termination vs explicit length pitfalls (`-1` conventions), buffer preflight/overflow handling complexity, lenient conversion APIs can produce malformed/spoof-prone outputs.
- **Study notes:** Group APIs by domain when reading: search/compare, casing/folding, UTF transcoding, legacy codepage conversion; pay attention to “well-formedness” guarantees and substitution behaviors.

---

### FILE: `sources/gaming/wine/libs/icucommon/unicode/ustringtrie.h`
- **Purpose:** Shared enum/macros for trie traversal result states used by `BytesTrie`/`UCharsTrie` style APIs.
- **Important symbols/configuration:** `UStringTrieResult` (`NO_MATCH`, `NO_VALUE`, `FINAL_VALUE`, `INTERMEDIATE_VALUE`) plus helper macros `USTRINGTRIE_MATCHES`, `USTRINGTRIE_HAS_VALUE`, `USTRINGTRIE_HAS_NEXT`.
- **Dependencies:** `utypes.h`; semantic dependency on trie classes that return these states.
- **Integration role:** Normalizes result interpretation across trie consumers with branch-friendly macros.
- **Risks:** Misreading terminal vs intermediate states can break prefix/value logic; macro bit assumptions rely on enum ordering.
- **Study notes:** Memorize state lattice: match/no-match, has-value, has-next; helpers are designed to evaluate argument once.

---

### FILE: `sources/gaming/wine/libs/icucommon/unicode/utext.h`
- **Purpose:** Abstract text access/edit API that lets ICU operate on non-UTF-16-native backends (UTF-8, `UnicodeString`, `Replaceable`, custom providers).
- **Important symbols/configuration:** `UText`, `UTextFuncs` vtable-like dispatch, open/clone/iterate/extract/replace/copy/freeze APIs, macros `UTEXT_*` and `UTEXT_INITIALIZER`, provider property bits (`UTEXT_PROVIDER_*`).
- **Dependencies:** `utypes.h`, `uchar.h`; optional C++ integrations (`UnicodeString`, `Replaceable`, `CharacterIterator`, local pointers).
- **Integration role:** Key abstraction boundary between ICU services (break iterators, etc.) and storage-specific text providers; enables polymorphic text traversal with native indexing.
- **Risks:** Provider contract complexity (chunk boundaries, mapping funcs, writable semantics), shallow clone + mutation hazards, native-index vs UTF-16-offset confusion, undefined behavior with invalid/uninitialized `UText`.
- **Study notes:** Learn three layers separately: end-user opens, service-side iteration APIs, provider-side function table requirements; internal chunk model is central to performance and correctness.

---

### FILE: `sources/gaming/wine/libs/icucommon/unicode/utf.h`
- **Purpose:** Common Unicode code point classification macros and umbrella include for UTF-8/UTF-16 macro APIs.
- **Important symbols/configuration:** `U_IS_UNICODE_NONCHAR`, `U_IS_UNICODE_CHAR`, `U_IS_BMP`, `U_IS_SUPPLEMENTARY`, surrogate tests; conditional default includes via `U_NO_DEFAULT_INCLUDE_UTF_HEADERS`.
- **Dependencies:** `umachine.h`, and optionally `utf8.h`, `utf16.h`, `utf_old.h`.
- **Integration role:** Lightweight predicate layer shared across ICU macros and callers handling scalar validity/surrogate logic.
- **Risks:** Macro use without understanding scalar-vs-noncharacter distinction; compile-time include policy can hide needed macros if defaults disabled.
- **Study notes:** Distinguish “valid Unicode scalar” checks from generic integer range checks; this header is mostly predicates + include wiring, not iteration primitives.

---

### FILE: `sources/gaming/wine/libs/icucommon/unicode/utf16.h`
- **Purpose:** UTF-16 macro toolkit for code point extraction, iteration, boundary adjustment, and append operations.
- **Important symbols/configuration:** `U16_*` families (`GET`, `NEXT`, `PREV`, `FWD/BACK`, `SET_CP_START/LIMIT`, `APPEND`), safe vs unsafe variants, `_OR_FFFD` error-substituting variants.
- **Dependencies:** `umachine.h`, `utf.h`; uses ICU block-macro conventions.
- **Integration role:** Performance-oriented low-level primitives used by ICU internals/callers that need explicit UTF-16 traversal control.
- **Risks:** Unsafe macros assume well-formed UTF-16 and can misbehave/crash on malformed input; caller must enforce bounds preconditions; macro side-effect hazards on arguments.
- **Study notes:** Safe macros preserve unpaired surrogates (or substitute FFFD variants); pick API based on trust level of input and desired malformed-sequence policy.

---

### FILE: `sources/gaming/wine/libs/icucommon/unicode/utf8.h`
- **Purpose:** UTF-8 macro toolkit and helper function declarations for decoding/encoding/iteration with strict or substitution behavior.
- **Important symbols/configuration:** `U8_*` families (`GET/NEXT/PREV/FWD/BACK/APPEND/SET_CP_*`), validity helpers (`U8_IS_LEAD`, `U8_IS_TRAIL`, lead+trail bit tables), safe helper bodies (`utf8_*SafeBody`), `_OR_FFFD` variants.
- **Dependencies:** `umachine.h`, `utf.h`; relies on internal C helper functions for complex safe-path decoding.
- **Integration role:** Core byte-level Unicode handling substrate for ICU components that work with UTF-8 buffers directly.
- **Risks:** Unsafe macros require well-formed input; negative sentinel/error semantics (`U8_NEXT`) vs substitution semantics (`U8_NEXT_OR_FFFD`) can be mixed incorrectly; boundary assumptions with negative length/NUL-terminated mode.
- **Study notes:** Understand three tiers: pure macro fast path, safe macro + helper function fallback, and explicit replacement-character behavior for tolerant pipelines.

