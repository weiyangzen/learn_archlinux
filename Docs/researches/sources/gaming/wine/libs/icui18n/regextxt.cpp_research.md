# Research: sources/gaming/wine/libs/icui18n/regextxt.cpp

Source group: `group-020116-87c02c92298d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/icui18n/regexcmp.cpp`

- **Purpose**
  - Core ICU regex compiler implementation (`RegexCompile`): tokenizes/parses pattern text and emits internal bytecode-like ops (`URX_*`) consumed by the match engine.
  - Performs compile-time optimizations and analysis: NOP stripping, backref fixups, min/max match length, and match-start heuristics.

- **Important symbols / configuration**
  - Entry points: `compile(const UnicodeString&)`, `compile(UText*)`.
  - Parse driver: table-driven FSM over `gRuleParseStateTable` (`regexcst.h`) + `doParseActions(...)`.
  - Codegen helpers: `appendOp`, `insertOp`, `buildOp`, `blockTopLoc`, `handleCloseParen`, `compileInterval`, `compileInlineInterval`.
  - Scanner layers: `nextCharLL/peekCharLL` (raw UText), `nextChar` (regex-aware, comments/escapes/`\Q...\E`).
  - Set/property parsing: `scanProp`, `scanPosixProp`, `scanNamedChar`, `createSetForProperty`, set-expression evaluator (`setEval`, `setPushOp`).
  - Optimizers/analysis: `stripNOPs`, `minMatchLength`, `maxMatchLength`, `matchStartType`, `findCaseInsensitiveStarters`.

- **Dependencies**
  - ICU core/text APIs: `UText`, `UnicodeString`, `UnicodeSet`, Unicode property/case APIs.
  - Internal regex components: `regeximp.h` (opcodes), `regexcst.h` (parser table), `regexst.h` (shared static sets), `regextxt.h` (unescape helpers).
  - Writes into `RegexPattern` internals (`fCompiledPat`, `fSets`, `fLiteralText`, frame/data sizes, start-type metadata).

- **Integration role**
  - Converts pattern source into executable internal representation and metadata used by runtime matcher for correctness and speed.
  - Bridges syntax-level features (groups, lookarounds, quantifiers, properties, flags) to concrete VM instructions and stack/data layout.

- **Risks / edge cases**
  - Complexity-heavy control flow (state table + many action cases) is regression-prone when adding syntax/opcodes.
  - Size limits rely on 24-bit operand encoding; oversized patterns/set data trigger hard errors.
  - Several TODO/known limitations called out in comments (e.g., lookahead sizing pessimism, set handling optimizations, possessive loop efficiency).
  - Look-behind enforces bounded max length; invalid/unbounded constructs fail with `U_REGEX_LOOK_BEHIND_LIMIT`.
  - Error context handling must coordinate 64-bit scanner positions with 32-bit public parse-error fields.

- **Study notes**
  - Best reading order: `compile()` main loop → `doParseActions()` quantifier/group branches → `handleCloseParen()` fixups → `stripNOPs()` relocation.
  - For feature debugging, map syntax to `Regex_PatternParseAction` first, then inspect emitted `URX_*` sequence.

---

### FILE: `sources/gaming/wine/libs/icui18n/regexcmp.h`

- **Purpose**
  - Declaration of `RegexCompile`, the internal regex compiler class.

- **Important symbols / configuration**
  - `kStackSize=100`: parser state return stack depth bound.
  - `RegexPatternChar { fChar, fQuoted }`: token unit from scanner.
  - `EParenClass` negative markers (`plain`, `capturing`, `lookAhead`, etc.) stored on paren stack.
  - Public testing hook: `findCaseInsensitiveStarters`.

- **Dependencies**
  - ICU containers/types: `UText`, `UnicodeSet`, `UParseError`, `UVector32`, `UStack`.
  - `RegexPattern` forward declaration; internal coupling to regex engine internals.

- **Integration role**
  - Defines all compile-time state used across scanning, parse FSM stepping, and bytecode emission.

- **Risks**
  - High internal state density (flags, stacks, indexes, transient fields) means invariants are subtle.
  - Header guard name (`RBBISCAN_H`) is legacy/misaligned with filename, easy to misread during maintenance.

