# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/crc/test_mips64r6_crc32cw.c

Source group: `group-036955-64e4ca2a1597`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/crc/Makefile`
- **Purpose:** Builds and runs the MIPS64R6 CRC TCG user-mode tests under a local QEMU binary.
- **Important symbols/configuration:**
  - Requires exported `PREFIX` (toolchain root) and `SYSROOT` (runtime libraries root); hard-fails if unset.
  - `SIM=../../../../../../../build/qemu-mips64` and `SIM_FLAGS=-L $(SYSROOT)`.
  - `CC=$(PREFIX)/bin/mips64-r6-linux-gnu-gcc`.
  - `TESTCASES` enumerates 8 generated `.tst` binaries (`CRC32*` + `CRC32C*`, b/h/w/d).
- **Dependencies:** GNU make, MIPS64R6 cross GCC, built QEMU at expected relative path, valid target sysroot.
- **Integration role:** Orchestrator for this sub-suite; compiles each `*.c`, runs via QEMU, then deletes binaries.
- **Risks:**
  - Very path-fragile (`SIM` relative location).
  - No compile flags (optimization/warnings/ABI) can hide portability issues.
  - Auto-clean after run removes artifacts useful for debugging.
- **Study notes:** This file encodes execution contract for the whole CRC test family; if tests “don’t run,” check env vars and `SIM` path first.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/crc/test_mips64r6_crc32b.c`
- **Purpose:** Validates `CRC32B` (byte-width CRC op, polynomial group `0xEDB88320`) on MIPS64R6.
- **Important symbols/configuration:**
  - `TEST_COUNT_TOTAL = PATTERN_INPUTS_64_COUNT + RANDOM_INPUTS_64_COUNT`.
  - Metadata strings: ISA/group/instruction passed to result checker.
  - Calls `do_mips64r6_CRC32B(...)` over two Cartesian products: pattern inputs and random inputs.
  - `b64_expect[]` is fixed golden vector set.
- **Dependencies:** `wrappers_mips64r6.h` (instruction wrapper), `test_inputs_64.h` (input arrays + counts), `test_utils_64.h` (`check_results_64`), libc time functions.
- **Integration role:** One instruction-specific conformance test in the broader MIPS64R6 CRC regression suite.
- **Risks:**
  - Correctness depends entirely on golden vectors and shared wrapper semantics.
  - Potential mismatch if macro counts in headers diverge from array assumptions.
  - Uses wall-clock timing (`gettimeofday`) which is non-monotonic but only informational.
- **Study notes:** Pattern/random dual-loop structure is shared across all sibling CRC tests; only wrapper call, label strings, polynomial group text, and expected vectors differ.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/crc/test_mips64r6_crc32cb.c`
- **Purpose:** Validates `CRC32CB` (CRC32C byte variant) for MIPS64R6.
- **Important symbols/configuration:**
  - `group_name`: reversed polynomial `0x82F63B78` (CRC32C family).
  - Calls `do_mips64r6_CRC32CB(...)`; checks against `b64_expect[]`.
  - Same two-phase input sweep (pattern + random Cartesian products).
- **Dependencies:** Same shared wrapper/input/util headers and time API.
- **Integration role:** CRC32C-byte lane coverage in this instruction matrix.
- **Risks:** Same as other files; especially risk of stale/incorrect precomputed CRC32C expectations.
- **Study notes:** Useful for differentiating base CRC32 vs CRC32C handling in TCG translation.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/crc/test_mips64r6_crc32cd.c`
- **Purpose:** Validates `CRC32CD` (CRC32C doubleword variant) for MIPS64R6.
- **Important symbols/configuration:**
  - CRC32C group label (`0x82F63B78`).
  - Instruction wrapper: `do_mips64r6_CRC32CD(...)`.
  - Golden outputs in `b64_expect[]` include many sign-extended upper halves (`0xffffffff...`), relevant for result interpretation.
