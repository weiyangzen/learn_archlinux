# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-max-min/test_msa_min_s_b.c

Source group: `group-036944-76886f007598`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_msa_max_a_b.c`
- **Purpose:** Validates MSA `MAX_A.B` (max-by-absolute-value on byte lanes) against a fixed 128-bit oracle set.
- **Important symbols/config:** `instruction_name="MAX_A.B"`, `TEST_COUNT_TOTAL=(PATTERN^2 + RANDOM^2)`, `b128_result`, `b128_expect`, `do_msa_MAX_A_B(...)`.
- **Dependencies:** `wrappers_msa.h` (instruction wrapper/reset), `test_inputs_128.h` (`b128_pattern`, `b128_random`, input counts), `test_utils_128.h` (`check_results_128`), `gettimeofday`.
- **Integration role:** One ISA regression unit under QEMU TCG MIPS MSA “Int Max Min”; executed as part of user-mode vector correctness coverage.
- **Risks/study notes:** Oracle is hardcoded and large (easy to drift when wrappers/spec change); ordering/index math in nested loops must stay consistent with oracle layout.

### `test_msa_max_a_d.c`
- **Purpose:** Tests `MAX_A.D` behavior on 64-bit lanes (2 lanes per 128-bit vector).
- **Important symbols/config:** `instruction_name="MAX_A.D"`, `do_msa_MAX_A_D`, same dual-loop sweep over pattern/random Cartesian products.
- **Dependencies:** Same harness trio (`wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`) + timing headers.
- **Integration role:** D-lane variant for absolute-max instruction family; complements B/H/W coverage.
- **Risks/study notes:** D-lane edge behavior is high impact (sign/abs corner cases collapse into only 2 lanes); compare with `_a_w/_a_h/_a_b` for lane-width consistency.

### `test_msa_max_a_h.c`
- **Purpose:** Verifies `MAX_A.H` (halfword lane absolute-max selection).
- **Important symbols/config:** `instruction_name="MAX_A.H"`, `do_msa_MAX_A_H`, oracle table sized by `TEST_COUNT_TOTAL`.
- **Dependencies:** Same MSA wrapper/input/check framework.
- **Integration role:** Mid-width lane validation bridging byte and word variants.
- **Risks/study notes:** Halfword lane packing/endian interpretation can cause subtle mismatches; keep oracle row ordering aligned with loop index formula.

### `test_msa_max_a_w.c`
- **Purpose:** Validates `MAX_A.W` for 32-bit lanes.
- **Important symbols/config:** `instruction_name="MAX_A.W"`, `do_msa_MAX_A_W`, shared benchmark/check harness.
- **Dependencies:** Same includes and utility path.
- **Integration role:** Word-lane member of absolute-max test set.
- **Risks/study notes:** Several expected rows encode mixed-lane outcomes; good file for debugging lane-local selection bugs in translator/backend.

### `test_msa_max_s_b.c`
- **Purpose:** Tests signed max (`MAX_S.B`) on byte elements.
- **Important symbols/config:** `instruction_name="MAX_S.B"`, `do_msa_MAX_S_B`, explicit expected vectors for signed comparisons.
- **Dependencies:** Same wrappers/inputs/checker stack.
- **Integration role:** Signed max family coverage for smallest lane width.
- **Risks/study notes:** Signed-vs-unsigned confusion is a common failure mode; this file’s `0xff/0x00` heavy rows are key sentinels.

### `test_msa_max_s_d.c`
- **Purpose:** Validates signed max on 64-bit lanes via `MAX_S.D`.
- **Important symbols/config:** `instruction_name="MAX_S.D"`, `do_msa_MAX_S_D`, identical control flow to sibling tests.
- **Dependencies:** Shared MSA test harness.
- **Integration role:** Top-width signed max regression target.
- **Risks/study notes:** Two-lane vectors reduce redundancy; any oracle typo has bigger effect. Compare against `_max_u_d` to isolate signedness errors.

### `test_msa_max_s_h.c`
- **Purpose:** Tests `MAX_S.H` signed halfword lane comparison.
- **Important symbols/config:** `instruction_name="MAX_S.H"`, `do_msa_MAX_S_H`, same pattern/random matrix strategy.
- **Dependencies:** Shared includes and checker.
- **Integration role:** Signed max halfword coverage.
- **Risks/study notes:** Good for catching sign-extension mistakes in lane extraction/packing logic.

### `test_msa_max_s_w.c`
- **Purpose:** Validates signed word max (`MAX_S.W`).
- **Important symbols/config:** `instruction_name="MAX_S.W"`, `do_msa_MAX_S_W`.
- **Dependencies:** Same harness dependencies.
- **Integration role:** Signed max W-lane path in TCG MSA test suite.
- **Risks/study notes:** Mixed positive/negative 32-bit lane expectations help detect incorrect comparator type in generated code.

### `test_msa_max_u_b.c`
- **Purpose:** Verifies unsigned byte max (`MAX_U.B`).
- **Important symbols/config:** `instruction_name="MAX_U.B"`, `do_msa_MAX_U_B`, expected table reflects unsigned ordering.
- **Dependencies:** Common wrapper/input/result utilities.
- **Integration role:** Unsigned max byte variant.
- **Risks/study notes:** Distinguish from `_max_s_b` using `0xff` treatment; unsigned logic should favor `0xff` over smaller positive values.

### `test_msa_max_u_d.c`
- **Purpose:** Tests unsigned 64-bit max (`MAX_U.D`).
- **Important symbols/config:** `instruction_name="MAX_U.D"`, `do_msa_MAX_U_D`, same oracle-driven looping.
- **Dependencies:** Same harness.
- **Integration role:** Unsigned max D-lane coverage.
- **Risks/study notes:** Critical for catching accidental signed compare lowering on 64-bit vector lanes.

### `test_msa_max_u_h.c`
- **Purpose:** Validates unsigned halfword max (`MAX_U.H`).
- **Important symbols/config:** `instruction_name="MAX_U.H"`, `do_msa_MAX_U_H`.
- **Dependencies:** Shared includes/test infra.
- **Integration role:** Unsigned max halfword member.
- **Risks/study notes:** Check rows with `0xaaaa/0xcccc/0xe38e` patterns; they expose per-lane unsigned ranking differences.

### `test_msa_max_u_w.c`
- **Purpose:** Tests unsigned word max (`MAX_U.W`).
- **Important symbols/config:** `instruction_name="MAX_U.W"`, `do_msa_MAX_U_W`.
- **Dependencies:** Same harness components.
- **Integration role:** Unsigned max 32-bit lane regression.
- **Risks/study notes:** Useful for validating comparator opcode selection in translator for W element size.

### `test_msa_min_a_b.c`
- **Purpose:** Validates absolute-value minimum selection for bytes via `MIN_A.B`.
- **Important symbols/config:** `instruction_name="MIN_A.B"`, `do_msa_MIN_A_B`, static `b128_expect`.
- **Dependencies:** Common wrappers/inputs/checker/time.
- **Integration role:** Absolute-min byte variant, complementing `MAX_A.*`.
- **Risks/study notes:** Absolute-compare semantics are nontrivial; keep paired review with `MAX_A.B` for symmetry.

### `test_msa_min_a_d.c`
- **Purpose:** Tests `MIN_A.D` (absolute min on 64-bit lanes).
- **Important symbols/config:** `instruction_name="MIN_A.D"`, `do_msa_MIN_A_D`.
- **Dependencies:** Same shared MSA test infrastructure.
- **Integration role:** D-lane absolute-min coverage.
- **Risks/study notes:** With only 2 lanes, each oracle entry is high value; cross-check against spec examples when debugging failures.

### `test_msa_min_a_h.c`
- **Purpose:** Verifies halfword absolute-min instruction `MIN_A.H`.
- **Important symbols/config:** `instruction_name="MIN_A.H"`, `do_msa_MIN_A_H`.
- **Dependencies:** Same test harness headers/functions.
- **Integration role:** Mid-width absolute-min regression node.
- **Risks/study notes:** Endianness-sensitive visual interpretation; rely on lane-wise decoding during failure triage.

### `test_msa_min_a_w.c`
- **Purpose:** Validates `MIN_A.W` absolute-min behavior on 32-bit lanes.
- **Important symbols/config:** `instruction_name="MIN_A.W"`, `do_msa_MIN_A_W`.
- **Dependencies:** Same harness stack.
- **Integration role:** Word-lane absolute-min coverage in Int Max Min group.
- **Risks/study notes:** Good comparator for `MAX_A.W`; many rows are structural mirrors with swapped selection outcomes.

### `test_msa_min_s_b.c`
- **Purpose:** Tests signed byte minimum instruction `MIN_S.B`.
- **Important symbols/config:** `instruction_name="MIN_S.B"`, `do_msa_MIN_S_B`.
- **Dependencies:** Shared wrappers/inputs/check utilities.
- **Integration role:** Signed min byte path in TCG MSA regression suite.
- **Risks/study notes:** `0xff`-heavy results validate negative-preferred ordering for signed compare; easy place to catch signedness regressions.

### `test_msa_min_s_d.c`
- **Purpose:** Verifies signed 64-bit minimum via `MIN_S.D`.
- **Important symbols/config:** `instruction_name="MIN_S.D"`, `do_msa_MIN_S_D`.
- **Dependencies:** Same core harness files.
- **Integration role:** D-lane signed-min coverage.
- **Risks/study notes:** Distinct from unsigned/min-abs families; when failures occur, compare first against `_min_u_d` and `_min_a_d` to classify bug type.

### `test_msa_min_s_h.c`
- **Purpose:** Tests signed halfword min (`MIN_S.H`).
- **Important symbols/config:** `instruction_name="MIN_S.H"`, `do_msa_MIN_S_H`.
- **Dependencies:** Standard MSA test includes.
- **Integration role:** Signed min halfword coverage.
- **Risks/study notes:** Pattern rows around `0xffff/0x0000/0xaaaa` are strong probes for sign compare implementation.

### `test_msa_min_s_w.c`
- **Purpose:** Validates signed word minimum instruction `MIN_S.W`.
- **Important symbols/config:** `instruction_name="MIN_S.W"`, `do_msa_MIN_S_W`.
- **Dependencies:** Same wrappers/input vectors/result checker.
- **Integration role:** Signed min 32-bit lane test.
- **Risks/study notes:** Watch high-bit set 32-bit lanes; accidental unsigned compare will flip many expected outputs.

### `test_msa_min_u_b.c`
- **Purpose:** Tests unsigned byte minimum (`MIN_U.B`).
- **Important symbols/config:** `instruction_name="MIN_U.B"`, `do_msa_MIN_U_B`.
- **Dependencies:** Shared harness and vector datasets.
- **Integration role:** Unsigned min byte counterpart to `MAX_U.B`.
- **Risks/study notes:** `0x00` dominance in many rows confirms unsigned ordering baseline and is a quick sanity signal.

### `test_msa_min_u_d.c`
- **Purpose:** Verifies unsigned 64-bit minimum via `MIN_U.D`.
- **Important symbols/config:** `instruction_name="MIN_U.D"`, `do_msa_MIN_U_D`.
- **Dependencies:** Same test framework.
- **Integration role:** D-lane unsigned min coverage.
- **Risks/study notes:** Useful to detect sign-bit mishandling in 64-bit lane compares; compare against `_min_s_d` when triaging.

### `test_msa_min_u_h.c`
- **Purpose:** Tests unsigned halfword minimum (`MIN_U.H`).
- **Important symbols/config:** `instruction_name="MIN_U.H"`, `do_msa_MIN_U_H`.
- **Dependencies:** Common MSA test harness headers/functions.
- **Integration role:** Unsigned min H-lane member.
- **Risks/study notes:** Lane packing patterns (`aaaa/5555/cccc/...`) make it good for checking per-lane independence.

### `test_msa_min_u_w.c`
- **Purpose:** Validates unsigned word minimum instruction `MIN_U.W`.
- **Important symbols/config:** `instruction_name="MIN_U.W"`, `do_msa_MIN_U_W`, fixed expected matrix and `check_results_128`.
- **Dependencies:** `wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`, `sys/time.h`, `stdint.h`.
- **Integration role:** Final unsigned-min width variant; completes max/min × abs/signed/unsigned × B/H/W/D matrix in this directory.
- **Risks/study notes:** Entire file set is template-driven; safest maintenance approach is synchronized edits across all variants plus oracle regeneration/verification.

