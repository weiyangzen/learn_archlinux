# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_clt_u_w.c

Source group: `group-036941-46eee374162b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_ceq_b.c`
- **Purpose:** Validates MSA `CEQ.B` (byte-wise equality compare) via deterministic pattern+random vector pairs.
- **Key symbols/config:** `TEST_COUNT_TOTAL`; `instruction_name = "CEQ.B"`; `do_msa_CEQ_B(...)`; `b128_expect[...][2]` stores 128-bit masks as two `uint64_t`s.
- **Dependencies:** `wrappers_msa.h` (instruction wrapper + register reset), `test_inputs_128.h` (pattern/random vectors + counts), `test_utils_128.h` (`check_results_128`).
- **Integration role:** One leaf test in QEMU TCG MIPS MSA int-compare suite; emits pass/fail through common checker.
- **Risks/study notes:** Mostly all-ones on self-compare and all-zeros otherwise; if input corpus changes, this static expectation table must be regenerated.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_ceq_d.c`
- **Purpose:** Tests `CEQ.D` (64-bit lane equality compare) with same harness shape.
- **Key symbols/config:** `instruction_name = "CEQ.D"`; `do_msa_CEQ_D(...)`; static `b128_expect`.
- **Dependencies:** Same shared MSA wrapper/input/check headers.
- **Integration role:** Confirms `.D` variant semantics against TCG-generated behavior.
- **Risks/study notes:** Expect table is effectively the same structure as other `CEQ.*` files; high copy/paste coupling risk across width variants.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_ceq_h.c`
- **Purpose:** Tests `CEQ.H` (16-bit lane equality compare).
- **Key symbols/config:** `instruction_name = "CEQ.H"`; `do_msa_CEQ_H(...)`; two nested loops over pattern then random sets.
- **Dependencies:** Shared MSA test framework headers.
- **Integration role:** Width-specific equality validation in int-compare group.
- **Risks/study notes:** Static expected mask table encodes full truth table for selected corpus; brittle if test vectors are edited.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_ceq_w.c`
- **Purpose:** Tests `CEQ.W` (32-bit lane equality compare).
- **Key symbols/config:** `instruction_name = "CEQ.W"`; `do_msa_CEQ_W(...)`; runtime timer used only for report metadata.
- **Dependencies:** Same shared wrapper/input/result-check utility.
- **Integration role:** Completes `CEQ` width coverage (`B/H/W/D`) in suite.
- **Risks/study notes:** Equality tests are low-entropy (many full-zero/full-one masks); may miss nuanced per-lane edge cases unless input corpus is rich.

---

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_cle_s_b.c`
- **Purpose:** Validates signed less-or-equal byte compare `CLE_S.B`.
- **Key symbols/config:** `instruction_name = "CLE_S.B"`; `do_msa_CLE_S_B(...)`; expected table includes mixed per-byte masks (`0x00ff...`) not just all-ones/zeros.
- **Dependencies:** Shared wrapper/input/check framework.
- **Integration role:** Exercises signed ordering behavior at byte granularity.
- **Risks/study notes:** Correctness depends on signed interpretation of byte lanes; mask endianness/lane-order misunderstandings are a common failure mode.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_cle_s_d.c`
- **Purpose:** Tests signed less-or-equal on 64-bit lanes (`CLE_S.D`).
- **Key symbols/config:** `instruction_name = "CLE_S.D"`; `do_msa_CLE_S_D(...)`; expected masks often half-128-bit true/false due 2-lane width.
- **Dependencies:** Same harness headers and checker.
- **Integration role:** Signed compare validation for `.D` variant in TCG user-mode test matrix.
- **Risks/study notes:** Two-lane outputs make lane-position mistakes obvious but also easy to misread when debugging hex masks.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_cle_s_h.c`
- **Purpose:** Tests signed less-or-equal halfword compare `CLE_S.H`.
- **Key symbols/config:** `instruction_name = "CLE_S.H"`; `do_msa_CLE_S_H(...)`; expected masks show 16-bit lane truth patterns.
- **Dependencies:** Common MSA test includes.
- **Integration role:** Mid-width signed compare coverage between byte and word/dword tests.
- **Risks/study notes:** Useful for spotting sign-extension bugs in translator/JIT logic because halfword sign boundaries are explicit.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_cle_s_w.c`
- **Purpose:** Validates signed less-or-equal word compare `CLE_S.W`.
- **Key symbols/config:** `instruction_name = "CLE_S.W"`; `do_msa_CLE_S_W(...)`; expected outputs contain 32-bit-lane mask partitions.
- **Dependencies:** Shared headers/utilities.
- **Integration role:** Confirms `.W` signed ordering semantics.
- **Risks/study notes:** Compare with `CLT_S.W`: equality lanes should flip from false (`CLT`) to true (`CLE`) and this pairing is a good consistency check.

---

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_cle_u_b.c`
- **Purpose:** Tests unsigned less-or-equal byte compare `CLE_U.B`.
- **Key symbols/config:** `instruction_name = "CLE_U.B"`; `do_msa_CLE_U_B(...)`; rich per-byte expected masks.
- **Dependencies:** Same wrappers/input/check helpers.
- **Integration role:** Unsigned byte-ordering coverage in int-compare suite.
- **Risks/study notes:** Diverges from signed case on high-bit bytes (`>=0x80`); important for catching signedness regressions.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_cle_u_d.c`
- **Purpose:** Validates unsigned less-or-equal for 64-bit lanes (`CLE_U.D`).
- **Key symbols/config:** `instruction_name = "CLE_U.D"`; `do_msa_CLE_U_D(...)`; expected table alternates lane-wise full masks.
- **Dependencies:** Shared harness components.
- **Integration role:** Ensures unsigned 64-bit compare semantics in TCG backend.
- **Risks/study notes:** Signed/unsigned confusion at 64-bit boundary can silently pass smaller-width tests; this file is the guard for that class.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_cle_u_h.c`
- **Purpose:** Tests unsigned less-or-equal halfword compare `CLE_U.H`.
- **Key symbols/config:** `instruction_name = "CLE_U.H"`; `do_msa_CLE_U_H(...)`; mixed 16-bit lane mask patterns.
- **Dependencies:** Common MSA test utilities.
- **Integration role:** Unsigned halfword ordering coverage.
- **Risks/study notes:** Pattern/random mix helps cover both monotonic and irregular ordering cases without external oracle generation.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_cle_u_w.c`
- **Purpose:** Validates unsigned less-or-equal word compare `CLE_U.W`.
- **Key symbols/config:** `instruction_name = "CLE_U.W"`; `do_msa_CLE_U_W(...)`; 32-bit lane mask expectations.
- **Dependencies:** Same shared test headers.
- **Integration role:** Unsigned `.W` comparator validation in QEMU’s MSA test grid.
- **Risks/study notes:** Equality handling should match `CLT_U.W` delta (only equal lanes differ); good cross-file sanity check.

---

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_clt_s_b.c`
- **Purpose:** Tests signed strict-less-than byte compare `CLT_S.B`.
- **Key symbols/config:** `instruction_name = "CLT_S.B"`; `do_msa_CLT_S_B(...)`; diagonal/self-compare entries are zero masks (strictness).
- **Dependencies:** Shared MSA wrappers, inputs, checker.
- **Integration role:** Signed strict ordering at byte level.
- **Risks/study notes:** Natural paired oracle with `CLE_S.B`: `CLT` should equal `CLE` except equality lanes cleared.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_clt_s_d.c`
- **Purpose:** Validates signed strict-less-than dword compare `CLT_S.D`.
- **Key symbols/config:** `instruction_name = "CLT_S.D"`; `do_msa_CLT_S_D(...)`; two-lane mask expectations.
- **Dependencies:** Same shared harness.
- **Integration role:** Guards strict signed 64-bit comparator translation.
- **Risks/study notes:** Especially sensitive to edge values around `INT64_MIN/INT64_MAX` if present in input corpus.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_clt_s_h.c`
- **Purpose:** Tests signed strict-less-than halfword compare `CLT_S.H`.
- **Key symbols/config:** `instruction_name = "CLT_S.H"`; `do_msa_CLT_S_H(...)`; expected masks are lane-granular 16-bit truth values.
- **Dependencies:** Common MSA test framework headers.
- **Integration role:** Signed `.H` strict compare coverage.
- **Risks/study notes:** Copy/paste structure across files makes wrapper-name mismatch a maintenance hazard (manual review point).

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_clt_s_w.c`
- **Purpose:** Validates signed strict-less-than word compare `CLT_S.W`.
- **Key symbols/config:** `instruction_name = "CLT_S.W"`; `do_msa_CLT_S_W(...)`; static expected mask matrix.
- **Dependencies:** Same includes and checker path.
- **Integration role:** Signed `.W` strict compare in TCG regression set.
- **Risks/study notes:** Equality cases must be false by definition; compare against `CLE_S.W` for quick regression triage.

---

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_clt_u_b.c`
- **Purpose:** Tests unsigned strict-less-than byte compare `CLT_U.B`.
- **Key symbols/config:** `instruction_name = "CLT_U.B"`; `do_msa_CLT_U_B(...)`; expected byte-lane masks reflect unsigned ordering.
- **Dependencies:** Shared wrappers/input vectors/result checker.
- **Integration role:** Unsigned byte strict compare validation.
- **Risks/study notes:** High-bit byte behavior (`0x80..0xFF`) is primary distinction from signed variant and key bug surface.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_clt_u_d.c`
- **Purpose:** Validates unsigned strict-less-than dword compare `CLT_U.D`.
- **Key symbols/config:** `instruction_name = "CLT_U.D"`; `do_msa_CLT_U_D(...)`; two 64-bit lane result masks.
- **Dependencies:** Same test harness headers.
- **Integration role:** Unsigned 64-bit strict compare checkpoint in MSA suite.
- **Risks/study notes:** Should differ from `CLE_U.D` only where inputs are equal; this relation is useful for auditing table consistency.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_clt_u_h.c`
- **Purpose:** Tests unsigned strict-less-than halfword compare `CLT_U.H`.
- **Key symbols/config:** `instruction_name = "CLT_U.H"`; `do_msa_CLT_U_H(...)`; static 16-bit-lane mask oracle.
- **Dependencies:** Common wrappers/inputs/checker.
- **Integration role:** Unsigned `.H` strict comparator regression test.
- **Risks/study notes:** Dense hardcoded oracle is reliable but hard to regenerate manually; tooling support would reduce maintenance risk.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-compare/test_msa_clt_u_w.c`
- **Purpose:** Validates unsigned strict-less-than word compare `CLT_U.W`.
- **Key symbols/config:** `instruction_name = "CLT_U.W"`; `do_msa_CLT_U_W(...)`; 32-bit lane strict comparison masks.
- **Dependencies:** Same shared includes and `check_results_128`.
- **Integration role:** Final unsigned strict compare width variant in this group.
- **Risks/study notes:** Entire file follows generated-template style; broad structural uniformity is good for coverage, but increases chance of synchronized mistakes across many files if generator/oracle is wrong.

