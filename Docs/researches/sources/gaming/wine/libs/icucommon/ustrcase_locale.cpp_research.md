# Research: sources/gaming/wine/libs/icucommon/ustrcase_locale.cpp

Source group: `group-020084-05b2568cf5b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icucommon/ustrcase.cpp`
- **Purpose:** Core ICU UTF-16 case-mapping and case-insensitive compare implementation (`lower/upper/title/fold`, locale-sensitive variants, edit tracking, overlap-safe mapping, public `u_strCaseCompare` family).
- **Important symbols/config:**
  - Mapping helpers: `appendResult`, `appendUChar`, `appendUnchanged`, `checkOverflowAndEditsError`.
  - Core engines: internal `toLower()`, `toUpper()`, `ustrcase_internalToTitle()`.
  - Locale/script special logic: Dutch IJ (`maybeTitleDutchIJ`), Greek uppercasing state machine (`GreekUpper::toUpper`, `data0370`, `data1F00`).
  - Options and flags: `U_OMIT_UNCHANGED_TEXT`, `U_TITLECASE_*`, fold options, `U_EDITS_NO_RESET`, code-point-order compare flag.
  - Conditional build: titlecasing path behind `#if !UCONFIG_NO_BREAK_ITERATION`.
- **Dependencies:** `ucase` trie/data APIs, UTF-16 macros, `BreakIterator`, `Edits`, `u_terminateUChars`, low-level ICU memory/string helpers.
- **Integration role:** Central adapter between public C/C++ case APIs (`u_strTo*`, `CaseMap::*`, compare APIs) and Unicode property/casing tables; also provides overlap-safe mapping wrappers.
- **Risks / edge cases:**
  - Very branch-heavy logic around surrogates/context rules; regressions likely if “fast path” edits diverge from slow path.
  - Manual length/index arithmetic with overflow sentinels (`-1` return) requires strict call-site handling.
  - `_cmpFold()` stack/rewind logic is delicate; one asymmetric rollback line in snippet (`--m2` in second surrogate-trail branch) is worth auditing.
  - Large hardcoded Greek tables increase maintenance/update risk vs data-driven generation.
- **Study notes:** Read in layers: (1) append/error helpers, (2) lower/upper fast vs slow path, (3) title casing with break iterator, (4) Greek special machine, (5) `_cmpFold` compare mechanics.

### FILE: `sources/gaming/wine/libs/icucommon/ustrcase_locale.cpp`
- **Purpose:** Locale-sensitive wrappers that resolve default locale (`uloc_getDefault`) and route to core case mappers.
- **Important symbols/config:** `ustrcase_getCaseLocale()`, public `u_strToLower/u_strToUpper`, C++ `CaseMap::toLower/toUpper`.
- **Dependencies:** `uloc`, `ucase_getCaseLocale`, mapper entry points from `ustrcase.cpp`.
- **Integration role:** Breaks dependency cycles by isolating APIs that need default-locale lookup.
- **Risks:** Locale string resolution must stay consistent with core case-locale enums; behavior difference when locale is `NULL` vs empty string is intentional and easy to misread.
- **Study notes:** Thin glue file; correctness depends almost entirely on upstream mapper behavior.

### FILE: `sources/gaming/wine/libs/icucommon/ustrenum.cpp`
- **Purpose:** Implements `StringEnumeration` base behavior and bridges between C++ `StringEnumeration` and C `UEnumeration`.
- **Important symbols/config:**
  - `StringEnumeration::next/unext/snext`, buffer management (`charsBuffer`, `ensureCharsCapacity`).
  - Wrapper class `UStringEnumeration` adopting a `UEnumeration`.
  - C vtable wrappers: `uenum_openFromStringEnumeration`, `uenum_openCharStringsEnumeration`, `uenum_openUCharStringsEnumeration`.
- **Dependencies:** `UnicodeString`, `uenum_*` APIs, ICU memory helpers, RTTI macro.
- **Integration role:** Interop layer enabling APIs written for one enumeration abstraction to consume the other.
- **Risks:** Ownership/adoption semantics are critical (double-free/leak risk if misused externally); conversion paths assume valid input encodings for `char*`/`UChar*` arrays.
- **Study notes:** Track lifetimes first (who adopts/frees), then follow per-vtable callback behavior.

