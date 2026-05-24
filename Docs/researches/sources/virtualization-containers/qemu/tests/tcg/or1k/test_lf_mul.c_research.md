# Research: sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_mul.c

Source group: `group-036970-6050dd5bc065`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/Makefile`
- **Purpose:** Builds and runs OpenRISC (`or1k`) TCG tests as static binaries (`.tst`) under QEMU.
- **Important symbols/config:** `CROSS=or1k-linux-`, `SIM=qemu-or1k`, `CC=$(CROSS)gcc`, large `TESTCASES` list; `check` loops through cases and executes each.
- **Dependencies/integration:** Depends on cross toolchain and `qemu-or1k`; includes `../../config-host.mak` if present for host overrides.
- **Risks/study notes:** Hardcoded tool names and `-static` can fail on missing sysroot/libs; `check` prints “pass!” unconditionally after run command (no explicit exit-code handling logic beyond shell default behavior).

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_add.c`
- **Purpose:** Validates `l.add` register-register addition behavior.
- **Important symbols/config:** Uses inline asm with `"+r"` and `"=r"` constraints; checks `0x100+0x100` and `0xffff+1`.
- **Dependencies/integration:** `stdio.h` for error output; run as part of Makefile `TESTCASES`.
- **Risks/study notes:** Final overflow-ish case computes into `d` but is not asserted; useful for smoke/translation path, weak for correctness.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_addc.c`
- **Purpose:** Tests add-with-carry (`l.addc`) including carry-chain behavior.
- **Important symbols/config:** Clears carry via `l.add r1, r1, r0`; uses `l.movhi`/`l.ori` to synthesize `0x7fffffff`.
- **Dependencies/integration:** Inline asm assumes OR1K carry flag semantics and specific register side effects.
- **Risks/study notes:** Uses `r1` in asm without clobber declaration; can be compiler-sensitive.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_addi.c`
- **Purpose:** Verifies immediate add (`l.addi`) sign-extension behavior.
- **Important symbols/config:** Immediate `0xffff` expected as `-1`; checks two operand ranges.
- **Dependencies/integration:** Standard OR1K immediate semantics under QEMU TCG.
- **Risks/study notes:** Good focused test for signed immediate decode.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_addic.c`
- **Purpose:** Tests add-immediate-with-carry (`l.addic`) and carry propagation.
- **Important symbols/config:** Explicit carry clear, then chained `addic`; expected `0x201` in second sequence.
- **Dependencies/integration:** Relies on status-flag updates across instructions.
- **Risks/study notes:** Unused locals (`b`, `c`); direct register/flag manipulation may be fragile with optimizer changes.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_and_or.c`
- **Purpose:** Covers logical ops `and/andi/or/xor/xori`.
- **Important symbols/config:** Reuses inputs `b=0x2`, `c=0x1`; validates immediate and register variants.
- **Dependencies/integration:** Inline asm integer paths.
- **Risks/study notes:** Straightforward ALU coverage; helpful baseline for translator correctness.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_bf.c`
- **Purpose:** Tests branch-if-flag (`l.bf`) with compare-set flag (`l.sfeq`).
- **Important symbols/config:** Local backward label `1b`; delay-slot `l.nop`; loop count encoded via `a`.
- **Dependencies/integration:** Validates flag->branch control flow in TCG.
- **Risks/study notes:** Operand constraints are questionable (`b` modified in asm but not marked read-write), potential UB under optimization.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_bnf.c`
- **Purpose:** Tests branch-if-not-flag (`l.bnf`) in true/false compare scenarios.
- **Important symbols/config:** Uses `l.sfeqi` then conditional jump to label `1f`; verifies path by increment counts.
- **Dependencies/integration:** Branch and flag integration coverage.
- **Risks/study notes:** Good dual-path check; still minimal clobber annotations.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_div.c`
- **Purpose:** Validates signed division (`l.div`) including boundary inputs.
- **Important symbols/config:** Tests normal quotient, in-place destination operand, and signed edge values.
- **Dependencies/integration:** OR1K signed-div semantics in QEMU.
- **Risks/study notes:** Last case (`0x80000000 / -1`) computed but not asserted, so overflow behavior is not verified.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_divu.c`
- **Purpose:** Verifies unsigned division (`l.divu`) for normal and in-place forms.
- **Important symbols/config:** Two checks: `0x120/4` and using output as divisor register.
- **Dependencies/integration:** Unsigned ALU/div pipeline in translator.
- **Risks/study notes:** No divide-by-zero or wide-edge tests.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_extx.c`
- **Purpose:** Tests sign/zero extension ops for byte/halfword/word.
- **Important symbols/config:** `l.extbs/extbz/exths/exthz/extws/extwz`.
- **Dependencies/integration:** Bit-manipulation semantics.
- **Risks/study notes:** `extw*` on 32-bit values are near no-ops; mostly sanity checks.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_fx.c`
- **Purpose:** Tests bit-scan instructions `l.ff1` (first set) and `l.fl1` (last set).
- **Important symbols/config:** Cases for nonzero `0x123` and zero input.
- **Dependencies/integration:** Nontrivial bit-index instruction translation.
- **Risks/study notes:** Assumes index convention consistent with OR1K spec; good to cross-check expected numbering.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_j.c`
- **Purpose:** Validates unconditional jump (`l.j`) and delay-slot behavior.
- **Important symbols/config:** Jump to local label `j`; increments before/after jump to infer executed path.
- **Dependencies/integration:** Control-flow and delay-slot execution in TCG.
- **Risks/study notes:** Compact and effective for jump path correctness.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_jal.c`
- **Purpose:** Validates jump-and-link (`l.jal`) path execution.
- **Important symbols/config:** Similar to `test_j`; checks control flow via counter.
- **Dependencies/integration:** JAL decode/branch path; link register itself is not asserted.
- **Risks/study notes:** Does not verify return-address side effect, only branch behavior.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_add.c`
- **Purpose:** Tests single-precision FP add (`lf.add.s`).
- **Important symbols/config:** `1.5 + 2.5 == 4.0`; double-precision block commented out.
- **Dependencies/integration:** OR1K FP instruction support in toolchain/QEMU.
- **Risks/study notes:** Exact float equality can be brittle generally, though these values are exactly representable.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_div.c`
- **Purpose:** Tests single-precision FP divide (`lf.div.s`).
- **Important symbols/config:** `1.5 / 0.5 == 3.0`; double variant commented out.
- **Dependencies/integration:** FP divide path.
- **Risks/study notes:** No NaN/Inf/zero-divisor cases.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_eqs.c`
- **Purpose:** Tests FP equality compare (`lf.sfeq.s`) plus `l.bf` flow.
- **Important symbols/config:** Loop/non-loop cases with unequal and equal floats.
- **Dependencies/integration:** FP compare sets integer flag consumed by branch.
- **Risks/study notes:** Contains hardcoded `r4` increment in one asm block, bypassing operand constraints.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_ges.c`
- **Purpose:** Tests FP greater-or-equal compare (`lf.sfge.s`) in false/true scenarios.
- **Important symbols/config:** Counter-based branch outcome verification.
- **Dependencies/integration:** FP compare + branch integration.
- **Risks/study notes:** Commented-out double tests indicate partial FP64 coverage.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_gts.c`
- **Purpose:** Tests FP greater-than (`lf.sfgt.s`) behavior.
- **Important symbols/config:** One case expected false loop-stop, one true branch case.
- **Dependencies/integration:** FP condition-code handling.
- **Risks/study notes:** Like peers, relies on branch-count inference rather than explicit flag reads.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_les.c`
- **Purpose:** Tests FP less-or-equal (`lf.sfle.s`) compare.
- **Important symbols/config:** First case false, second true; count-based assertions.
- **Dependencies/integration:** FP compare path coverage.
- **Risks/study notes:** Minimal dataset; no negative/NaN cases.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_lts.c`
- **Purpose:** Tests FP less-than (`lf.sflt.s`) plus looping arithmetic interaction.
- **Important symbols/config:** Uses `lf.add.s` inside loop to approach bound.
- **Dependencies/integration:** Mixes FP arithmetic and FP compare+branch.
- **Risks/study notes:** Operand constraints for modified FP variables appear inconsistent (`b` updated but not marked `+r`).

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_mul.c`
- **Purpose:** Tests single-precision multiply (`lf.mul.s`).
- **Important symbols/config:** `1.5 * 4.0 == 6.0`.
- **Dependencies/integration:** FP multiply translation.
- **Risks/study notes:** Single-case sanity test only.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_nes.c`
- **Purpose:** Tests FP not-equal (`lf.sfne.s`) both equal and unequal inputs.
- **Important symbols/config:** Branch-count pattern reused from other FP compare tests.
- **Dependencies/integration:** FP compare flag and integer branch interplay.
- **Risks/study notes:** One `printf` lacks newline; minor diagnostics inconsistency.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_rem.c`
- **Purpose:** Tests FP remainder (`lf.rem.s`).
- **Important symbols/config:** `101.5 % 10 == 1.5`; double variant commented out.
- **Dependencies/integration:** FP remainder implementation path.
- **Risks/study notes:** Floating remainder semantics can differ by rounding mode/implementation; only one positive case covered.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lf_sub.c`
- **Purpose:** Tests single-precision subtraction (`lf.sub.s`).
- **Important symbols/config:** `10.5 - 1.5 == 9.0`; FP64 test commented out.
- **Dependencies/integration:** FP subtract translation.
- **Risks/study notes:** Narrow coverage.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_logic.c`
- **Purpose:** Tests shifts/rotate/arithmetic shift (`sll/slli/srl/srli/ror/rori/sra/srai`).
- **Important symbols/config:** Mix of immediate and register shift counts with sign-sensitive values.
- **Dependencies/integration:** Bitwise/shift ALU instruction set coverage.
- **Risks/study notes:** `l.srl` result is computed then overwritten before assertion (missing check for first form).

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_lx.c`
- **Purpose:** Exercises load/store byte/halfword/word with signed/unsigned variants.
- **Important symbols/config:** Uses stack array `p[50]`; instructions `sb/lbz/lbs/sh/lhs/lhz/sw/lws/lwz`.
- **Dependencies/integration:** Memory access, sign extension, addressing modes.
- **Risks/study notes:** Uses raw registers (`r1`, `r8`) and memory constraints that may be non-portable; large offsets against stack object rely on layout.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_movhi.c`
- **Purpose:** Validates high-immediate load (`l.movhi`) and extraction.
- **Important symbols/config:** Moves immediate to high 16 bits then right-shifts by 16 for compare.
- **Dependencies/integration:** Immediate construction semantics.
- **Risks/study notes:** Effective decode/placement sanity check.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_mul.c`
- **Purpose:** Tests signed multiply (`l.mul`) across normal and overflow-like cases.
- **Important symbols/config:** Includes `0x7fffffff * 2 -> 0xfffffffe` low-word expectation.
- **Dependencies/integration:** Multiply execution path.
- **Risks/study notes:** Confirms low 32-bit behavior, not high-part/flags.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_muli.c`
- **Purpose:** Tests immediate multiply (`l.muli`).
- **Important symbols/config:** Immediate values `1`, `0`, `0xff`.
- **Dependencies/integration:** Immediate decode and mul execution.
- **Risks/study notes:** Declares unused variable `c`; no negative immediate coverage.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_mulu.c`
- **Purpose:** Tests unsigned multiply (`l.mulu`).
- **Important symbols/config:** Similar operand matrix to `test_mul`.
- **Dependencies/integration:** Unsigned multiply path.
- **Risks/study notes:** No high-bit stressing where signed/unsigned diverge strongly.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfeq.c`
- **Purpose:** Tests signed/regular equal compare (`l.sfeq`) with branch loop.
- **Important symbols/config:** Two loops: short stop and boundary crossing to `0x80`.
- **Dependencies/integration:** Condition flag and backward branch.
- **Risks/study notes:** Good compare+branch regression pattern.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfeqi.c`
- **Purpose:** Tests immediate equal compare (`l.sfeqi`) with branch loops.
- **Important symbols/config:** Immediate target `0x80`; two start points.
- **Dependencies/integration:** Immediate compare decode + branch.
- **Risks/study notes:** Mirrors `sfeq` for immediate variant coverage.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfges.c`
- **Purpose:** Tests signed greater-or-equal compare (`l.sfges`).
- **Important symbols/config:** Increment and decrement loops check false/true transitions.
- **Dependencies/integration:** Signed compare semantics.
- **Risks/study notes:** Uses `0xff` as signed negative edge implicitly; behavior depends on 32-bit signed interpretation.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfgesi.c`
- **Purpose:** Tests signed greater-or-equal immediate (`l.sfgesi`).
- **Important symbols/config:** Immediate `0x3`; decrement loop from `0xff`.
- **Dependencies/integration:** Signed immediate compare and branch logic.
- **Risks/study notes:** Compact mirror of register-form test.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfgeu.c`
- **Purpose:** Tests unsigned greater-or-equal compare (`l.sfgeu`).
- **Important symbols/config:** Same structure as signed variant but unsigned condition.
- **Dependencies/integration:** Unsigned compare translation.
- **Risks/study notes:** Limited values; doesn’t deeply separate signed vs unsigned corner cases.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfgeui.c`
- **Purpose:** Tests unsigned greater-or-equal immediate (`l.sfgeui`).
- **Important symbols/config:** Immediate `0x3`; loop-driven assertions.
- **Dependencies/integration:** Unsigned immediate compare path.
- **Risks/study notes:** Similar caveat on narrow data coverage.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfgts.c`
- **Purpose:** Tests signed greater-than (`l.sfgts`).
- **Important symbols/config:** Two loops with expected terminal counts `1` and `3`.
- **Dependencies/integration:** Signed strict comparison + branch.
- **Risks/study notes:** Reasonable behavioral check, still no explicit negative boundary assertions.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfgtsi.c`
- **Purpose:** Tests signed greater-than immediate (`l.sfgtsi`).
- **Important symbols/config:** Immediate `0x3`; decrement path from `0xff`.
- **Dependencies/integration:** Immediate compare path.
- **Risks/study notes:** Parallels register-form test for consistency.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfgtu.c`
- **Purpose:** Tests unsigned greater-than (`l.sfgtu`).
- **Important symbols/config:** Same loop pattern as signed test.
- **Dependencies/integration:** Unsigned strict compare.
- **Risks/study notes:** Could add high-bit values to better expose unsigned-specific behavior.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfgtui.c`
- **Purpose:** Tests unsigned greater-than immediate (`l.sfgtui`).
- **Important symbols/config:** Immediate `0x3`; decrementing loop.
- **Dependencies/integration:** Immediate unsigned compare+branch.
- **Risks/study notes:** Narrow operand diversity.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfles.c`
- **Purpose:** Tests signed less-or-equal (`l.sfles`).
- **Important symbols/config:** Adds `4` once; compare against `3` should terminate.
- **Dependencies/integration:** Signed LE compare semantics.
- **Risks/study notes:** Single scenario only.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sflesi.c`
- **Purpose:** Tests signed less-or-equal immediate (`l.sflesi`).
- **Important symbols/config:** Two sequences (`+4` and repeated `+1`) against immediate `3`.
- **Dependencies/integration:** Immediate LE compare.
- **Risks/study notes:** Good dual-shape check for loop behavior.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfleu.c`
- **Purpose:** Tests unsigned less-or-equal (`l.sfleu`).
- **Important symbols/config:** Same two patterns as `sfles`.
- **Dependencies/integration:** Unsigned LE compare.
- **Risks/study notes:** Uses small positive values only; unsigned distinction under-tested.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfleui.c`
- **Purpose:** Tests unsigned less-or-equal immediate (`l.sfleui`).
- **Important symbols/config:** Immediate `0x3`; validates both jump/no-jump progression patterns.
- **Dependencies/integration:** Immediate unsigned LE comparison.
- **Risks/study notes:** Minimal but aligned with sibling tests.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sflts.c`
- **Purpose:** Tests signed less-than (`l.sflts`).
- **Important symbols/config:** One case with step `+4` (single pass), one with step `+1` (multiple passes).
- **Dependencies/integration:** Signed LT compare path.
- **Risks/study notes:** Clear expected counts (`4`, `3`) make regressions obvious.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfltsi.c`
- **Purpose:** Tests signed less-than immediate (`l.sfltsi`).
- **Important symbols/config:** Mirrors `sflts` with immediate `0x3`.
- **Dependencies/integration:** Immediate signed LT compare.
- **Risks/study notes:** Good consistency check with register form.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfltu.c`
- **Purpose:** Tests unsigned less-than (`l.sfltu`).
- **Important symbols/config:** Same structure as signed LT tests.
- **Dependencies/integration:** Unsigned LT compare translation.
- **Risks/study notes:** No high-bit unsigned edge cases.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfltui.c`
- **Purpose:** Intended to test unsigned less-than immediate (`l.sfltui`).
- **Important symbols/config:** Uses `l.sfltsi` in asm instead of `l.sfltui`.
- **Dependencies/integration:** Runs as part of suite but currently duplicates signed-immediate behavior.
- **Risks/study notes:** Likely copy-paste bug; coverage gap for real `sfltui` instruction.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfne.c`
- **Purpose:** Tests not-equal compare (`l.sfne`) with branch loops.
- **Important symbols/config:** Two increment patterns (`+3`, repeated `+1`) converge to equality boundary.
- **Dependencies/integration:** NE condition flag handling.
- **Risks/study notes:** Simple but effective control-flow assertion.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sfnei.c`
- **Purpose:** Tests immediate not-equal compare (`l.sfnei`).
- **Important symbols/config:** Immediate `0x3`; same dual-pattern loop logic as `sfne`.
- **Dependencies/integration:** Immediate NE compare path.
- **Risks/study notes:** Good symmetry with non-immediate version.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/or1k/test_sub.c`
- **Purpose:** Validates subtraction (`l.sub`) for basic positive operands.
- **Important symbols/config:** Checks `0x100-0x100` and `0xffff-1`.
- **Dependencies/integration:** Integer ALU subtract translation.
- **Risks/study notes:** No signed overflow/borrow flag verification; strictly result-value checks.

