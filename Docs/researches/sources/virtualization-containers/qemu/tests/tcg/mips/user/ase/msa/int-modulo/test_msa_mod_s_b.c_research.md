# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-modulo/test_msa_mod_s_b.c

Source group: `group-036945-e3483eb4639d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-modulo/test_msa_mod_s_b.c`
- **Purpose:** Validates MIPS MSA `MOD_S.B` (signed modulo on byte lanes) in QEMU TCG user-mode tests.
- **Important symbols/config:** `TEST_COUNT_TOTAL`; `instruction_name = "MOD_S.B"`; `do_msa_MOD_S_B`; `b128_expect[TEST_COUNT_TOTAL][2]` as golden outputs.
- **Dependencies:** `wrappers_msa.h` (instruction wrapper + register reset), `test_inputs_128.h` (`b128_pattern`, `b128_random`, input-count macros), `test_utils_128.h` (`check_results_128`).
- **Integration role:** Standard harness pattern for MSA arithmetic conformance; feeds deterministic pattern pairs and random pairs, then reports pass/fail + elapsed time.
- **Risks:** Golden table is opaque and hard to audit; correctness depends on wrapper semantics and lane interpretation; divide/mod-by-zero behavior is implicitly encoded, not documented inline.
- **Study notes:** Two-phase matrix test (`pattern×pattern`, `random×random`) with fixed indexing; helpful as baseline template for other `.B` lane tests.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-modulo/test_msa_mod_s_d.c`
- **Purpose:** Tests `MOD_S.D` (signed modulo on 64-bit lanes).
- **Important symbols/config:** `instruction_name = "MOD_S.D"`; `do_msa_MOD_S_D`; same `TEST_COUNT_TOTAL` formula and result layout `[N][2]` (two 64-bit halves of 128-bit vector).
- **Dependencies:** Same three shared MSA test headers and timing via `gettimeofday`.
- **Integration role:** Width-variant sibling in the same “Int Modulo” group; ensures lane-width-specific semantics are validated, not just byte/halfword/word behavior.
- **Risks:** 64-bit signed modulo edge cases (negative operands, min-int interactions) are only visible through constants, making regressions harder to reason about from failures alone.
- **Study notes:** Structure is identical to other files; only wrapper + expected vectors differ, which simplifies cross-file diffing for semantic changes.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-modulo/test_msa_mod_s_h.c`
- **Purpose:** Validates `MOD_S.H` (signed modulo on 16-bit halfword lanes).
- **Important symbols/config:** `instruction_name = "MOD_S.H"`; `do_msa_MOD_S_H`; large static `b128_expect` table keyed by pairwise input index.
- **Dependencies:** Shared MSA wrapper/input/util headers; relies on prebuilt input corpora.
- **Integration role:** Middle-width signed modulo coverage between `.B` and `.W/.D`, reducing blind spots in lane packing/extraction logic.
- **Risks:** Endianness/lane-order misunderstandings can masquerade as arithmetic bugs because expected data is packed hex, not lane-annotated.
- **Study notes:** Good candidate for deriving lane-level decode tooling when debugging failures in modulo signedness behavior.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-modulo/test_msa_mod_s_w.c`
- **Purpose:** Tests `MOD_S.W` (signed modulo on 32-bit word lanes).
- **Important symbols/config:** `instruction_name = "MOD_S.W"`; `do_msa_MOD_S_W`; same result/expect comparison via `check_results_128`.
- **Dependencies:** Same shared harness components and fixed input sets.
- **Integration role:** Completes signed modulo width matrix (`B/H/W/D`) within MSA int-modulo test suite.
- **Risks:** Performance timing is captured but not used for gating; potential silent drift in test-runtime expectations if reused externally for benchmarking.
- **Study notes:** Consistent boilerplate makes it easy to automate generation/verification of similar instruction tests.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-modulo/test_msa_mod_u_b.c`
- **Purpose:** Validates `MOD_U.B` (unsigned modulo on byte lanes).
- **Important symbols/config:** `instruction_name = "MOD_U.B"`; `do_msa_MOD_U_B`; unsigned-specific expected vectors.
- **Dependencies:** Same three core test headers; shared pattern/random vectors.
- **Integration role:** Unsigned counterpart to `MOD_S.B`, enabling signed-vs-unsigned semantic separation in regression testing.
- **Risks:** Mixed interpretation risk if developers compare against signed intuition; modulo-by-zero expectations are encoded but not explained.
- **Study notes:** Compare side-by-side with `test_msa_mod_s_b.c` to isolate signedness impact independent of harness mechanics.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-modulo/test_msa_mod_u_d.c`
- **Purpose:** Tests `MOD_U.D` (unsigned modulo on 64-bit lanes).
- **Important symbols/config:** `instruction_name = "MOD_U.D"`; `do_msa_MOD_U_D`; static 128-bit expected table.
- **Dependencies:** Shared wrapper/input/result infrastructure.
- **Integration role:** High-width unsigned coverage; important for correctness of 64-bit vector integer operations in emulation backend.
- **Risks:** Large constants reduce readability; debugging requires external lane-wise decoding to identify which lane failed and why.
- **Study notes:** Reuses same indexing formula; failures can be mapped to `(i, j)` by inverse index math for targeted reproduction.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-modulo/test_msa_mod_u_h.c`
- **Purpose:** Validates `MOD_U.H` (unsigned modulo on halfword lanes).
- **Important symbols/config:** `instruction_name = "MOD_U.H"`; `do_msa_MOD_U_H`; two nested loops over short input sets.
- **Dependencies:** `wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`, plus libc timing headers.
- **Integration role:** Unsigned halfword coverage, bridging byte and word variants in modulo family tests.
- **Risks:** Tight coupling to shared input fixtures means fixture changes can invalidate many tests at once.
- **Study notes:** Maintains exact harness parity with sibling files, useful for scripted maintenance and cross-validation.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/int-modulo/test_msa_mod_u_w.c`
- **Purpose:** Tests `MOD_U.W` (unsigned modulo on 32-bit lanes).
- **Important symbols/config:** `instruction_name = "MOD_U.W"`; `do_msa_MOD_U_W`; `check_results_128(...)` final verdict.
- **Dependencies:** Same shared MSA test framework headers and common input arrays.
- **Integration role:** Completes unsigned modulo width set (`B/H/W/D`) for MSA int-modulo conformance.
- **Risks:** Golden-data approach is strong for regression detection but weak for intent transparency without generator/spec trace.
- **Study notes:** This file, together with the other seven, forms a near-mechanical test family; best studied as a parameterized pattern (op signedness + lane width + expected table).