- **Dependencies:** Shared MIPS64R6 test infrastructure headers + libc timing.
- **Integration role:** 64-bit operand-width coverage for CRC32C operations.
- **Risks:**
  - Width/sign-extension conventions may be a subtle failure mode across hosts/toolchains.
  - Hardcoded vectors are high-maintenance when algorithm/reference changes.
- **Study notes:** Compare with `CRC32D` sibling to isolate polynomial differences while holding width constant.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/crc/test_mips64r6_crc32ch.c`
- **Purpose:** Validates `CRC32CH` (CRC32C halfword variant) for MIPS64R6.
- **Important symbols/configuration:**
  - Group polynomial string `0x82F63B78`.
  - Wrapper call `do_mips64r6_CRC32CH(...)`.
  - Standard elapsed-time capture and `check_results_64(...)`.
- **Dependencies:** Same shared headers and runtime support as other tests.
- **Integration role:** Mid-width CRC32C coverage in the b/h/w/d family.
- **Risks:** Same macro-count and expected-vector coupling risk; halfword semantics can expose endian/bit-order misunderstandings.
- **Study notes:** Halfword tests are good probes for per-width extraction/masking bugs in instruction emulation.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/crc/test_mips64r6_crc32cw.c`
- **Purpose:** Validates `CRC32CW` (CRC32C word variant) for MIPS64R6.
- **Important symbols/configuration:**
  - CRC32C polynomial group text.
  - Wrapper: `do_mips64r6_CRC32CW(...)`.
  - Fixed expected matrix, including structured symmetries in early entries (useful sanity cue).
- **Dependencies:** Shared wrapper/input/result-check framework.
- **Integration role:** 32-bit width member of CRC32C test coverage.
- **Risks:** If wrapper internally uses wrong operand width, this file catches it; but only for covered input corpus.
- **Study notes:** Pair with `CRC32W` to compare CRC32 vs CRC32C at identical width.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/crc/test_mips64r6_crc32d.c`
- **Purpose:** Validates `CRC32D` (base CRC32 doubleword variant, polynomial `0xEDB88320`).
- **Important symbols/configuration:**
  - `group_name` marks base CRC32 polynomial.
  - Wrapper call: `do_mips64r6_CRC32D(...)`.
  - Golden output list spans both pattern and random subspaces.
- **Dependencies:** Shared headers for wrappers, vectors, and checker.
- **Integration role:** 64-bit width coverage for non-CRC32C instructions.
- **Risks:** Similar vector maintenance risk; dword path may hide host ABI or sign/zero extension mismatches.
- **Study notes:** Strong counterpart to `CRC32CD`; same width, different polynomial family.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/crc/test_mips64r6_crc32h.c`
- **Purpose:** Validates `CRC32H` (base CRC32 halfword variant) for MIPS64R6.
- **Important symbols/configuration:**
  - Group string `0xEDB88320`.
  - Wrapper `do_mips64r6_CRC32H(...)`.
  - Uses same deterministic two-block test-generation pattern and checker pipeline.
- **Dependencies:** Same shared MIPS64R6 TCG test headers/utilities.
- **Integration role:** Halfword-width base CRC32 verification.
- **Risks:** Endian/halfword extraction defects likely to appear here first; correctness tied to static expected table quality.
- **Study notes:** Structurally identical harness enables straightforward diff-based auditing against `CRC32CH`.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/isa/mips64r6/crc/test_mips64r6_crc32w.c`
- **Purpose:** Validates `CRC32W` (base CRC32 word variant) for MIPS64R6.
- **Important symbols/configuration:**
  - Polynomial group `0xEDB88320`.
  - Wrapper: `do_mips64r6_CRC32W(...)`.
  - Expected vector table shows repeated/symmetric blocks, helping detect ordering regressions.
- **Dependencies:** Shared wrapper/input/check APIs and `gettimeofday`.
- **Integration role:** 32-bit width base CRC32 coverage in the instruction suite.
- **Risks:** Corpus is finite and static; may miss corner cases outside provided pattern/random sets.
- **Study notes:** Compare directly with `CRC32CW` to validate polynomial switch behavior independent of width.