### FILE: `sources/gaming/wine/libs/icucommon/ustrenum.h`
- **Purpose:** Declares `UStringEnumeration` (C `UEnumeration` -> C++ `StringEnumeration` adapter).
- **Important symbols/config:** virtual overrides (`count/next/snext/reset`), ICU RTTI hooks, static factory `fromUEnumeration`.
- **Dependencies:** `unicode/uenum.h`, `unicode/strenum.h`.
- **Integration role:** Public contract for the adapter implemented in `ustrenum.cpp`.
- **Risks:** API consumers must respect adoption contract documented in comments.
- **Study notes:** Header is straightforward; key detail is ownership of `UEnumeration*`.

### FILE: `sources/gaming/wine/libs/icucommon/ustrfmt.cpp`
- **Purpose:** Small utility `uprv_itou()` to format `uint32_t` into radix string in `UChar*`, with zero-padding.
- **Important symbols/config:** `uprv_itou(buffer, capacity, i, radix, minwidth)`.
- **Dependencies:** only local headers; no heavy ICU subsystems.
- **Integration role:** Low-level formatting helper for internal code paths that need simple integer-to-Unicode text conversion.
- **Risks:** No explicit radix range validation in function body (expects caller to honor 2..36 contract); if `capacity==0`, caller gets length/preflight behavior but no terminator.
- **Study notes:** Reverse-build algorithm (emit least-significant digit first, then reverse in place).

### FILE: `sources/gaming/wine/libs/icucommon/ustrfmt.h`
- **Purpose:** Declaration for `uprv_itou`.
- **Important symbols/config:** function prototype only.
- **Dependencies:** `unicode/utypes.h`.
- **Integration role:** Internal interface exposure for `ustrfmt.cpp`.
- **Risks:** Contract details (radix/minwidth) are documented but not type-enforced.
- **Study notes:** Pair with `ustrfmt.cpp`; no extra logic here.

### FILE: `sources/gaming/wine/libs/icucommon/ustring.cpp`
- **Purpose:** Large core implementation of C-style UTF-16 string APIs: search/find, compare, tokenization, copy/memory ops, unescape, termination helpers, hashing.
- **Important symbols/config:**
  - Search APIs: `u_strFindFirst/Last`, `u_strchr*`, `u_memchr*`, surrogate-safe boundary checks (`isMatchAtCPBoundary`).
  - Compare APIs: `uprv_strCompare`, `u_strCompare*`, iterator compare.
  - Tokenization/set scans: `_matchFromSet`, `u_strpbrk`, `u_strspn`, `u_strtok_r`.
  - Escape handling: `u_unescapeAt`, `u_unescape`, digit parsers.
  - Termination macros/APIs: `u_terminateUChars/Chars/UChar32s/WChars`.
  - Hash helpers: `ustr_hash*`.
- **Dependencies:** UTF-16/Unicode macros, ICU memory/string primitives, iterator API.
- **Integration role:** Foundational shared utility layer used broadly across ICU common code and public C APIs.
- **Risks / edge cases:**
  - Heavy pointer arithmetic with mixed null-terminated/length-delimited modes.
  - Surrogate/code-point-order fix-up logic is subtle and regression-prone.
  - `u_unescapeAt` recursion limit mitigation exists but still complex around malformed escaped surrogate chains.
- **Study notes:** Treat as multiple modules in one file; study by API family rather than top-to-bottom.

### FILE: `sources/gaming/wine/libs/icucommon/ustrtrns.cpp`
- **Purpose:** UTF transcoding utilities among UTF-16, UTF-32, UTF-8, and Java Modified UTF-8, with strict/lenient and substitution-enabled variants.
- **Important symbols/config:**
  - UTF-32 <-> UTF-16: `u_strFromUTF32WithSub`, `u_strToUTF32WithSub` (+ non-Sub wrappers).
  - UTF-8 <-> UTF-16: `u_strFromUTF8WithSub`, `u_strToUTF8WithSub`, lenient decoder `u_strFromUTF8Lenient`.
  - Java modified UTF-8: `u_strFromJavaModifiedUTF8WithSub`, `u_strToJavaModifiedUTF8`.
  - Shared patterns: preflight length counting, substitution counting, `U_SENTINEL` for “fail on invalid”.
- **Dependencies:** UTF/UTF-8/UTF-16 macro helpers, `utf8_nextCharSafeBody`, termination helpers from `ustring.cpp`.
- **Integration role:** Canonical conversion backend for many public ICU C APIs handling external encodings.
- **Risks / edge cases:**
  - Complex fast-path loops with manual index/count adjustments; high bug surface for off-by-one.
  - Behavior differences between strict and lenient paths are significant; callers must choose correctly.
  - Substitution mode can mask malformed input if not monitored via `pNumSubstitutions`.
- **Study notes:** Compare each pair of strict vs `WithSub` vs lenient APIs; they share structure but differ in invalid-sequence policy.

