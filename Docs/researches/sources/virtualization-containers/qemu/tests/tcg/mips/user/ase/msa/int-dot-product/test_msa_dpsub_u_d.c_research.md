# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-dot-product/test_msa_dpsub_u_d.c

Source group: `group-036943-5d85d71ddb2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_msa_dotp_s_d.c`
- **Purpose:** Validates MSA `DOTP_S.D` (signed dot-product, D-lane form) against fixed 128-bit golden outputs.
- **Key symbols/config:** `TEST_COUNT_TOTAL = pattern^2 + random^2`; `instruction_name = "DOTP_S.D"`; `b128_expect` is the oracle.
- **Dependencies:** `wrappers_msa.h` (`do_msa_DOTP_S_D`, `reset_msa_registers`), `test_inputs_128.h` (`b128_pattern`, `b128_random`, input counts), `test_utils_128.h` (`check_results_128`).
- **Integration role:** One TCG conformance test binary in QEMU’s MIPS/MSA int-dot-product suite.
- **Risks/study notes:** Coverage is data-driven (fixed vectors), so correctness depends on wrapper semantics and expected table quality; timing (`gettimeofday`) is observational, not pass/fail logic.

### `test_msa_dotp_s_h.c`
- **Purpose:** Golden-vector test for signed halfword variant `DOTP_S.H`.
- **Key symbols/config:** Same harness shape as other DOTP tests; `instruction_name = "DOTP_S.H"`; two nested loops for pattern set + random set.
- **Dependencies:** Same shared MSA wrapper/input/check headers; wrapper call is `do_msa_DOTP_S_H`.
- **Integration role:** Checks signed 16-bit-lane dot-product behavior in QEMU TCG.
- **Risks/study notes:** Good lane-level numeric stress in `b128_expect`; no explicit edge-case generation beyond provided datasets.

### `test_msa_dotp_s_w.c`
- **Purpose:** Verifies signed word variant `DOTP_S.W`.
- **Key symbols/config:** `TEST_COUNT_TOTAL` uses pattern and random cartesian products; expected outputs in `uint64_t[...][2]`.
- **Dependencies:** Wrapper `do_msa_DOTP_S_W` plus common reset/check helpers.
- **Integration role:** Confirms 32-bit signed dot-product execution path.
- **Risks/study notes:** Deterministic regression guard; does not independently validate intermediate lane math (only final packed result).

### `test_msa_dotp_u_d.c`
- **Purpose:** Validates unsigned `DOTP_U.D`.
- **Key symbols/config:** Unsigned oracle table differs materially from signed tests; same loop/indexing structure.
- **Dependencies:** `do_msa_DOTP_U_D`, common inputs/check utilities.
- **Integration role:** Ensures unsigned multiply-accumulate interpretation is honored in D-width form.
- **Risks/study notes:** Signed/unsigned confusion is the main implementation risk this test guards against.

### `test_msa_dotp_u_h.c`
- **Purpose:** Checks unsigned halfword dot-product `DOTP_U.H`.
- **Key symbols/config:** `instruction_name = "DOTP_U.H"`; fixed expected table captures lane packing/order.
- **Dependencies:** `do_msa_DOTP_U_H`, shared MSA test scaffold.
- **Integration role:** Coverage point for unsigned 16-bit element behavior.
- **Risks/study notes:** Relies on precomputed vectors; if vector-generation method had bugs, regressions could be masked.

### `test_msa_dotp_u_w.c`
- **Purpose:** Verifies unsigned word dot-product `DOTP_U.W`.
- **Key symbols/config:** Standard two-phase (pattern/random) looping; `b128_result` vs `b128_expect`.
- **Dependencies:** `do_msa_DOTP_U_W` and shared harness headers.
- **Integration role:** Unsigned 32-bit lane conformance check in int-dot-product group.
- **Risks/study notes:** No aliasing-operand stress variants in DOTP tests (unlike DPADD/DPSUB families).

---

### `test_msa_dpadd_s_d.c`
- **Purpose:** Tests signed dot-product-add `DPADD_S.D`, including operand aliasing scenarios.
- **Key symbols/config:** `TEST_COUNT_TOTAL = pattern^2 + 3*random^2`; executes base op plus `__DDT` and `__DSD` wrapper variants.
- **Dependencies:** `do_msa_DPADD_S_D`, `do_msa_DPADD_S_D__DDT`, `do_msa_DPADD_S_D__DSD`, shared inputs/check helpers.
- **Integration role:** Validates both arithmetic result and register-overlap semantics in TCG implementation.
- **Risks/study notes:** Stray backtick in GPL comment block is cosmetic; aliasing wrappers are critical for catching destination/source hazard bugs.

### `test_msa_dpadd_s_h.c`
- **Purpose:** Signed halfword `DPADD_S.H` validation with normal + aliasing cases.
- **Key symbols/config:** Same 3-phase random execution model (`base`, `DDT`, `DSD`).
- **Dependencies:** `do_msa_DPADD_S_H*` wrappers and common test framework.
- **Integration role:** Confirms 16-bit signed DPADD behavior and operand dependency correctness.
- **Risks/study notes:** Large expected table increases maintenance burden but improves regression sensitivity.

### `test_msa_dpadd_s_w.c`
- **Purpose:** Signed word `DPADD_S.W` conformance and aliasing semantics test.
- **Key symbols/config:** Uses `TEST_COUNT_TOTAL` with triple random block; instruction string `"DPADD_S.W"`.
- **Dependencies:** `do_msa_DPADD_S_W`, `__DDT`, `__DSD`; common MSA helpers.
- **Integration role:** 32-bit-lane DPADD coverage in QEMU MIPS user-mode TCG suite.
- **Risks/study notes:** Index arithmetic is repetitive/manual; easy place for off-by-one bugs if edited.

