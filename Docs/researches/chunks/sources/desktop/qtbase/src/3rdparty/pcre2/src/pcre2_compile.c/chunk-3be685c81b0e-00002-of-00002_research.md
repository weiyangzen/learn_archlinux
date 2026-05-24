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
