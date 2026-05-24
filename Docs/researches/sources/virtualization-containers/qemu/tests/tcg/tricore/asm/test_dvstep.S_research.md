# Research: sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_dvstep.S

Source group: `group-036979-2549c0c5b5f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/macros.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/macros.h)
- **Purpose:** Common TriCore asm test harness macros for operand setup, result checking, PSW checking, load-addressing checks, and unified pass/fail signaling to a memory-mapped test device.
- **Important symbols/config:** `LI`, `LIA`; fixed register aliases (`DREG_RS*`, `EREG_*`, `AREG_*`); `TEST_CASE*` wrappers; specialized forms (`TEST_D_D`, `TEST_D_DD_PSW`, `TEST_E_ED`, `TEST_LD*`); `TESTDEV_ADDR=0xf0000000`; `TEST_PASSFAIL` writes test number on failure, `0` on success.
- **Dependencies:** TriCore assembler syntax (`movh`, `mfcr`, `rstv`, `debug`, `%d/%a/%e` regs), a runtime/testbench that observes writes to `0xf0000000`.
- **Integration role:** All listed `test_*.S` include this header and emit self-checking single-binary tests with consistent reporting.
- **Risks:** Hardcoded register conventions can hide clobber conflicts; `TEST_LD_SRO` hardcodes `%d15`; naming oddity `DREG_DEV_ADDR` is `%a15`; `TEST_D_DIDI` loads `DREG_RS2` from `rs1` (possible typo or intentional alias behavior); pass/fail loops are infinite and depend on external debugger/device observation.
- **Study notes:** Start from `TEST_CASE` and `TEST_CASE_PSW`, then map each higher-level macro family to instruction operand shapes.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_abs.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_abs.S)
- **Purpose:** Minimal sanity test for `abs`.
- **Important symbols/config:** `TEST_D_D(abs, 1, 0, 0)`.
- **Dependencies:** `macros.h`.
- **Integration role:** Smoke test ensuring basic unary integer op path works in TCG TriCore.
- **Risks:** Only one trivial input (`0`) gives weak coverage.
- **Study notes:** Good baseline template for simplest opcode test files.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_bmerge.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_bmerge.S)
- **Purpose:** Validate `bmerge` result and PSW side effects.
- **Important symbols/config:** `TEST_D_DD_PSW` with expected result `0x555557f7`, expected PSW `0x00000b80`.
- **Dependencies:** `rstv` + `mfcr $psw` path in macros.
- **Integration role:** Confirms bit-manipulation op and condition/status behavior.
- **Risks:** Single vector; PSW expectation may be sensitive to architectural mode defaults.
- **Study notes:** Demonstrates PSW-aware macro usage.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_clz.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_clz.S)
- **Purpose:** Tests `cls.h` behavior (despite filename suggesting `clz`).
- **Important symbols/config:** Two `TEST_D_D(cls.h, ...)` vectors.
- **Dependencies:** Unary test macro + TriCore `cls.h`.
- **Integration role:** Adds coverage for halfword count/leading-sign style instruction semantics.
- **Risks:** Filename/instruction mismatch can confuse maintenance and test mapping.
- **Study notes:** Verify whether suite naming intentionally groups `cls.h` under `clz` family.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_crcn.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_crcn.S)
- **Purpose:** Single 3-source test for `crcn`.
- **Important symbols/config:** `TEST_D_DDD(crcn, 1, 0x00002bed, ...)`.
- **Dependencies:** Ternary macro path with `rstv`.
- **Integration role:** Covers CRC-like instruction translation in TCG.
- **Risks:** One case only; no boundary/polynomial variant coverage.
- **Study notes:** Comments clearly map operand columns to macro args.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_dextr.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_dextr.S)
- **Purpose:** Exhaustive shift-index sweep for `dextr` immediate and register forms.
- **Important symbols/config:** Cases `1..32` for immediate `0..31`, then `33..65` for register-controlled count.
- **Dependencies:** `TEST_D_DDI` and `TEST_D_DDD`.
- **Integration role:** Strong functional matrix for bit-extract/rotate-like behavior.
- **Risks:** Missing test number `50` in second block (likely harmless but traceability gap); no explicit out-of-range shift behavior.
- **Study notes:** This is the most comprehensive pattern file here; useful reference for exhaustive operand-space testing style.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_dvstep.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_dvstep.S)
- **Purpose:** Validate extended-register divide-step ops `dvstep` and `dvstep.u`.
- **Important symbols/config:** `TEST_E_ED` checks both hi/lo halves of `%e6`.
- **Dependencies:** E-register macros (`EREG_*`) and compare flow in `TEST_CASE_E`.
- **Integration role:** Exercises 64-bit intermediate/result instruction path.
- **Risks:** Narrow vector count; signed/unsigned corner semantics may still be under-covered.
- **Study notes:** Good example of `%e` register setup via paired `%d` loads.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_fadd.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_fadd.S)
- **Purpose:** Floating-point add correctness plus PSW flags/exceptions checks.
- **Important symbols/config:** 9 `add.f` cases with varied bit patterns (NaN-like, zeros, negatives), expected PSWs include `0x84000b80`, `0xc4000b80`, etc.
- **Dependencies:** Floating-point behavior in TriCore model and `TEST_D_DD_PSW`.
- **Integration role:** Core FP arithmetic regression coverage.
- **Risks:** Bit-pattern tests are opaque without decoded IEEE-754 intent annotations.
- **Study notes:** PSW deltas across cases are key for exception/flag validation.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_fmul.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_fmul.S)
- **Purpose:** Single-case `mul.f` with PSW check.
- **Important symbols/config:** One `TEST_D_DD_PSW`.
- **Dependencies:** Same FP+PSW path as `test_fadd.S`.
- **Integration role:** Basic FP multiply smoke/regression.
- **Risks:** Extremely limited coverage for rounding, overflow, denormals.
- **Study notes:** Candidate for expansion modeled after `test_fadd.S`.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_ftohp.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_ftohp.S)
- **Purpose:** Float32-to-half conversion output checks.
- **Important symbols/config:** 5 active `TEST_D_D(ftohp, ...)`; one PSW-check case commented out.
- **Dependencies:** Unary macro path.
- **Integration role:** Conversion instruction validation.
- **Risks:** Disabled PSW case suggests unresolved flag behavior or instability.
- **Study notes:** Active vectors cover infinities/zero/NaN-ish outputs by raw bits.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_ftoi.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_ftoi.S)
- **Purpose:** Float-to-signed-int conversion with PSW validation.
- **Important symbols/config:** 3 `TEST_D_D_PSW(ftoi, ...)`, all expecting result `0`.
- **Dependencies:** FP conversion semantics and PSW capture.
- **Integration role:** Checks exception/rounding/status interactions during integer conversion.
- **Risks:** Result uniformity (`0`) limits arithmetic-output confidence; mostly status-focused.
- **Study notes:** Compare with `ftou` for signed vs unsigned conversion behavior split.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_ftou.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_ftou.S)
- **Purpose:** Float-to-unsigned-int conversion result checks.
- **Important symbols/config:** 5 `TEST_D_D(ftou, ...)` vectors.
- **Dependencies:** Unary macro path; no explicit PSW checks.
- **Integration role:** Complements `ftoi` by validating unsigned conversion outputs.
- **Risks:** Lacks PSW assertions, so silent status regressions may pass.
- **Study notes:** Includes saturation-like output (`0xffffffff`) case.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_hptof.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_hptof.S)
- **Purpose:** Half-to-float conversion checks (`hptof`).
- **Important symbols/config:** 5 `TEST_D_D` vectors from mixed input patterns.
- **Dependencies:** Conversion opcode implementation.
- **Integration role:** Reverse-direction companion to `ftohp`.
- **Risks:** No PSW checks; input upper bits significance not documented.
- **Study notes:** Raw-value style mirrors other conversion tests; decode cases when investigating failures.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_imask.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_imask.S)
- **Purpose:** Verify `imask` producing 64-bit (`%e`) result from imm/reg/imm form.
- **Important symbols/config:** `TEST_E_IDI(imask, 1, hi=0x000f0000, lo=0x00050000, ...)`.
- **Dependencies:** E-register compare macro.
- **Integration role:** Covers mask-generation instruction semantics.
- **Risks:** Single vector cannot validate full positional/width space.
- **Study notes:** Operand comment block is clear and should be kept if expanding cases.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_insert.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_insert.S)
- **Purpose:** Broad `insert` coverage across multiple encoding forms.
- **Important symbols/config:** Uses `TEST_D_DIDI`, `TEST_D_DIII`, `TEST_D_DDII`, `TEST_D_DIE` (including `%e` source form).
- **Dependencies:** Several macro families and mixed immediate/register operand setups.
- **Integration role:** Good cross-form instruction-encoding/regression test.
- **Risks:** Inherits `TEST_D_DIDI` potential `rs2` load anomaly from macros.
- **Study notes:** Best file to study operand-form diversity for one mnemonic.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_ld_bu.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_ld_bu.S)
- **Purpose:** Byte unsigned load plus addressing mode side-effect checks.
- **Important symbols/config:** Local `.data test_data`; `TEST_LD(ld.bu, ...)` for pre-increment and post-increment forms.
- **Dependencies:** `TEST_LD` macro and address register tracking.
- **Integration role:** Validates both loaded value and updated address register behavior.
- **Risks:** Endianness/layout assumptions implicit in expected byte values.
- **Study notes:** Comments explicitly bind syntax (`[+AREG_ADDR]4`, `[AREG_ADDR+]4`) to increment mode semantics.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_ld_h.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_ld_h.S)
- **Purpose:** Halfword load checks with normal and SRO-like destination usage.
- **Important symbols/config:** `TEST_LD(ld.h, ...)` and `TEST_LD_SRO(ld.h, ...)`; shared `.data test_data`.
- **Dependencies:** `TEST_LD*` macros, especially `%d15` hardcoded in `TEST_LD_SRO`.
- **Integration role:** Covers sign extension and address result checks for halfword loads.
- **Risks:** SRO path register hardcoding may interfere if file grows with more live temps.
- **Study notes:** Case 1 expects sign-extended negative (`0xffffaffe`), useful for signed-load semantics.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_madd.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_madd.S)
- **Purpose:** Multiply-add family checks, including saturating unsigned variant.
- **Important symbols/config:** `madd` immediate form via `TEST_D_DDI_PSW`; `madds.u` ternary form via `TEST_D_DDD_PSW`; PSW expects `0x60000b80`.
- **Dependencies:** PSW-sensitive macro wrappers.
- **Integration role:** Arithmetic DSP-ish operation coverage with flag behavior.
- **Risks:** Few vectors; saturation boundaries only lightly sampled.
- **Study notes:** Includes line continuation style that appears throughout suite.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_msub.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_msub.S)
- **Purpose:** Multiply-subtract (`msub`, `msubs.u`) correctness and PSW checks.
- **Important symbols/config:** Immediate negatives (`-216`, `-200`) and saturating unsigned case.
- **Dependencies:** `TEST_D_DDI_PSW`, `TEST_D_DDD_PSW`.
- **Integration role:** Complements `madd` for subtract path and saturation behavior.
- **Risks:** Immediate encoding/sign-extension edge cases may differ across assemblers/ISA revisions.
- **Study notes:** Good spot to cross-check signed-immediate handling in decoder/translator.

### FILE: [sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_muls.S](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/tricore/asm/test_muls.S)
- **Purpose:** Saturating unsigned multiply (`muls.u`) with PSW outcomes.
- **Important symbols/config:** 2 `TEST_D_DD_PSW` cases, both expecting saturated `0xffffffff` with different PSWs (`0x78000b80`, `0x60000b80`).
- **Dependencies:** PSW-readback path.
- **Integration role:** Focused saturation+flag regression.
- **Risks:** Only saturation endpoints tested; non-saturating path absent.
- **Study notes:** Useful for distinguishing overflow/flag combinations when result value is identical.

