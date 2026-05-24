# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-divide/test_msa_div_u_b.c

Source group: `group-036942-f3121cd1d417`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-divide/test_msa_div_s_b.c`
- **Purpose:** Validates MIPS MSA `DIV_S.B` (signed per-lane byte divide) against precomputed 128-bit golden vectors.
- **Important symbols/config:** `TEST_COUNT_TOTAL` combines pattern-pair matrix and random-pair matrix; `instruction_name = "DIV_S.B"`; `b128_expect[TEST_COUNT_TOTAL][2]` is the oracle.
- **Dependencies:** `wrappers_msa.h` (`reset_msa_registers`, `do_msa_DIV_S_B`), `test_inputs_128.h` (`b128_pattern`, `b128_random`, counts), `test_utils_128.h` (`check_results_128`), plus `gettimeofday`.
- **Integration role:** One member of QEMU TCG MIPS user-mode MSA integer-divide conformance tests; result/expect buffers flattened and passed to shared checker.
- **Risks:** Correctness depends entirely on static expected vectors; divide-by-zero and signed edge semantics are only implicitly encoded; any spec mismatch in wrapper/helper can fail many lanes at once.
- **Study notes:** Structure is canonical across this directory; lane width changes only in called wrapper and expectation encoding density (bytes here produce highly mixed packed 64-bit patterns).

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-divide/test_msa_div_s_d.c`
- **Purpose:** Tests `DIV_S.D` (signed 64-bit lane divide, 2 lanes per 128-bit vector).
- **Important symbols/config:** Same harness; `instruction_name = "DIV_S.D"`; expectations are easier to read as scalar-like 64-bit signed quotients.
- **Dependencies:** Same shared MSA wrappers/input/check utilities, with `do_msa_DIV_S_D`.
- **Integration role:** Covers widest signed lane variant; complements `.B/.H/.W` to ensure width-specific semantics in translator/runtime.
- **Risks:** Sparse lane count means fewer per-vector observations; implicit handling of special cases (e.g., zero divisor, min/-1 behavior) relies on encoded constants rather than explicit assertions.
- **Study notes:** Compared to narrower widths, expected data is less “packed-noisy,” useful as a baseline when debugging signed divide semantics.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-divide/test_msa_div_s_h.c`
- **Purpose:** Validates `DIV_S.H` (signed 16-bit lane divide).
- **Important symbols/config:** `instruction_name = "DIV_S.H"`; golden array packs eight 16-bit quotients into each 128-bit result.
- **Dependencies:** Shared harness; wrapper call is `do_msa_DIV_S_H`.
- **Integration role:** Mid-width signed divide coverage, catching bugs that may not appear in byte or word implementations.
- **Risks:** Manual/legacy golden vectors are hard to audit; failures can be difficult to localize without lane-level diff tooling.
- **Study notes:** Good file to inspect for sign-extension/round-toward-zero behavior patterns because 16-bit lanes show mixed positive/negative quotients clearly.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-divide/test_msa_div_s_w.c`
- **Purpose:** Tests `DIV_S.W` (signed 32-bit lane divide).
- **Important symbols/config:** `instruction_name = "DIV_S.W"`; expected vectors encode four 32-bit signed lane results per 128-bit vector.
- **Dependencies:** Same includes and flow; uses `do_msa_DIV_S_W`.
- **Integration role:** Signed word-divide regression guard in TCG MSA pipeline; bridges scalar-like readability and SIMD packing complexity.
- **Risks:** Behavior inference (especially exceptional divisors) is encoded, not documented in test comments; timing capture is incidental and not a stable perf metric.
- **Study notes:** Useful for checking endianness/lane-order assumptions since 32-bit packing is visually traceable in hex words.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-divide/test_msa_div_u_b.c`
- **Purpose:** Validates `DIV_U.B` (unsigned byte lane divide).
- **Important symbols/config:** `instruction_name = "DIV_U.B"`; expectations include many low-valued quotients typical of unsigned byte division.
- **Dependencies:** Shared framework; wrapper function `do_msa_DIV_U_B`.
- **Integration role:** Unsigned byte counterpart to signed tests, ensuring sign handling differences are correctly implemented.
- **Risks:** Zero-divisor behavior appears represented by `0xff` lane outcomes in many cases, but this is implicit; without spec cross-reference this can be misread.
- **Study notes:** Compare directly with `DIV_S.B` to isolate signedness effects while keeping lane width constant.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-divide/test_msa_div_u_d.c`
- **Purpose:** Tests `DIV_U.D` (unsigned 64-bit lane divide).
- **Important symbols/config:** `instruction_name = "DIV_U.D"`; expected values mostly small integer quotients, easier to reason about than packed narrow-lane tests.
- **Dependencies:** Same harness components; calls `do_msa_DIV_U_D`.
- **Integration role:** Validates unsigned widest-lane divide semantics in MSA execution path.
- **Risks:** As with other files, oracle maintenance burden is high; two-lane format reduces combinational diversity per vector.
- **Study notes:** Best candidate for quickly sanity-checking quotient semantics before diagnosing narrower-lane packing/sign issues.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-divide/test_msa_div_u_h.c`
- **Purpose:** Validates `DIV_U.H` (unsigned 16-bit lane divide).
- **Important symbols/config:** `instruction_name = "DIV_U.H"`; expectation table encodes eight 16-bit quotients per vector.
- **Dependencies:** Common headers/utilities; execution via `do_msa_DIV_U_H`.
- **Integration role:** Mid-width unsigned divide coverage; catches width-specific arithmetic and lane packing regressions.
- **Risks:** No per-case labels for which input pair triggers each expected row, making triage slower when one row fails.
- **Study notes:** Pair with signed `.H` file for differential analysis of sign-vs-unsigned behavior under identical harness logic.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-divide/test_msa_div_u_w.c`
- **Purpose:** Tests `DIV_U.W` (unsigned 32-bit lane divide).
- **Important symbols/config:** `instruction_name = "DIV_U.W"`; 4-lane 32-bit quotient packing in each expected vector.
- **Dependencies:** Shared MSA test infrastructure; wrapper call `do_msa_DIV_U_W`.
- **Integration role:** Completes unsigned divide width matrix (`B/H/W/D`) for MSA integer divide group.
- **Risks:** Golden data is static and opaque; potential endian/lane-order misunderstandings if debugging only from 64-bit chunks.
- **Study notes:** Good balance of readability and SIMD complexity; practical starting point for lane-mapping debug before dropping to byte-level tests.

