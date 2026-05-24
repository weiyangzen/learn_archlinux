# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/r5900/test_r5900_mtlohi1.c

Source group: `group-036960-a8e95a236863`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/r5900/Makefile`
- Purpose: Builds and runs R5900 ISA user-mode TCG tests as standalone binaries.
- Important symbols/config: `CROSS=mipsr5900el-unknown-linux-gnu-`, `SIM=qemu-mipsel`, `SIM_FLAGS=-cpu R5900`, `CFLAGS=-Wall -mabi=32 -march=r5900 -static`, and explicit `TESTCASES` list.
- Dependencies: R5900 cross toolchain, `qemu-mipsel` with R5900 CPU model, optional `../../../../config-host.mak`.
- Integration role: Entry point for compile/run in this test subtree; `check` executes each generated `.tst`.
- Risks: Loop-based `check` can mask non-final test failures (shell loop exit status may reflect last iteration), and `-static` may fail on incomplete cross sysroot/toolchain setups.
- Study notes: Pattern rule `%.tst: %.c` keeps file-to-test mapping simple; test names directly encode instruction focus.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/r5900/test_r5900_div1.c`
- Purpose: Validates signed R5900 `div1` behavior and `LO1/HI1` extraction.
- Important symbols/config: `div1()`, `verify_div1()`, `verify_div1_negations()`, inline asm `div1`, `mflo1`, `mfhi1`.
- Dependencies: GCC inline asm with R5900 mnemonics; C `assert`; runtime under R5900-capable emulator.
- Integration role: Covers signed divide semantics, sign combinations, and special overflow case (`INT_MIN / -1`) described in TX79 docs.
- Risks: Assertion uses C expression `rs / rt`; for `INT_MIN / -1` this is UB in C even though ISA defines behavior, so host-language UB may weaken test robustness.
- Study notes: Good cross-check of architectural result vs C arithmetic for normal cases; no divide-by-zero coverage.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/r5900/test_r5900_divu1.c`
- Purpose: Validates unsigned R5900 `divu1` and `LO1/HI1` result paths.
- Important symbols/config: `divu1()`, `verify_divu1()`, asm `divu1`, `mflo1`, `mfhi1`.
- Dependencies: Same toolchain/emulator assumptions as `div1` test.
- Integration role: Unsigned companion to signed divide test, confirming quotient/remainder placement and arithmetic correctness.
- Risks: No zero-divisor or high-boundary vectors; narrower behavioral envelope than signed counterpart.
- Study notes: Uses direct C unsigned `/` and `%` oracle, avoiding signed-overflow UB issues present in `div1` special case.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/r5900/test_r5900_madd.c`
- Purpose: Tests signed three-operand `madd` and `madd1` accumulation semantics.
- Important symbols/config: `madd()`, `madd1()`, `madd_variants()`, `verify_madd()`, asm `mtlo/mthi`, `mtlo1/mthi1`, `madd/madd1`, `mflo/mfhi`.
- Dependencies: Correct handling of dual accumulator banks (`LO/HI` and `LO1/HI1`) in assembler and emulator.
- Integration role: Verifies both instruction variants agree and that destination register mirrors low accumulator word.
- Risks: Very small vector set (single base case); algebraic negation checks can hide corner-case decode/state bugs.
- Study notes: Strong invariant design (`rd == lo`, `madd == madd1`) but limited breadth.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/r5900/test_r5900_maddu.c`
- Purpose: Tests unsigned three-operand `maddu` and `maddu1`.
- Important symbols/config: `maddu()`, `maddu1()`, `maddu_variants()`, asm `maddu/maddu1` with `LO/HI` and `LO1/HI1`.
- Dependencies: Unsigned multiply-accumulate correctness in both accumulator banks.
- Integration role: Unsigned counterpart to `madd` coverage; checks variant equivalence and `rd == lo`.
- Risks: `maddu_variants` uses signed parameter/return types while calling unsigned functions; works for current positive inputs but invites confusion if expanded.
- Study notes: Minimal but focused; only one assertion case in `main`.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/r5900/test_r5900_mflohi1.c`
- Purpose: Validates reads from standard and secondary accumulators via `mflo/mfhi` and `mflo1/mfhi1`.
- Important symbols/config: Dual multiplies (`mult`, `mult1`) followed by four move-from-accumulator reads.
- Dependencies: Proper separation of `LO/HI` vs `LO1/HI1` architectural state.
- Integration role: Direct state-separation test to catch bank aliasing/regression in emulator or translator.
- Risks: Uses fixed expected constants without deriving them in code, which is concise but less self-explanatory.
- Study notes: Good targeted test for parallel accumulator independence.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/r5900/test_r5900_mtlohi1.c`
- Purpose: Validates writes to secondary accumulators via `mtlo1/mthi1` plus standard `mtlo/mthi`.
- Important symbols/config: Writes four values, clears temps with `move`, then reads back using `mflo/mfhi/mflo1/mfhi1`.
- Dependencies: Correct write/read plumbing for both accumulator banks.
- Integration role: Complements `mflohi1` by testing setter path, not just multiply-produced state.
- Risks: No interaction with subsequent arithmetic ops after writes; only immediate readback tested.
- Study notes: Separation check is explicit and easy to reason about.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/r5900/test_r5900_mult.c`
- Purpose: Tests signed three-operand `mult` and `mult1` including edge sign/overflow-adjacent values.
- Important symbols/config: `mult()`, `mult1()`, `mult_variants()`, `verify_mult_negations()`, asm `mult/mult1` and corresponding `mflo/mfhi` paths.
- Dependencies: Signed 32x32->64 multiply correctness, destination register behavior, dual-bank consistency.
- Integration role: Core arithmetic validation for signed multiply extension in both accumulator banks.
- Risks: Negation helper would overflow for `INT_MIN` inputs if reused broadly; current vectors avoid that path.
- Study notes: Better coverage than several peers (normal, large, and boundary constants).

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/r5900/test_r5900_multu.c`
- Purpose: Tests unsigned three-operand `multu` and `multu1`.
- Important symbols/config: `multu()`, `multu1()`, `multu_variants()`, asm `multu/multu1` with `mflo/mfhi` and `mflo1/mfhi1`.
- Dependencies: Unsigned multiply datapath and correct high/low reconstruction.
- Integration role: Unsigned multiply companion to signed `mult` test; validates variant equivalence and known boundary products.
- Risks: No randomized/fuzzed operands; relies on fixed vectors.
- Study notes: Includes strong boundary checks (`0x80000000`, `0xFFFFFFFF`) that exercise carry/high-word behavior.