- **Study notes**
  - Use this header as a map of compiler state; then trace each field’s lifecycle in `regexcmp.cpp`.

---

### FILE: `sources/gaming/wine/libs/icui18n/regexcst.h`

- **Purpose**
  - Generated parser transition table and parse-action enum for regex pattern FSM.

- **Important symbols / configuration**
  - `Regex_PatternParseAction` enum values consumed by `doParseActions`.
  - `RegexTableEl` row schema: action, char class, next state, push state, consume-char flag.
  - `gRuleParseStateTable[]`: full FSM definition.
  - Character class constants (`kRuleSet_*`) and `RegexStateNames[]` debug labels.

- **Dependencies**
  - Consumed directly by compiler (`regexcmp.cpp`) and static-set setup (`regexst.cpp` for class-set indexes).

- **Integration role**
  - Encodes grammar mechanics outside C++ control logic; compiler runtime is effectively an interpreter of this table.

- **Risks**
  - Generated artifact must stay in sync with parser text spec and action implementation.
  - Table/action drift can cause silent grammar behavior changes.

- **Study notes**
  - Treat as data, not handwritten logic; verify generator inputs before editing output.

---

### FILE: `sources/gaming/wine/libs/icui18n/regexcst.pl`

- **Purpose**
  - Perl generator that compiles textual FSM spec (`regexcst.txt`) into C++ header (`regexcst.h`).

- **Important symbols / configuration**
  - Parses labeled states and transition lines with optional flags (`n`), push targets (`^state`), and action names.
  - Resolves symbolic state names to numeric indexes; validates undefined target states.
  - Emits char-class constants, action enum, transition table, and debug name mapping.

- **Dependencies**
  - Manual workflow (`perl regexcst.pl < regexcst.txt > regexcst.h`), not part of normal ICU build.

- **Integration role**
  - Source of truth converter for parser table artifacts checked into repository.

- **Risks**
  - Manual regeneration step can be skipped, causing stale generated header.
  - Script quality is legacy-style Perl; weak typing and typo-prone globals increase maintenance risk.

- **Study notes**
  - If grammar changes are needed, edit `regexcst.txt` and regenerate; avoid hand-editing `regexcst.h`.

---

### FILE: `sources/gaming/wine/libs/icui18n/regeximp.cpp`

- **Purpose**
  - Implements case-folded iterators used by regex runtime for case-insensitive matching.

- **Important symbols / configuration**
  - `CaseFoldingUTextIterator::next()` and `CaseFoldingUCharIterator::next()`.
  - Uses `ucase_toFullFolding(...)` and handles both single-code-point folds and multi-char expansions.
  - `inExpansion()` indicates when iterator is returning continuation chars from one folded source code point.

- **Dependencies**
  - ICU case APIs (`ucase.h`), UTF-16 iteration macros, and `UText`.

- **Integration role**
  - Supports regex runtime matching semantics for full Unicode case folding across text backends.

- **Risks**
  - Folding expansion behavior is subtle; off-by-one/fold-index bugs would affect matching correctness.

- **Study notes**
  - Compare UText-backed and raw-UChar-backed implementations; logic is parallel by design.

---

### FILE: `sources/gaming/wine/libs/icui18n/regeximp.h`

- **Purpose**
  - Central internal regex definitions: opcode set (`URX_*`), operand helpers, start-type enums, fast 8-bit sets, iterator class declarations.

- **Important symbols / configuration**
  - Opcode enum defines compiler/runtime contract (including multi-word ops and lookaround/counter semantics).
  - `URX_TYPE/URX_VAL` bit-packing macros: 8-bit opcode + 24-bit operand.
  - `REStackFrame` layout and `RESTACKFRAME_HDRCOUNT`.
  - `StartOfMatch` optimization categories.
  - `Regex8BitSet` Latin-1 fast-path helper.

- **Dependencies**
  - Used by compiler, runtime matcher, static-set initializer, and debugging facilities.

- **Integration role**
  - Shared ABI-like schema for compiled pattern instruction stream.

