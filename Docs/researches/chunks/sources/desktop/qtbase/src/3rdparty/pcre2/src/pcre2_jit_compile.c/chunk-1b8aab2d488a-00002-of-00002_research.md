## File: `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_jit_compile.c` (chunk `00002/00002`)

### Purpose (this chunk)
This chunk contains the core of PCRE2’s JIT codegen pipeline for complex regex constructs, especially:
- Emitting **matching-path** machine code (`compile_*_matchingpath`).
- Emitting mirrored **backtracking-path** machine code (`compile_*_backtrackingpath`).
- Final orchestration in `jit_compile()` and public entrypoint `pcre2_jit_compile()`.

It is the “control plane” that translates PCRE bytecode opcodes into SLJIT IR and then executable matcher functions.

### Important symbols and configuration
- Main dispatchers:
  - `compile_matchingpath(...)`
  - `compile_backtrackingpath(...)`
- Heavy construct compilers:
  - `compile_assert_matchingpath`, `compile_bracket_matchingpath`, `compile_bracketpos_matchingpath`
  - `compile_iterator_matchingpath`, `compile_iterator_backtrackingpath`
  - `compile_recurse(...)`
- JIT lifecycle:
  - `jit_compile(pcre2_code*, mode)` builds one mode-specific executable.
  - `pcre2_jit_compile(...)` validates options and compiles complete/partial variants.
- Control/feature flags:
  - `SUPPORT_JIT`, `SUPPORT_UNICODE`, `HAS_VIRTUAL_REGISTERS`
  - `PCRE2_JIT_COMPLETE`, `PCRE2_JIT_PARTIAL_SOFT`, `PCRE2_JIT_PARTIAL_HARD`, `PCRE2_JIT_INVALID_UTF`
  - regex/runtime options like `PCRE2_NOTEMPTY`, `PCRE2_ENDANCHORED`, newline/BSR conventions.

### Dependencies
- **SLJIT** backend API (emit ops, labels, jumps, calls, stack/frame mgmt).
- PCRE2 internal opcode stream and metadata:
  - opcodes (`OP_*`), `PRIV(OP_lengths)`, `bracketend()`, `PRIVATE_DATA()`.
- Runtime structs:
  - `jit_arguments`, `pcre2_real_code`, `executable_functions`, backtrack structs.
- Unicode helpers and stub routines (word boundary, newline checks, UTF readers, etc.).

### Integration role
- Sits between compiled PCRE2 bytecode and runtime matching execution.
- Produces executable functions per match mode and stores them in `re->executable_jit`.
- Includes shared matching/misc JIT fragments at file end:
  - `pcre2_jit_match_inc.h`
  - `pcre2_jit_misc_inc.h`

### Risks / fragility points
- Extremely stateful stack/frame protocol (`STACK_TOP`, `private_data_ptr`, control-head chain): easy to break with small edits.
- Matching/backtracking symmetry must remain exact; mismatches can cause silent incorrect matches.
- Many mode/option branches (UTF/non-UTF, partial/hard/soft, possessive/non-possessive) increase regression surface.
- Subtle zero-length iteration protections and early-fail optimizations are correctness-critical.
- Recursion/THEN-trap/control-verb interactions are complex and cross-cutting.

### Study notes
- Read as paired flows:
  1. `compile_matchingpath` opcode dispatch.
  2. Corresponding `compile_*_backtrackingpath`.
- Track stack layout comments near bracket handling; they are effectively the contract.
- For debugging, focus first on:
  - assertion/bracket paths,
  - iterator quantifier paths,
  - `jit_compile` prologue/epilogue and stub wiring.
- `pcre2_jit_compile()` is mostly policy/option gating; real heavy lifting is `jit_compile()`.
