# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-subtract/test_msa_subsuu_s_d.c

Source group: `group-036947-3ae8d59728ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_msa_asub_s_b.c`
- **Purpose:** Validates MSA `ASUB_S.B` (absolute subtract on signed byte lanes) against fixed 128-bit expected vectors.
- **Key symbols/config:** `TEST_COUNT_TOTAL`; `instruction_name = "ASUB_S.B"`; `do_msa_ASUB_S_B(...)`; `b128_expect[TEST_COUNT_TOTAL][2]`.
- **Dependencies/integration:** Uses `wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`; run by QEMU TCG MIPS MSA integer-subtract test suite via `check_results_128`.
- **Risks/study notes:** Large literal oracle table is typo-prone; semantics are encoded in data rather than comments.

### `test_msa_asub_s_d.c`
- **Purpose:** Tests signed doubleword variant `ASUB_S.D`.
- **Key symbols/config:** `instruction_name = "ASUB_S.D"`, `do_msa_ASUB_S_D`, dual-loop over pattern and random vectors.
- **Dependencies/integration:** Same harness pattern; compares emulated instruction output to hardcoded lane-wise expected results.
- **Risks/study notes:** Good for regression detection, weak for maintainability because expected values are opaque.

### `test_msa_asub_s_h.c`
- **Purpose:** Tests `ASUB_S.H` (signed halfword lanes).
- **Key symbols/config:** `do_msa_ASUB_S_H`; fixed expected table includes both structured pattern cases and random cross-product cases.
- **Dependencies/integration:** Shared MSA wrappers/input fixtures + unified result checker.
- **Risks/study notes:** No generated oracle; updating semantics requires manual table refresh.

### `test_msa_asub_s_w.c`
- **Purpose:** Tests `ASUB_S.W` (signed word lanes).
- **Key symbols/config:** `do_msa_ASUB_S_W`, `instruction_name`, timing via `gettimeofday`.
- **Dependencies/integration:** Standard MSA test harness path under `tests/tcg/mips/user/ase/msa/int-subtract`.
- **Risks/study notes:** Timing is informational only; pass/fail is entirely oracle-table-driven.

### `test_msa_asub_u_b.c`
- **Purpose:** Validates `ASUB_U.B` (absolute subtract over unsigned byte interpretation).
- **Key symbols/config:** `do_msa_ASUB_U_B`; expected data shows unsigned-distance behavior signatures.
- **Dependencies/integration:** Same harness includes + `check_results_128`.
- **Risks/study notes:** Mixed pattern/random vectors improve coverage, but edge intent is implicit not documented.

### `test_msa_asub_u_d.c`
- **Purpose:** Tests `ASUB_U.D` unsigned doubleword absolute subtraction.
- **Key symbols/config:** `instruction_name = "ASUB_U.D"`, `do_msa_ASUB_U_D`.
- **Dependencies/integration:** Executes through wrapper abstraction, then compares to static expected table.
- **Risks/study notes:** Hard to audit correctness by inspection due to dense hex constants.

### `test_msa_asub_u_h.c`
- **Purpose:** Tests unsigned halfword absolute subtract, `ASUB_U.H`.
- **Key symbols/config:** `do_msa_ASUB_U_H`; table includes symmetric/self-subtract and asymmetric cases.
- **Dependencies/integration:** Same cross-product strategy over shared test vectors.
- **Risks/study notes:** Any upstream change to `b128_pattern`/`b128_random` invalidates table coupling.

### `test_msa_asub_u_w.c`
- **Purpose:** Tests `ASUB_U.W` behavior on unsigned word lanes.
- **Key symbols/config:** `do_msa_ASUB_U_W`; canonical harness layout.
- **Dependencies/integration:** Integrated as one instruction-specific executable in QEMU TCG tests.
- **Risks/study notes:** Coverage breadth is decent; intent traceability is low without per-case annotation.

### `test_msa_hsub_s_d.c`
- **Purpose:** Validates `HSUB_S.D` (signed halving-subtract semantics).
- **Key symbols/config:** `do_msa_HSUB_S_D`; expected table shows sign-extended half-difference style outputs.
- **Dependencies/integration:** Standard wrappers + shared checker.
- **Risks/study notes:** Semantics are non-obvious from code alone; this file is important as executable spec.

### `test_msa_hsub_s_h.c`
- **Purpose:** Tests signed halfword halving subtract `HSUB_S.H`.
- **Key symbols/config:** `do_msa_HSUB_S_H`; expected values include mixed positive/negative lane outcomes.
- **Dependencies/integration:** Same two-phase pattern/random execution.
- **Risks/study notes:** High sensitivity to arithmetic-right-shift/sign rules; table mistakes can masquerade as emulator bugs.

### `test_msa_hsub_s_w.c`
- **Purpose:** Tests `HSUB_S.W` signed word halving subtraction.
- **Key symbols/config:** `do_msa_HSUB_S_W`; expected vectors reflect widened/sign-aware intermediate behavior.
- **Dependencies/integration:** Fits common MSA subtract test scaffold.
- **Risks/study notes:** Complex expected constants warrant cross-check against ISA pseudocode when modifying.

