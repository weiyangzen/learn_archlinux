# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_hadd_s_d.c

Source group: `group-036939-e08dbf895ce8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_add_a_b.c`
- **Purpose:** Verifies MSA `ADD_A.B` against a fixed 128-bit oracle table across patterned and random input pairs.
- **Important symbols/configuration:** `TEST_COUNT_TOTAL`; `instruction_name = "ADD_A.B"`; `do_msa_ADD_A_B(...)`; `b128_expect[TEST_COUNT_TOTAL][2]`.
- **Dependencies:** `wrappers_msa.h` (instruction wrapper + register reset), `test_inputs_128.h` (input vectors/counts), `test_utils_128.h` (`check_results_128`).
- **Integration role:** One TCG conformance unit in MIPS/MSA integer-add coverage; same harness style used repo-wide.
- **Risks / study notes:** Oracle is large/manual and brittle; lane-order/endianness mistakes are easy to miss. Compare with `ADD_A.H/W/D` and `ADDS_A.B` to isolate saturation vs non-saturation behavior.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_add_a_d.c`
- **Purpose:** Tests `ADD_A.D` (64-bit lanes) using deterministic expected vectors.
- **Important symbols/configuration:** `instruction_name = "ADD_A.D"`; `do_msa_ADD_A_D`; same `TEST_COUNT_TOTAL` matrix strategy.
- **Dependencies:** Same shared MSA wrapper/input/check headers.
- **Integration role:** Width-variant companion to other `ADD_A.*` tests, ensuring 64-bit lane semantics are covered.
- **Risks / study notes:** High duplication with sibling files can hide copy/paste oracle errors; good candidate for generated expectations or meta-tests.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_add_a_h.c`
- **Purpose:** Validates `ADD_A.H` using 16-bit lane oracle data.
- **Important symbols/configuration:** `do_msa_ADD_A_H`; `instruction_name = "ADD_A.H"`; timing via `gettimeofday`.
- **Dependencies:** Shared MSA test harness headers and static input banks.
- **Integration role:** Middle-width coverage for absolute-add family.
- **Risks / study notes:** 16-bit lane packing patterns can obscure per-lane intent; cross-check edge lanes against `ADDS_A.H` for saturation boundaries.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_add_a_w.c`
- **Purpose:** Checks `ADD_A.W` correctness with fixed expected outputs.
- **Important symbols/configuration:** `do_msa_ADD_A_W`; oracle table includes both pattern×pattern and random×random results.
- **Dependencies:** Same wrapper/input/utils trio.
- **Integration role:** 32-bit-lane member of `ADD_A` test set.
- **Risks / study notes:** Similar structure to many files means logic bugs are unlikely here; primary failure mode is incorrect oracle entries.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_a_b.c`
- **Purpose:** Tests saturating absolute-add variant `ADDS_A.B`.
- **Important symbols/configuration:** `instruction_name = "ADDS_A.B"`; `do_msa_ADDS_A_B`; expected table shows frequent `0x7f` saturation.
- **Dependencies:** Shared MSA headers and static vectors.
- **Integration role:** Confirms byte-lane saturation behavior for `_A` family.
- **Risks / study notes:** Saturation-heavy oracle is good for overflow paths, but depends on precomputed constants being correct.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_a_d.c`
- **Purpose:** Validates `ADDS_A.D` with signed-positive saturation behavior (`0x7fffffffffffffff` visible in oracle).
- **Important symbols/configuration:** `do_msa_ADDS_A_D`; `instruction_name = "ADDS_A.D"`.
- **Dependencies:** Same common harness.
- **Integration role:** 64-bit saturation coverage for absolute-add-saturating instruction.
- **Risks / study notes:** Edge-case correctness is oracle-driven; failures often require lane-level diff tooling to diagnose quickly.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_a_h.c`
- **Purpose:** Checks `ADDS_A.H` expected saturating results (`0x7fff` patterns).
- **Important symbols/configuration:** `do_msa_ADDS_A_H`; static `b128_expect`.
- **Dependencies:** Shared wrapper/input/check utilities.
- **Integration role:** 16-bit saturating absolute-add test.
- **Risks / study notes:** Easy to confuse with `ADDS_S.H`; this file specifically tracks `_A` variant behavior.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_a_w.c`
- **Purpose:** Verifies `ADDS_A.W` across exhaustive pair matrix for provided short input sets.
- **Important symbols/configuration:** `do_msa_ADDS_A_W`; expected saturation to `0x7fffffff`.
- **Dependencies:** Standard MSA test includes and shared input arrays.
- **Integration role:** 32-bit lane counterpart in `ADDS_A` suite.
- **Risks / study notes:** Saturation boundaries are central; compare failures with `ADD_A.W` to distinguish arithmetic vs saturation bugs.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_s_b.c`
- **Purpose:** Tests signed saturating add `ADDS_S.B`.
- **Important symbols/configuration:** `do_msa_ADDS_S_B`; oracle includes both `0x7f` and `0x80` limits.
- **Dependencies:** Shared wrappers, inputs, checker.
- **Integration role:** Byte-lane signed saturation regression for MSA add group.
- **Risks / study notes:** Signed-boundary behavior is nuanced; lane overflow direction must be validated carefully.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_s_d.c`
- **Purpose:** Validates `ADDS_S.D` signed saturation for 64-bit lanes.
- **Important symbols/configuration:** `do_msa_ADDS_S_D`; expected values include `INT64_MIN/INT64_MAX`.
- **Dependencies:** Same three common include files.
- **Integration role:** High-width signed-saturating add validation.
- **Risks / study notes:** Critical for TCG correctness around 64-bit signed overflow; oracle maintenance risk remains high.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_s_h.c`
- **Purpose:** Checks `ADDS_S.H` signed saturation behavior (`0x7fff`/`0x8000` limits).
- **Important symbols/configuration:** `do_msa_ADDS_S_H`; fixed 128-bit expected matrix.
- **Dependencies:** Shared MSA test harness includes.
- **Integration role:** 16-bit signed saturating add coverage.
- **Risks / study notes:** Halfword lane packing can hide per-lane sign issues; diffing at lane granularity is recommended.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_s_w.c`
- **Purpose:** Tests `ADDS_S.W` signed saturation for 32-bit lanes.
- **Important symbols/configuration:** `do_msa_ADDS_S_W`; expected includes `0x7fffffff` and `0x80000000`.
- **Dependencies:** Shared wrapper/input/util headers.
- **Integration role:** 32-bit signed-saturating add member of suite.
- **Risks / study notes:** Very similar shape to `.H/.D`; automation could reduce copy/paste oracle drift.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_u_b.c`
- **Purpose:** Validates unsigned saturating add `ADDS_U.B`.
- **Important symbols/configuration:** `do_msa_ADDS_U_B`; many oracle entries saturate to `0xff`.
- **Dependencies:** Standard MSA unit-test support headers.
- **Integration role:** Byte-lane unsigned saturation behavior check.
- **Risks / study notes:** Distinguishing unsigned saturation from signed forms is key; compare with `ADDS_S.B`.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_u_d.c`
- **Purpose:** Tests `ADDS_U.D` unsigned saturation on 64-bit lanes.
- **Important symbols/configuration:** `do_msa_ADDS_U_D`; frequent `0xffffffffffffffff` in expectations.
- **Dependencies:** Shared wrappers/input vectors/result checker.
- **Integration role:** 64-bit unsigned saturating add coverage.
- **Risks / study notes:** Large saturation plateaus reduce sensitivity to subtle arithmetic bugs in non-overflow ranges.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_u_h.c`
- **Purpose:** Verifies `ADDS_U.H` behavior for 16-bit unsigned lane saturation.
- **Important symbols/configuration:** `do_msa_ADDS_U_H`; oracle shows `0xffff` clamp patterns.
- **Dependencies:** Common MSA test includes.
- **Integration role:** Halfword unsigned-saturating add test.
- **Risks / study notes:** Cross-check with `ADDS_U.W/D` for consistent saturation semantics across widths.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_adds_u_w.c`
- **Purpose:** Validates `ADDS_U.W` unsigned saturation (`0xffffffff` limits).
- **Important symbols/configuration:** `do_msa_ADDS_U_W`; shared loop topology and total-count macro.
- **Dependencies:** Same harness headers.
- **Integration role:** Word-lane unsigned-saturating add conformance test.
- **Risks / study notes:** Heavy oracle duplication; if one width’s oracle-generation logic was wrong, siblings may share the flaw.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_addv_b.c`
- **Purpose:** Tests vector add `ADDV.B` (non-saturating lane-wise add behavior reflected in oracle).
- **Important symbols/configuration:** `do_msa_ADDV_B`; `instruction_name = "ADDV.B"`.
- **Dependencies:** Standard wrappers/input/checker.
- **Integration role:** Baseline byte-lane vector-add behavior used as contrast to saturating variants.
- **Risks / study notes:** Signed/unsigned interpretation isn’t explicit in code; rely on oracle and ISA docs when debugging mismatches.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_addv_d.c`
- **Purpose:** Validates `ADDV.D` vector add on 64-bit lanes.
- **Important symbols/configuration:** `do_msa_ADDV_D`; static expected table.
- **Dependencies:** Same shared test framework pieces.
- **Integration role:** High-width coverage for non-saturating vector add.
- **Risks / study notes:** 64-bit wrapping arithmetic can be mistaken for saturation in triage; compare against `ADDS_*` tests.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_addv_h.c`
- **Purpose:** Checks `ADDV.H` lane-wise add correctness.
- **Important symbols/configuration:** `do_msa_ADDV_H`; patterned/random matrix structure unchanged.
- **Dependencies:** Common include set.
- **Integration role:** 16-bit non-saturating add variant in add group.
- **Risks / study notes:** Endianness/lane-order errors often surface first in mixed-pattern rows near index boundaries.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_addv_w.c`
- **Purpose:** Tests `ADDV.W` word-lane vector add.
- **Important symbols/configuration:** `do_msa_ADDV_W`; timing + `check_results_128`.
- **Dependencies:** Wrapper/input/util headers as in all peers.
- **Integration role:** Completes `ADDV` width matrix (`B/H/W/D`).
- **Risks / study notes:** Same skeleton everywhere; failures are usually instruction implementation issues or oracle drift, not harness logic.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_hadd_s_d.c`
- **Purpose:** Validates signed halving-add `HADD_S.D` using fixed oracles.
- **Important symbols/configuration:** `do_msa_HADD_S_D`; result tables show sign-extension-sensitive outputs.
- **Dependencies:** Shared MSA test headers.
- **Integration role:** Covers signed halving-add semantics for 64-bit lanes.
- **Risks / study notes:** `HADD_*` semantics are harder to eyeball than simple add/saturate; ISA-reference cross-check is important during debugging.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_hadd_s_h.c`
- **Purpose:** Tests `HADD_S.H` signed halving-add at 16-bit granularity.
- **Important symbols/configuration:** `do_msa_HADD_S_H`; expected values exhibit sign-aware reduced-sum behavior.
- **Dependencies:** Same wrapper/input/check infrastructure.
- **Integration role:** Halfword signed-halving add member of the `HADD_S` set.
- **Risks / study notes:** Packed halfword expectations are dense; lane-by-lane decode tooling helps verify failures quickly.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_hadd_s_w.c`
- **Purpose:** Verifies `HADD_S.W` signed halving-add on 32-bit lanes.
- **Important symbols/configuration:** `do_msa_HADD_S_W`; same pattern/random cross-product execution.
- **Dependencies:** Common MSA testing headers.
- **Integration role:** Word-width coverage for signed `HADD`.
- **Risks / study notes:** Oracle includes many mixed-sign cases; good stress for arithmetic-right-shift/sign behavior in TCG backend.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_hadd_u_d.c`
- **Purpose:** Validates unsigned halving-add `HADD_U.D`.
- **Important symbols/configuration:** `do_msa_HADD_U_D`; expectations are non-negative and include upper-bit carry effects.
- **Dependencies:** Shared wrappers/input vectors/result checker.
- **Integration role:** Unsigned 64-bit halving-add coverage.
- **Risks / study notes:** Easy to confuse with signed variant during analysis; pair failures with `HADD_S.D` to isolate sign-handling bugs.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_hadd_u_h.c`
- **Purpose:** Tests `HADD_U.H` unsigned halving-add for halfword lanes.
- **Important symbols/configuration:** `do_msa_HADD_U_H`; oracle has many `0x01xx` style values showing unsigned half-sum range.
- **Dependencies:** Same common include stack.
- **Integration role:** 16-bit unsigned halving-add test in MSA int-add suite.
- **Risks / study notes:** Unsigned lane interpretation is crucial; signed decoding of expected data will mislead triage.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-add/test_msa_hadd_u_w.c`
- **Purpose:** Checks `HADD_U.W` correctness for 32-bit lanes.
- **Important symbols/configuration:** `do_msa_HADD_U_W`; `TEST_COUNT_TOTAL` combines pattern and random pair grids.
- **Dependencies:** `wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`.
- **Integration role:** Completes unsigned `HADD` width coverage and rounds out this `int-add` subgroup.
- **Risks / study notes:** Entire file family is data-heavy; long-term maintainability would improve with generated expected vectors plus per-instruction property checks.