- **Risks**
  - Any opcode meaning change requires synchronized updates across compiler, matcher, debug names, and analyzers.
  - 24-bit operand width constrains pattern/data sizes and relocation behavior.

- **Study notes**
  - Keep `URX_OPCODE_NAMES` aligned with enum; mismatches break diagnostics and can hide logic errors.

---

### FILE: `sources/gaming/wine/libs/icui18n/regexst.cpp`

- **Purpose**
  - Builds and owns lazily initialized global/shared regex UnicodeSets and related fast lookup structures.

- **Important symbols / configuration**
  - `RegexStaticSets::gStaticSets` singleton + `initGlobals()` via `umtx_initOnce`.
  - Initializes property sets for `\w`, `\s`, grapheme cluster classes, parser char classes, unescape chars.
  - Builds parallel `Regex8BitSet` tables for Latin-1 fast membership checks.
  - Registers ICU cleanup hook (`regex_cleanup`).

- **Dependencies**
  - ICU UnicodeSet/property APIs, mutex/init utilities, cleanup registry.
  - Uses parser char-class constants from `regexcst.h`.

- **Integration role**
  - Shared immutable set repository used by both compile-time parser and runtime matcher; avoids per-pattern reconstruction.

- **Risks**
  - Global init/cleanup correctness is critical for thread safety and lifecycle.
  - Set definitions encode semantic behavior for tokens like `\w`, grapheme classes; changes can alter regex compatibility.

- **Study notes**
  - Track this file when investigating behavior differences in class escapes or parser character-class matching.

---

### FILE: `sources/gaming/wine/libs/icui18n/regexst.h`

- **Purpose**
  - Declaration of `RegexStaticSets` shared set container.

- **Important symbols / configuration**
  - Stores full Unicode sets (`fPropSets`, `fRuleSets`) and Latin-1 bitsets (`fPropSets8`).
  - Holds `fUnescapeCharSet`, alias pointer for digit rule set, and empty `UText` utility object.

- **Dependencies**
  - Depends on opcode/set index definitions (`regeximp.h`) and parser class count (`regexcst.h`).

- **Integration role**
  - Common data contract for static regex set usage across compiler and matcher.

- **Risks**
  - Array sizing tied to enum/count constants; drift causes indexing bugs.

- **Study notes**
  - Read with `regexst.cpp` to understand exact initialization semantics and ownership.

---

### FILE: `sources/gaming/wine/libs/icui18n/regextxt.cpp`

- **Purpose**
  - Utility callbacks to provide character access for escape parsing (`u_unescapeAt`) over `UText` and raw `UChar*`.

- **Important symbols / configuration**
  - `uregex_utext_unescape_charAt`: stateful offset-based accessor with `URegexUTextUnescapeCharContext`.
  - `uregex_ucstr_unescape_charAt`: direct array accessor.

- **Dependencies**
  - ICU UTF/UTEXT macros/functions.

- **Integration role**
  - Used by compiler scanner (`nextChar`) to decode escape sequences in patterns.

- **Risks**
  - Explicit comment notes BMP-only behavior in `uregex_utext_unescape_charAt` return path (`0` for non-BMP), important for escape edge cases.

- **Study notes**
  - Validate behavior carefully if extending escape support for supplementary characters.

---

### FILE: `sources/gaming/wine/libs/icui18n/regextxt.h`

- **Purpose**
  - Declarations/macros for regex UText utility layer used during escape scanning.

- **Important symbols / configuration**
  - `UTEXT_FULL_TEXT_IN_CHUNK` macro: fast-path predicate for contiguous chunk handling.
  - `URegexUTextUnescapeCharContext` and initializer macro.
  - Function declarations for unescape char access callbacks.

- **Dependencies**
  - ICU `UText` internals via macro-level checks.

- **Integration role**
  - Supplies compile-time scanner with backend-agnostic unescape callbacks and chunk-mode optimization switch.

- **Risks**
  - Macro behavior depends on UText provider function pointers/chunk metadata; misuse can break scanning performance/correctness.

- **Study notes**
  - Useful when diagnosing differences between contiguous-buffer and chunked UText scanning paths.