### `test_msa_dpadd_u_d.c`
- **Purpose:** Unsigned `DPADD_U.D` validation, including aliasing variants.
- **Key symbols/config:** Same harness as signed DPADD but with unsigned expected values.
- **Dependencies:** `do_msa_DPADD_U_D`, `__DDT`, `__DSD`, shared headers.
- **Integration role:** Protects unsigned D-width DPADD semantics and operand overlap handling.
- **Risks/study notes:** Unsigned overflow/wrap interpretation is key; tests encode expected wrap behavior implicitly.

### `test_msa_dpadd_u_h.c`
- **Purpose:** Unsigned halfword `DPADD_U.H` verification with alias stress.
- **Key symbols/config:** Triple random sections appended after pattern section in `b128_result`.
- **Dependencies:** `do_msa_DPADD_U_H` plus alias wrappers and common utilities.
- **Integration role:** Covers unsigned 16-bit DPADD behavior and register hazard correctness.
- **Risks/study notes:** Same comment-block stray backtick; functional impact none.

### `test_msa_dpadd_u_w.c`
- **Purpose:** Unsigned word `DPADD_U.W` correctness and aliasing validation.
- **Key symbols/config:** Standard DPADD three-pass execution (`base`, `DDT`, `DSD`) and one final comparison.
- **Dependencies:** `do_msa_DPADD_U_W*`, shared inputs/reset/check routines.
- **Integration role:** Final unsigned DPADD width variant in this subgroup.
- **Risks/study notes:** Golden vectors are extensive; best treated as authoritative snapshot tests.

---

### `test_msa_dpsub_s_d.c`
- **Purpose:** Tests signed dot-product-subtract `DPSUB_S.D`, including aliasing.
- **Key symbols/config:** Same `pattern^2 + 3*random^2` structure as DPADD/DPSUB family.
- **Dependencies:** `do_msa_DPSUB_S_D`, `__DDT`, `__DSD`, plus shared harness headers.
- **Integration role:** Verifies subtract variant arithmetic and source/dest overlap handling.
- **Risks/study notes:** Negative-result-heavy vectors are useful for sign-path regressions; stray comment backtick is non-functional.

### `test_msa_dpsub_s_h.c`
- **Purpose:** Signed halfword `DPSUB_S.H` conformance with alias scenarios.
- **Key symbols/config:** Instruction tag `"DPSUB_S.H"`; expected values include mixed positive/negative lane patterns.
- **Dependencies:** `do_msa_DPSUB_S_H*`, common inputs/check code.
- **Integration role:** 16-bit signed subtract variant coverage.
- **Risks/study notes:** Manual expectation tables make review difficult; rely on stable provenance of generated constants.

### `test_msa_dpsub_s_w.c`
- **Purpose:** Signed word `DPSUB_S.W` validation (base + aliasing wrapper modes).
- **Key symbols/config:** Triple random loops mapped into contiguous result regions.
- **Dependencies:** `do_msa_DPSUB_S_W`, `__DDT`, `__DSD`; shared framework.
- **Integration role:** 32-bit signed DPSUB behavior and hazard semantics check.
- **Risks/study notes:** Repeated structural code suggests potential for refactor, but current explicitness is straightforward for debugging failures.

### `test_msa_dpsub_u_d.c`
- **Purpose:** Unsigned `DPSUB_U.D` regression test with aliasing coverage.
- **Key symbols/config:** Unsigned golden table; same DP-family loop/index layout.
- **Dependencies:** `do_msa_DPSUB_U_D*` wrappers and common test helpers.
- **Integration role:** Ensures unsigned D-lane subtract-dot-product semantics are correctly implemented.
- **Risks/study notes:** Subtract underflow behavior is implicitly validated through oracle constants.

### `test_msa_dpsub_u_h.c`
- **Purpose:** Unsigned halfword `DPSUB_U.H` correctness + aliasing checks.
- **Key symbols/config:** Three random execution passes after pattern matrix.
- **Dependencies:** `do_msa_DPSUB_U_H`, `__DDT`, `__DSD`; shared headers.
- **Integration role:** Unsigned 16-bit DPSUB coverage in int-dot-product suite.
- **Risks/study notes:** Same boilerplate structure as sibling tests; any harness bug would affect many files similarly.

### `test_msa_dpsub_u_w.c`
- **Purpose:** Unsigned word `DPSUB_U.W` verification including register-alias variants.
- **Key symbols/config:** Uses `check_results_128` once after filling all result partitions; instruction tag `"DPSUB_U.W"`.
- **Dependencies:** `do_msa_DPSUB_U_W*`, shared input/reset/check infrastructure.
- **Integration role:** Completes width/sign matrix for DPSUB in this directory.
- **Risks/study notes:** Strong regression net for arithmetic/alias interactions; performance timing is recorded but not used for correctness gates.

---

### Cross-file study notes (for this group)
- **Harness pattern:** All files are self-contained vector tests with identical control flow; differences are instruction wrapper and oracle table.
- **Most important symbols:** `TEST_COUNT_TOTAL`, `b128_expect`, wrapper function names (`DOTP/DPADD/DPSUB`, `S/U`, `H/W/D`, optional `__DDT/__DSD`).
- **Key integration dependency:** Correctness of `wrappers_msa.h` execution stubs and `check_results_128` comparison/reporting.
- **Primary risk surface:** Golden-table integrity and subtle signed/unsigned or operand-alias semantics mismatches in emulation.