### `test_msa_hsub_u_d.c`
- **Purpose:** Validates unsigned halving subtract `HSUB_U.D`.
- **Key symbols/config:** `do_msa_HSUB_U_D`; expected results show unsigned/borrow-sensitive half-difference patterns.
- **Dependencies/integration:** Standard checker and vector inputs.
- **Risks/study notes:** Easy to confuse with signed variant; keep signedness explicit in future notes/tools.

### `test_msa_hsub_u_h.c`
- **Purpose:** Tests `HSUB_U.H` on unsigned halfword lanes.
- **Key symbols/config:** `do_msa_HSUB_U_H`; deterministic oracle table.
- **Dependencies/integration:** Shared MSA test infra.
- **Risks/study notes:** Similar shape to signed file; only data differentiates semantics.

### `test_msa_hsub_u_w.c`
- **Purpose:** Tests `HSUB_U.W` unsigned word halving subtract.
- **Key symbols/config:** `do_msa_HSUB_U_W`; same loop/index scheme for result placement.
- **Dependencies/integration:** One instruction target in integer-subtract family.
- **Risks/study notes:** Indexing math is correct but repetitive across files; generator-based tests could reduce drift.

### `test_msa_subs_s_b.c`
- **Purpose:** Validates signed saturating subtract `SUBS_S.B`.
- **Key symbols/config:** `do_msa_SUBS_S_B`; expected table includes byte-lane saturation endpoints (e.g., `0x7f`/`0x80` patterns).
- **Dependencies/integration:** Uses shared inputs/checker framework.
- **Risks/study notes:** Saturation corner cases are critical; table is the primary spec artifact here.

### `test_msa_subs_s_d.c`
- **Purpose:** Tests signed saturating subtract `SUBS_S.D`.
- **Key symbols/config:** `do_msa_SUBS_S_D`; explicit `INT64_MIN/INT64_MAX`-like clamp signatures appear in expected data.
- **Dependencies/integration:** Same harness lifecycle: reset -> execute -> check.
- **Risks/study notes:** High-value regression test for overflow handling in 64-bit lanes.

### `test_msa_subs_s_h.c`
- **Purpose:** Tests signed saturating subtract for halfword lanes, `SUBS_S.H`.
- **Key symbols/config:** `do_msa_SUBS_S_H`; expected vectors show `0x7fff/0x8000` style saturation.
- **Dependencies/integration:** Harness-consistent and ISA-specific only by wrapper call + oracle.
- **Risks/study notes:** Signed saturation semantics are easy to break with type-casting bugs in TCG.

### `test_msa_subs_s_w.c`
- **Purpose:** Tests signed saturating subtract `SUBS_S.W`.
- **Key symbols/config:** `do_msa_SUBS_S_W`; expected values include `0x7fffffff/0x80000000` saturation boundaries.
- **Dependencies/integration:** Integrated with standard MSA subtract test runner.
- **Risks/study notes:** Good detector for 32-bit overflow saturation regressions.

### `test_msa_subs_u_b.c`
- **Purpose:** Validates unsigned saturating subtract `SUBS_U.B` (floor at zero).
- **Key symbols/config:** `do_msa_SUBS_U_B`; many zeroed lanes in expected output reflect underflow clamping.
- **Dependencies/integration:** Uses shared pattern/random vector matrices.
- **Risks/study notes:** Strong underflow coverage; less explicit about max-range behavior documentation.

### `test_msa_subs_u_d.c`
- **Purpose:** Tests `SUBS_U.D` unsigned saturating subtract on 64-bit lanes.
- **Key symbols/config:** `do_msa_SUBS_U_D`; expected table contains many `0` outputs where subtraction would underflow.
- **Dependencies/integration:** Same infrastructure and pass/fail contract.
- **Risks/study notes:** Distinguishing wraparound vs saturation is the core regression target.

### `test_msa_subs_u_h.c`
- **Purpose:** Tests `SUBS_U.H` behavior.
- **Key symbols/config:** `do_msa_SUBS_U_H`; expected lanes demonstrate unsigned floor semantics at halfword width.
- **Dependencies/integration:** Canonical test file template reused.
- **Risks/study notes:** Dense oracles make reviewer verification difficult; comments for representative vectors would help.

### `test_msa_subs_u_w.c`
- **Purpose:** Tests unsigned saturating word subtract, `SUBS_U.W`.
- **Key symbols/config:** `do_msa_SUBS_U_W`; expected includes zero-clamped and non-clamped cases.
- **Dependencies/integration:** Same MSA harness path and checker.
- **Risks/study notes:** Reliable for TCG correctness; brittle for manual edits.

