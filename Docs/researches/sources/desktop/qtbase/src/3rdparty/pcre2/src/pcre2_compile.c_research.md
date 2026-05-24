# Research: sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_compile.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_compile.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_compile.c/chunk-3be685c81b0e-00001-of-00002_research.md` |
| 2 | 262144-376050 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_compile.c/chunk-3be685c81b0e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3be685c81b0e-00001-of-00002`

## Chunk Notes: `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_compile.c` (bytes 0–262144)

### Purpose
This chunk contains the front half of PCRE2’s compiler pipeline:
1. Parse pattern text into an internal `uint32_t` meta stream (`parse_regex` and helpers).
2. Start compiling that meta stream into PCRE2 bytecode opcodes (`compile_branch`, partial here).

It also includes compiled-pattern lifecycle APIs (`pcre2_code_copy*`, `pcre2_code_free`).

### Important Symbols / Configuration
- Core limits/constants: `MAX_GROUP_NUMBER`, `MAX_REPEAT_COUNT`, `COMPILE_WORK_SIZE`, `OFLOW_MAX`.
- Option masks: `PUBLIC_COMPILE_OPTIONS`, `PUBLIC_COMPILE_EXTRA_OPTIONS`, literal-only variants.
- Meta/opcode mapping tables:
  - `meta_extra_lengths[]`
  - verb tables: `verbnames`, `verbs`, `verbops`
  - assertion aliases: `alasnames`, `alasmeta`
  - possessification map: `opcode_possessify[]`
  - POSIX classes: `posix_names`, `PRIV(posix_class_maps)`, `posix_substitutes` (Unicode builds).
- Parsing/escape helpers:
  - `read_number`, `read_repeat_counts`
  - `PRIV(check_escape)`, `get_ucp`
  - `check_posix_syntax`, `check_posix_name`, `read_name`
  - `parse_capture_list`, `manage_callouts`, `handle_escdsw`
- Main parser state machine: `parse_regex` (handles groups, options, escapes, classes, verbs, callouts, recursion, conditions).
- Compiler entry in this chunk: `compile_branch` (partial), plus `first_significant_code`.

### Dependencies
- Internal header: `pcre2_compile.h` (meta codes, opcodes, macros, structs).
- Unicode internals when enabled: UCD tables and property lookup (`PRIV(utt)` etc.).
- Build-time feature macros: `SUPPORT_UNICODE`, `SUPPORT_JIT`, `EBCDIC`, `PCRE2_CODE_UNIT_WIDTH`.
- Compile context/memory hooks via `compile_block` and `memctl` alloc/free callbacks.

### Integration Role
This file is the regex “frontend + early backend” for PCRE2 in Qt’s vendored third-party source:
- Converts pattern text into normalized meta IR.
- Resolves named groups/references and option scoping.
- Emits executable matching opcodes (continuing beyond this chunk).
- Supplies copy/free APIs used by callers holding compiled `pcre2_code`.

### Risks / Fragile Areas
- Heavy pointer arithmetic and manual buffer management (`parsed_pattern`, workspace, code vector).
- Multi-mode branching (UTF/UCP, EBCDIC, width 8/16/32) increases edge-case surface.
- Complex ambiguity handling for escapes (`\g`, octal vs backref, `\N{...}`, `\x`, `\u` modes).
- Deeply nested class/operator parsing (`CLASS_MODE_*`, `RANGE_*`) is error-prone.
- Two-pass compile length accounting (`lengthptr`) can regress into overflow/mismatch bugs.
- Extensive error-offset adjustments (`FAILED_BACK/FAILED_FORWARD`) are easy to break.

### Study Notes
- Read flow in this order: `parse_regex` → `compile_regex`/`compile_branch`.
- Treat `META_*` stream as the key IR contract between parse and compile phases.
- For debugging, `DEBUG_SHOW_PARSED` is valuable to inspect parser output.
- Pay close attention to:
  - quantifier legality and rewriting,
  - option scoping restoration with nesting,
  - named-group duplicate handling,
  - callout offset/length bookkeeping.
- This chunk ends mid-`compile_branch` (repetition/group handling); final opcode emission logic continues in the next chunk.

### Chunk 2: `chunk-3be685c81b0e-00002-of-00002`

## File: `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_compile.c` (chunk `...00002-of-00002`)

### Purpose (this chunk)
This chunk covers the back half of PCRE2 compile-time logic: final opcode shaping for repeats/possessive forms, group/branch compilation, lookbehind length analysis on parsed meta-tokens, and the public `pcre2_compile()` orchestration from options validation through final compiled bytecode plus optimizations.

### Important symbols and configuration
- `compile_regex(...)`: compiles one grouped regex with alternatives, computes `firstcu/reqcu`, handles lookbehind branch prologues (`OP_REVERSE`/`OP_VREVERSE`), and does both pre-length and real compile passes.
- `is_anchored(...)` / `is_startline(...)`: structural analyzers over compiled opcodes for auto-anchoring and startline optimization.
- `find_recurse(...)`: scans compiled opcode stream for `OP_RECURSE` to patch group numbers to code offsets post-compile.
- `find_firstassertedcu(...)`: recovers first-codeunit candidates from assertions when ordinary firstcu inference failed.
- `parsed_skip(...)`, `get_grouplength(...)`, `get_branchlength(...)`, `set_lookbehind_lengths(...)`, `check_lookbehinds(...)`: parsed-pattern walkers for fixed/variable lookbehind validation and branch length propagation.
- `pcre2_compile(...)`: top-level API; validates options/UTF/UCP, parses to internal meta stream, runs lookbehind checks, does dry-run length compile, allocates code block, real compile, recursion patching, auto-possessification, anchoring/start optimizations, and cleanup.
- Key flags/options in this region: `PCRE2_UTF`, `PCRE2_UCP`, `PCRE2_LITERAL`, `PCRE2_NO_*` optimization disables, `PCRE2_EXTRA_*` extra options, `PCRE2_OPTIM_*`, `REQ_*`, `LOOKBEHIND_MAX`.

### Dependencies
- Internal parser/compiler helpers: `parse_regex`, `compile_branch`, `check_lookbehinds`, `set_lookbehind_lengths`, `PRIV(study)`, `PRIV(auto_possessify)`, `PRIV(find_bracket)`, Unicode helpers/macros (`UCD_*`, `HAS_EXTRALEN`, `GET_EXTRALEN`).
- Compile context memory/control: `ccontext->memctl`, `stack_guard`, limits (`max_pattern_length`, `max_pattern_compiled_length`, `max_varlookbehind`).
- Opcode tables/macros: `PRIV(OP_lengths)`, `GET/PUT/PUT2`, meta token macros (`META_CODE`, `META_DATA`), error constants (`ERRxx`).

### Integration role
This section is the core “assembly + verification” stage between parsed tokens and runtime matcher:
- Converts parsed regex to VM opcodes in two passes (size estimation, then real emission).
- Enforces semantic constraints early (lookbehind boundedness, recursion/backref validity, UTF/UCP rules).
- Applies compile-time performance transforms (possessification, anchoring detection, first/last codeunit/startline hints, study bitmap/minlength).
- Produces a finalized `pcre2_real_code` object consumed by the match engine and optional JIT.

### Risks and edge cases
- High algorithmic complexity in nested groups/lookarounds/recursion; guarded by loop caps (`ERR35`) and recursion checks.
- Integer/size overflow paths are heavily guarded (`ERR20`, `ERR87`, blocksize checks), but this is critical attack surface.
- Correctness sensitivity in lookbehind length inference (especially recursion, duplicate names, quantifiers, `(*ACCEPT)/(*FAIL)` skip behavior).
- UTF/caseless special handling (`Turkish casing`, restricted caseless sets, surrogate constraints) can introduce subtle behavior differences.
- Post-compile opcode rewriting (`auto_possessify`, recurse offset patching) requires strict opcode-length invariants.

### Study notes
- Read `pcre2_compile()` as a pipeline: option pre-scan -> parse -> lookbehind analysis -> dry compile -> allocate -> real compile -> patch/optimize.
- For debugging miscompiles, inspect:
  1. parsed meta stream (`parse_regex` output),
  2. lookbehind calculators (`get_branchlength` family),
  3. final opcode patchers (`find_recurse`, `auto_possessify`),
  4. optimization decisions (`is_anchored`, `is_startline`, first/req codeunit logic).
- The split between parsed-token analysis and opcode-stream analysis is intentional and central to maintainability/performance.
