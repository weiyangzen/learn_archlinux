# Research: sources/gaming/wine/libs/icucommon/util_props.cpp

Source group: `group-020085-29a2979a9d1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/utext.cpp`
- **Purpose:** Core `UText` framework implementation plus provider backends for UTF-8, `Replaceable`, `UnicodeString`, `UChar*`, and `CharacterIterator`.
- **Important symbols/config:** `UTextFuncs` vtable dispatch (`access`, `extract`, `replace`, `copy`, `clone`, mapping funcs), chunk state (`chunkContents`, `chunkOffset`, `chunkLength`, native start/limit), provider flags (`UTEXT_PROVIDER_*`), lifecycle bits (`UTEXT_OPEN`, heap flags), `shallowTextClone()`, `utext_setup()/utext_close()`.
- **Dependencies:** ICU core headers (`utext.h`, `utf8.h`, `utf16.h`, `unistr.h`, `chariter.h`) and ICU low-level memory/assert helpers (`uprv_malloc/free`, `U_ASSERT`).
- **Integration role:** This is the abstraction layer that normalizes random access, iteration, extraction, and optional mutation across different text containers used throughout ICU.
- **Risks:** Many surrogate/chunk-boundary edge cases; mixed native-vs-UTF16 index mapping paths; several providers are explicitly limited to 32-bit lengths; global correctness depends on provider callbacks being consistent. There is also an explicit TODO about potential thread-safety concerns around UTF-8 clone length resolution.
- **Study notes:** Track the invariants “iteration position is code-point boundary” and “chunk can be swapped/reloaded on access.” For debugging, follow flow through `utext_setNativeIndex()`, `utext_next32()/previous32()`, and provider `access()`.

## `sources/gaming/wine/libs/icucommon/utf_impl.cpp`
- **Purpose:** Out-of-line UTF-8 helper logic used by macros in `utf8.h`/`utf.h` (safe next/prev decode, append, backward-step).
- **Important symbols/config:** Exported ABI table `utf8_countTrailBytes[256]`, strictness/error modes in `utf8_nextCharSafeBody()`/`utf8_prevCharSafeBody()`, `utf8_appendCharSafeBody()`, `utf8_back1SafeBody()`, `errorValue()`.
- **Dependencies:** ICU UTF macros/validators (`U8_IS_*`, `U8_IS_VALID_LEAD*`, `U_IS_UNICODE_NONCHAR`, surrogate checks).
- **Integration role:** Shared correctness backend for UTF-8 parsing behavior (including deprecated macro compatibility and replacement behavior).
- **Risks:** Strictness mode semantics are subtle (`-1/-2/-3/0/>0`), and behavior differs for noncharacters/surrogates/invalid sequences; callers must pass consistent `length`/index state.
- **Study notes:** Read as a state machine for malformed byte sequences; compare forward and backward decoders to understand symmetry and truncation handling.

## `sources/gaming/wine/libs/icucommon/util.cpp`
- **Purpose:** Implements general `ICU_Utility` helpers for escaping, rule building/quoting, whitespace skipping, and lightweight parsing utilities.
- **Important symbols/config:** Constants (`BACKSLASH`, `APOSTROPHE`, `DIGITS`), `appendNumber()`, `escape()/escapeUnprintable()`, `parseChar()`, `parsePattern()` (Replaceable-based), `appendToRule()` overloads.
- **Dependencies:** `UnicodeString`, `UnicodeMatcher`, `PatternProps`, UTF-16 helpers.
- **Integration role:** Shared low-level text/rule formatting and parse primitives used by higher-level transliteration/rule-processing code.
- **Risks:** Some routines operate per `UChar` rather than full code-point semantics in all paths; quoting logic is complex and easy to regress for apostrophe/backslash edge cases.
- **Study notes:** `appendToRule()` is the most behavior-dense function; test with combinations of literals, spaces, unprintables, apostrophes, and matcher patterns.

## `sources/gaming/wine/libs/icucommon/util.h`
- **Purpose:** Declaration surface for `ICU_Utility` static helpers used across ICU common/i18n code.
- **Important symbols/config:** Parsing APIs (`parsePattern`, `parseInteger`, `parseNumber`, `parseUnicodeIdentifier`, `parseAsciiInteger`), escaping and rule-emission APIs, `makeBogusString()`.
- **Dependencies:** `UnicodeString`, ICU base types, forward-declared `UnicodeMatcher`.
- **Integration role:** Central utility contract split across `util.cpp` and `util_props.cpp`.
- **Risks:** Header advertises broad behavior, but implementations are split and some functions include TODO/coverage-disabled legacy paths; callers must honor preconditions on indices/radix.
- **Study notes:** Map declarations to implementation files first (`util.cpp` vs `util_props.cpp`) before modifying behavior.