### `test_msa_subsus_u_b.c`
- **Purpose:** Validates mixed signed/unsigned saturating subtract variant `SUBSUS_U.B`.
- **Key symbols/config:** `do_msa_SUBSUS_U_B`; expected values show strong saturation effects (`0xff`, `0x00`, mixed).
- **Dependencies/integration:** Shared test scaffold, instruction-specific oracle.
- **Risks/study notes:** Semantics are least self-explanatory in this family; keep ISA reference close when changing.

### `test_msa_subsus_u_d.c`
- **Purpose:** Tests `SUBSUS_U.D` mixed-mode subtraction/saturation for 64-bit lanes.
- **Key symbols/config:** `do_msa_SUBSUS_U_D`; table includes extreme clamp outcomes plus normal arithmetic cases.
- **Dependencies/integration:** Same wrapper/check_results integration.
- **Risks/study notes:** Very easy to misinterpret without ISA pseudocode; good candidate for generated expected data.

### `test_msa_subsus_u_h.c`
- **Purpose:** Tests `SUBSUS_U.H`.
- **Key symbols/config:** `do_msa_SUBSUS_U_H`; expected data indicates halfword mixed-sign saturation behavior.
- **Dependencies/integration:** Standardized file shape and execution flow.
- **Risks/study notes:** Similarity to nearby files increases copy/paste risk in maintenance.

### `test_msa_subsus_u_w.c`
- **Purpose:** Tests `SUBSUS_U.W` mixed signed/unsigned saturation on word lanes.
- **Key symbols/config:** `do_msa_SUBSUS_U_W`; expected combines regular differences with saturated endpoints.
- **Dependencies/integration:** Same two nested input-space sweeps.
- **Risks/study notes:** Correctness is oracle-driven; missing inline rationale for unusual vectors.

### `test_msa_subsuu_s_b.c`
- **Purpose:** Validates `SUBSUU_S.B` (signed-saturating result for unsigned-unsigned subtract form).
- **Key symbols/config:** `do_msa_SUBSUU_S_B`; expected prominently uses signed byte saturation limits (`0x7f/0x80` patterns).
- **Dependencies/integration:** Shared MSA wrappers + 128-bit check utility.
- **Risks/study notes:** Mixed-mode name is non-intuitive; table is crucial semantic ground truth.

### `test_msa_subsuu_s_d.c`
- **Purpose:** Tests `SUBSUU_S.D` at doubleword width.
- **Key symbols/config:** `do_msa_SUBSUU_S_D`; expected shows frequent `INT64` saturation boundaries.
- **Dependencies/integration:** Same harness contract as peers.
- **Risks/study notes:** High-value for catching signed clamp regressions from unsigned inputs.

### `test_msa_subsuu_s_h.c`
- **Purpose:** Tests `SUBSUU_S.H`.
- **Key symbols/config:** `do_msa_SUBSUU_S_H`; expected includes `0x7fff/0x8000`-style saturation artifacts.
- **Dependencies/integration:** Common pattern/random cross-product execution.
- **Risks/study notes:** Hard to review manually; semantic comments for boundary rows would improve auditability.

### `test_msa_subsuu_s_w.c`
- **Purpose:** Tests `SUBSUU_S.W`.
- **Key symbols/config:** `do_msa_SUBSUU_S_W`; expected includes `0x7fffffff/0x80000000` boundaries.
- **Dependencies/integration:** Shares all harness components with only instruction wrapper/oracle changed.
- **Risks/study notes:** Strong coverage of mixed-mode overflow behavior, but poor readability of raw constants.

### `test_msa_subv_b.c`
- **Purpose:** Validates baseline vector subtract `SUBV.B` (non-saturating lane subtract).
- **Key symbols/config:** `do_msa_SUBV_B`; expected demonstrates modular wraparound behavior on byte lanes.
- **Dependencies/integration:** Standard MSA test harness.
- **Risks/study notes:** Useful baseline to contrast with `SUBS*` files; easier semantics but still opaque oracle.

### `test_msa_subv_d.c`
- **Purpose:** Tests plain doubleword vector subtract `SUBV.D`.
- **Key symbols/config:** `do_msa_SUBV_D`; expected matches wraparound 64-bit subtraction behavior.
- **Dependencies/integration:** Same runner/checker sequence.
- **Risks/study notes:** Distinguish from `SUBS_S.D` when diagnosing failures (wrap vs saturate).

### `test_msa_subv_h.c`
- **Purpose:** Tests `SUBV.H` lane-wise halfword subtraction without saturation.
- **Key symbols/config:** `do_msa_SUBV_H`; expected values include wraparound outcomes.
- **Dependencies/integration:** Same include set and execution structure.
- **Risks/study notes:** Similar to `SUBV.W/B/D`; consistency makes generator-driven maintenance attractive.

### `test_msa_subv_w.c`
- **Purpose:** Tests `SUBV.W` word-lane non-saturating subtraction.
- **Key symbols/config:** `do_msa_SUBV_W`; deterministic expected table across pattern/random input matrix.
- **Dependencies/integration:** Part of integer-subtract instruction coverage block for MSA TCG tests.
- **Risks/study notes:** Last in this group; good sentinel for generic subtract pipeline regressions across widths.



