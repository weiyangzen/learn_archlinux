# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/int-multiply/test_mips64r6_dmulu.c

Source group: `group-036956-ef37ead90c27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `test_mips64r6_dmuh.c`
- **Purpose:** Validates `DMUH` (signed high-half of 64×64 multiply) for MIPS64R6 using fixed pattern vectors plus random vectors.
- **Important symbols/config:** `TEST_COUNT_TOTAL`, `b64_expect[]` golden outputs, `instruction_name="DMUH"`, nested loops over `PATTERN_INPUTS_64_SHORT_COUNT` and `RANDOM_INPUTS_64_SHORT_COUNT`.
- **Dependencies:** `wrappers_mips64r6.h` (`do_mips64r6_DMUH`), `test_inputs_64.h` (`b64_pattern`, `b64_random`, count macros), `test_utils_64.h` (`check_results_64`), libc `gettimeofday`.
- **Integration role:** One TCG ISA conformance test binary in QEMU’s MIPS64R6 integer-multiply suite; returns pass/fail via `check_results_64`.
- **Risks:** Locally defined `isa_ase_name`/`group_name` are unused (possible warning noise); correctness fully depends on external wrapper semantics and input tables.
- **Study notes:** Expected values include sign-heavy cases (`0xffff...`) consistent with signed high-half behavior; array indexing appends random-block results after pattern-block square matrix.

## `test_mips64r6_dmuhu.c`
- **Purpose:** Tests `DMUHU` (unsigned high-half of 64×64 multiply).
- **Important symbols/config:** `instruction_name="DMUHU"`, same two-phase pattern/random Cartesian-product execution model, dedicated `b64_expect[]`.
- **Dependencies:** `do_mips64r6_DMUHU`, shared 64-bit input datasets/count macros, `check_results_64`.
- **Integration role:** Unsigned counterpart to `DMUH`, helping distinguish signed vs unsigned high-half multiply decode/execute in TCG.
- **Risks:** Test only validates provided vectors; edge coverage depends on quality of `b64_pattern`/`b64_random`.
- **Study notes:** Compared with `DMUH`, many corresponding entries differ in top bits as expected from unsigned interpretation.

## `test_mips64r6_dmul.c`
- **Purpose:** Verifies `DMUL` low 64-bit product behavior.
- **Important symbols/config:** `instruction_name="DMUL"`, 80-entry style expectation table (pattern block + random block), timing around compute loops.
- **Dependencies:** `do_mips64r6_DMUL`, shared test input/util headers.
- **Integration role:** Baseline 64-bit low-product signed multiply validation in integer multiply group.
- **Risks:** No per-case diagnostics in this file; debugging relies on `check_results_64` output detail.
- **Study notes:** Expected table is identical to `DMULU` here, matching modulo-2^64 low-half equivalence of signed/unsigned multiplication.

## `test_mips64r6_dmulu.c`
- **Purpose:** Verifies `DMULU` (unsigned low 64-bit multiply).
- **Important symbols/config:** `instruction_name="DMULU"`, same loop/indexing structure and total-count macro.
- **Dependencies:** `do_mips64r6_DMULU`, common inputs/checker.
- **Integration role:** Pair test with `DMUL` to ensure opcode-level correctness even where arithmetic results may coincide.
- **Risks:** Because expected outputs match `DMUL`, this file won’t catch bugs that only affect signedness metadata but not low 64-bit arithmetic.
- **Study notes:** Useful primarily as decode/dispatch regression guard, less as arithmetic differentiator.

## `test_mips64r6_muh.c`
- **Purpose:** Tests `MUH` high-half multiply for word-sized signed operands, with results stored in 64-bit slots.
- **Important symbols/config:** Uses `b64_pattern_se`/`b64_random_se` (sign-extended datasets), `instruction_name="MUH"`, signed-looking `b64_expect` values with many `0xffffffff...` prefixes.
- **Dependencies:** `do_mips64r6_MUH`, sign-extended input arrays from `test_inputs_64.h`, shared checker.
- **Integration role:** Covers 32-bit-style signed high-half multiply behavior in MIPS64R6 user-mode test corpus.
- **Risks:** Semantics are subtle (word op in 64-bit register context); wrong assumptions about sign-extension policy can mislead maintenance.
- **Study notes:** Input choice (`*_se`) is the key differentiator from DMUH/DMUHU files and should be preserved if refactoring.

## `test_mips64r6_muhu.c`
- **Purpose:** Tests `MUHU` unsigned high-half multiply variant (word-oriented behavior surfaced in 64-bit outputs).
- **Important symbols/config:** `instruction_name="MUHU"`, `b64_pattern_se`/`b64_random_se` inputs, distinct unsigned-oriented high-half expectations.
- **Dependencies:** `do_mips64r6_MUHU`, shared input/check utilities.
- **Integration role:** Unsigned companion to `MUH`, validating opcode behavior and signedness handling for high-half word multiply path.
- **Risks:** Mixed 32-bit operation semantics and 64-bit storage may hide interpretation errors unless wrapper contract is well documented.
- **Study notes:** Many outputs differ from `MUH` mainly in sign-propagation/high-bit treatment, which is the core assertion here.

## `test_mips64r6_mul.c`
- **Purpose:** Validates `MUL` low-result word multiply behavior in MIPS64R6.
- **Important symbols/config:** `instruction_name="MUL"`, expectations appear sign-extended to 64-bit (`0xffffffff...` for negative 32-bit results), standard pattern/random matrix execution.
- **Dependencies:** `do_mips64r6_MUL`, shared 64-bit pattern/random arrays, shared checker.
- **Integration role:** Ensures TCG correctly implements register-visible result form for `MUL` in 64-bit mode.
- **Risks:** If architecture rules for result extension change/misread, this test may fail noisily without local explanation.
- **Study notes:** Data suggests low 32-bit product with architectural extension to 64-bit GPR representation.

## `test_mips64r6_mulu.c`
- **Purpose:** Validates `MULU` unsigned word multiply path.
- **Important symbols/config:** `instruction_name="MULU"`, same structure and same expected table as `MUL`.
- **Dependencies:** `do_mips64r6_MULU`, common input/count/check headers.
- **Integration role:** Completes signed/unsigned opcode coverage for low-result word multiply instructions.
- **Risks:** Identical goldens vs `MUL` reduce ability to detect some signedness-only arithmetic differences; mainly checks decode/execution path correctness.
- **Study notes:** Equality with `MUL` is plausible for low-word product plus final architectural extension behavior; wrapper implementation is the decisive contract.