## `sources/gaming/wine/libs/icucommon/util_props.cpp`
- **Purpose:** Property-aware parsing implementations for `ICU_Utility` methods declared in `util.h`.
- **Important symbols/config:** `parseInteger()` (decimal/hex/octal), `parsePattern()` (pattern mini-language with `' '`, `'~'`, `'#'`), `parseUnicodeIdentifier()` (`u_isIDStart/u_isIDPart`), `parseNumber()` (`u_digit` with radix).
- **Dependencies:** ICU character property APIs (`unicode/uchar.h`), UTF-16 length macro, `PatternProps`.
- **Integration role:** Completes the utility parsing surface with Unicode-aware identifier/number parsing logic.
- **Risks:** `parsePattern()` contains a TODO noting surrogate handling limitations; integer overflow detection is simplistic and assumes signed-overflow behavior expectations.
- **Study notes:** Good place to audit parse robustness and input validation boundaries (`pos`, `limit`, radix, overflow).

## `sources/gaming/wine/libs/icucommon/utrace.cpp`
- **Purpose:** Runtime tracing backend: callback registration, trace level control, event dispatch, and custom trace message formatting.
- **Important symbols/config:** Global callback pointers (`pTraceEntryFunc`, `pTraceExitFunc`, `pTraceDataFunc`), `utrace_level`, `utrace_entry/exit/data`, `utrace_vformat()` format mini-language (`%c/%s/%S/%b/%h/%d/%l/%p/%v`), name lookup tables for traced function IDs.
- **Dependencies:** `utrace.h`, internal `utracimp.h`, ICU cleanup framework (`ucln_cmn.h`), low-level assertions.
- **Integration role:** Receives macro-generated trace events and routes them to app-provided handlers with formatted payloads.
- **Risks:** Global mutable state implies process-wide behavior and potential threading contention; varargs/format mismatch risks are manual; custom formatter is non-`printf` and easy to misuse.
- **Study notes:** Treat `utrace_vformat()` as a bespoke serializer; verify expected argument ordering/types for each specifier and vector mode `%vX`.

## `sources/gaming/wine/libs/icucommon/utracimp.h`
- **Purpose:** Internal tracing macros and enums used to instrument ICU functions when `U_ENABLE_TRACING` is enabled.
- **Important symbols/config:** `UTraceExitVal` flags, `UTRACE_ENTRY/EXIT*`, `UTRACE_DATA0..9`, `UTRACE_LEVEL()`, `UTRACE_TRACED_ENTRY` high-bit marker; no-op macro set when tracing is disabled.
- **Dependencies:** `utrace.h`, varargs declarations.
- **Integration role:** Compile-time instrumentation layer that keeps callsites lightweight while delegating to `utrace.cpp` runtime callbacks.
- **Risks:** Macro-based API requires strict usage discipline (local `utraceFnNumber`, matching entry/exit, argument count/type correctness). Misuse can silently drop trace output or misformat data.
- **Study notes:** If adding traces, copy an existing function pattern exactly; keep side-effecting expressions out of trace macro args when possible.

## `sources/gaming/wine/libs/icucommon/utrie.cpp`
- **Purpose:** Implementation of build-time and runtime operations for ICU’s folded trie structure (Unicode code point → 16/32-bit value), including compaction and serialization.
- **Important symbols/config:** Build APIs (`utrie_open/clone/set32/setRange32/get32`), folding (`utrie_fold` + callback `UNewTrieGetFoldedValue`), compaction (`utrie_compact`, dedupe/overlap), serialization/deserialization (`utrie_serialize`, `utrie_unserialize`, dummy trie), range enumeration (`utrie_enum`).
- **Dependencies:** `utrie.h` constants/macros, ICU memory helpers.
- **Integration role:** Core data-structure engine behind serialized Unicode property tables and fast runtime lookups.
- **Risks:** High algorithmic complexity around folding/compaction/index remapping; many hard size limits and shift-based invariants; 16-bit reduction paths can fail on oversized tables; subtle surrogate/lead-unit semantics.
- **Study notes:** Understand lifecycle phases: build mutable trie → compact(no overlap) → fold supplementary → compact(with overlap) → serialize. Most bugs occur at phase boundaries.

## `sources/gaming/wine/libs/icucommon/utrie.h`
- **Purpose:** Public/internal contract for folded trie constants, structures, macros, and APIs.
- **Important symbols/config:** Structural constants (`UTRIE_SHIFT`, block sizes, index/data limits), runtime `UTrie`, build-time `UNewTrie`, serialized header `UTrieHeader`, lookup macros (`UTRIE_GET*`, `UTRIE_NEXT*`, `UTRIE_PREVIOUS*`), callback typedefs.
- **Dependencies:** ICU core types and UTF-16 surrogate macros.
- **Integration role:** Defines binary layout/ABI and the fast-path macro interface used broadly by ICU property lookup code.
- **Risks:** Macro-heavy API can obscure control flow and side effects; correctness depends on tight coupling to serialization options (`INDEX_SHIFT`, 16/32-bit data mode).
- **Study notes:** Keep a mental model of two stages (index/data) and the surrogate folding offset contract (`getFoldingOffset`) before touching macro logic or serialized format.

