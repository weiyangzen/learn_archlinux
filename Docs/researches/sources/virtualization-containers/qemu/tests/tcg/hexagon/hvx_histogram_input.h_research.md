# Research: sources/virtualization-containers/qemu/tests/tcg/hexagon/hvx_histogram_input.h

Source group: `group-036918-82fe1bc739c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/Makefile.target`
- **Purpose:** Build/run config for Hexagon TCG tests, including per-test compiler flags and target ISA selection.
- **Important symbols/config:** `EXTRA_RUNS=` (gdb-disabled path), global `CFLAGS` suppressions, pattern rule for `.S` + `crt.S`, `HEX_TESTS` list, per-test overrides (`-mv66`, `-mv67t`, `-mv71`, `-mhvx`).
- **Dependencies:** `SRC_PATH`, `CC`, `LDFLAGS`, `CROSS_CC_GUEST_CFLAGS`, optional `CONFIG_PLUGIN`.
- **Integration role:** Registers tests into `TESTS += $(HEX_TESTS)` and encodes revision/HVX-specific build behavior so runtime validation matches intended CPU feature level.
- **Risks/study notes:** Heavy reliance on exact compiler behavior/ISA flags; wrong `-mv*` or optimizer behavior can invalidate test intent (notably `check_rev_gating`, `test-plugin-set-pc`).

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/atomics.c`
- **Purpose:** Validate 32/64-bit atomic increment/decrement using Hexagon `memw_locked`/`memd_locked` loops under pthread contention.
- **Important symbols/config:** `atomic_inc32/64`, `atomic_dec32/64`, `LOOP_CNT`, volatile globals `tick32/tick64`, `err`, `check32/check64`.
- **Dependencies:** `pthread`, inline Hexagon asm, `hex_test.h`.
- **Integration role:** Confirms TCG lock/store-conditional semantics and forward progress in multithreaded Linux-user execution.
- **Risks/study notes:** Uses `volatile` + inline asm memory clobbers; correctness depends on emulator faithfully modeling lock semantics and predicate `p0` retry behavior.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/brev.c`
- **Purpose:** Test bit-reversed addressing (`:brev`) for loads/stores across byte/half/word/dword forms, including `.new` and `.H` variants.
- **Important symbols/config:** `NBITS=8`, `SIZE=256`, `bitreverse()`, `BREV_LOAD_*`, `BREV_STORE_*`, generated test macros.
- **Dependencies:** Inline Hexagon asm using `m0`, aligned buffers, `hex_test.h`.
- **Integration role:** Exercises specialized addressing mode and packet/new-value store semantics in TCG.
- **Risks/study notes:** Macro-heavy; subtle type/sign-extension checks (`sext8`) and shift/inc math are easy regression points.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/check_rev_gating.c`
- **Purpose:** Ensure instructions newer than selected CPU revision fault with `SIGILL`.
- **Important symbols/config:** `TRY_FUNC(NAME, WORD)` macro embeds raw opcodes via `.word`, `handle_sigill` rewrites `ucontext` (`r0`, `pc`), counters `signals_handled/expected_signals`.
- **Dependencies:** `sigaction`, `ucontext_t`, ELF CPU selection from `-mv66` (set in Makefile).
- **Integration role:** Verifies decoder revision gating plus Linux-user signal delivery/resume path.
- **Risks/study notes:** Architecture-context field names (`uc_mcontext.r0/pc`) are ABI-sensitive; test assumes opcode encodings remain accurate.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/circ.c`
- **Purpose:** Validate circular addressing (`:circ`) load/store behavior for immediate and register increment forms, including legacy v3 `K` scheme.
- **Important symbols/config:** `build_mreg()` bit packing, `CIRC_LOAD_*`/`CIRC_STORE_*` macro families, generated tests for signed/unsigned widths and `.new`/`.H`.
- **Dependencies:** Inline Hexagon asm (`m0/m1`, `cs0/cs1`, `I`), aligned test buffers, `hex_test.h`.
- **Integration role:** Broad functional coverage for circular address-generation unit semantics in TCG.
- **Risks/study notes:** Very dense macro metaprogramming; hardest parts are expected-index math (`check_load`, `circ_val_*`) and negative-increment wrap rules.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/crt.S`
- **Purpose:** Minimal assembly runtime helpers for assembly-only tests.
- **Important symbols/config:** `pass` and `fail` labels call `trap0(#1)` with `SYS_exit_group=94`, status in `r0`.
- **Dependencies:** Linux syscall ABI for Hexagon.
- **Integration role:** Shared termination path for `.S` test binaries built without libc (`-nostdlib`).
- **Risks/study notes:** Assumes syscall numbers and trap convention are stable.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/dual_stores.c`
- **Purpose:** Check ordering semantics of two stores in one VLIW packet with overlapping addresses.
- **Important symbols/config:** `dual_stores()` packet with `memw` then `memb`; union `Dual` overlays `int32_t` and low byte.
- **Dependencies:** Inline packet asm, `hex_test.h`.
- **Integration role:** Validates slot execution/commit ordering as modeled by TCG.
- **Risks/study notes:** Endianness/address-overlap assumptions are implicit in expected `0x123456ff`.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/first.S`
- **Purpose:** Minimal “hello + exit” sanity binary for target bring-up.
- **Important symbols/config:** `_start`, `SYS_write`, `SYS_exit_group`, `str` in `.rodata`, ABI note section `.note.ABI-tag`.
- **Dependencies:** Linux syscall ABI via `trap0(#1)`.
- **Integration role:** Smoke-test for startup, syscalls, and assembler/link pipeline.
- **Risks/study notes:** ABI-tag/vendor comment indicates debugger/toolchain compatibility sensitivity.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/float_convd.ref`
- **Purpose:** Golden reference outputs for double-origin conversion tests under multiple rounding modes.
- **Important symbols/config:** Sections per rounding mode; cases include NaN/Inf/denorm/extremes; expected converted values and flags (`INVALID`, `INEXACT`, `UNDERFLOW`, `OVERFLOW`).
- **Dependencies:** Consumed by test harness (not shown here) as expected stdout.
- **Integration role:** Regression oracle for FP conversion semantics in emulator.
- **Risks/study notes:** Large, brittle baseline; duplicated entries and formatting consistency matter for diff-based checks.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/float_convs.ref`
- **Purpose:** Golden reference for single-origin conversions to double/int/uint across rounding modes.
- **Important symbols/config:** Similar structure to `float_convd.ref`, with signaling/quiet NaN behavior and saturating integer outcomes.
- **Dependencies:** Paired with converter test executable output comparison.
- **Integration role:** Defines canonical expected semantics for scalar FP conversion pipeline.
- **Risks/study notes:** Must stay synchronized with textual output format of generator test.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/float_madds.ref`
- **Purpose:** Golden reference for fused multiply-add/sub behavior over broad operand matrix and rounding modes.
- **Important symbols/config:** Enumerated `op`/`res` lines with flags; includes special-case comment `# LP184149`.
- **Dependencies:** Producer test (likely FP MAD test binary) and diff-based runner.
- **Integration role:** High-coverage oracle for NaN propagation, overflow/underflow, signed zero, and rounding-mode differences.
- **Risks/study notes:** Extremely large fixture; easy to break with minor format drift or subtle FP model change.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/fpstuff.c`
- **Purpose:** Comprehensive FP behavior test suite for status flags, NaN canonicalization, min/max semantics, reciprocal approximations, conversions, constants, and `dfmpy*`.
- **Important symbols/config:** `check_fpstatus*`, `CLEAR_FPSTATUS`, many targeted check functions (`check_sfrecipa`, `check_canonical_NaN`, `check_float2int_convs`, etc.).
- **Dependencies:** `hex_test.h` constants/macros, inline Hexagon FP asm, `<float.h>` (`DBL_MIN/MAX`).
- **Integration role:** Central FP conformance stress-test for TCG Hexagon.
- **Risks/study notes:** Uses raw bit patterns and USR flag bits; any flag-setting policy divergence shows up immediately.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/hex_sigsegv.c`
- **Purpose:** Verify packet-level store atomicity on fault: if one store faults, companion store must not commit.
- **Important symbols/config:** `should_not_change`, SIGSEGV handler with `setjmp/longjmp`, packet writing to valid global and NULL.
- **Dependencies:** `sigaction`, `setjmp`, inline packet asm, `hex_test.h`.
- **Integration role:** Confirms exception/rollback behavior for multi-store packet execution.
- **Risks/study notes:** Signal/longjmp interactions can hide failures if handler setup/reset is wrong.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/hex_test.h`
- **Purpose:** Shared test utilities and architecture constants for Hexagon tests.
- **Important symbols/config:** `check32/check64/check*_ne/chk_error`, USR flag bit definitions, macros to clear USR bits, canonical FP bit constants (`SF_*`, `DF_*`).
- **Dependencies:** Requires global `err` and `stdio` in including test files.
- **Integration role:** Common assertion and FP-control vocabulary across the suite.
- **Risks/study notes:** Header defines global `const` objects (not `static`); multi-TU linkage behavior depends on compiler mode but is fine for per-test single binary pattern used here.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/hvx_histogram.c`
- **Purpose:** C harness comparing scalar reference histogram vs HVX assembly implementation.
- **Important symbols/config:** `vector_len=128`, `width=275`, `height=20`, padded `stride`, `hvx_histogram()` chunking heuristic `n = 8192 / width`.
- **Dependencies:** `hvx_histogram_row()` from assembly, included image data header.
- **Integration role:** Functional correctness test for HVX vector kernel and host/test integration.
- **Risks/study notes:** Chunking logic advances `src` by `n*stride`; correctness depends on `k` and pointer stepping pairing.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/hvx_histogram_input.h`
- **Purpose:** Static pixel dataset embedded into the HVX histogram test.
- **Important symbols/config:** Row-major byte literals used to initialize `input[height][stride]`.
- **Dependencies:** Included by `hvx_histogram.c`.
- **Integration role:** Deterministic workload for reference-vs-HVX comparison.
- **Risks/study notes:** Data file is large and mostly opaque; accidental edits are hard to review and can mask algorithm regressions.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/hvx_histogram_row.S`
- **Purpose:** HVX assembly kernel computing per-row histogram and accumulating into 256-bin `hist`.
- **Important symbols/config:** Uses `vhist`, predicate-tail handling (`q0 = vsetq(r5)`), nested loops (`loop0/loop1`), wide register-file accumulation then horizontal reduction with `vshuff`/`vdmpy`/`vadd`, writes 8 vector blocks to histogram bins.
- **Dependencies:** Hexagon HVX ISA, calling convention (`r0..r4` args), external C caller.
- **Integration role:** Performance-critical implementation under test by `hvx_histogram.c`.
- **Risks/study notes:** Very sensitive to packetization and register lifetimes; maintenance requires ISA-level understanding.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/hexagon/hvx_histogram_row.h`
- **Purpose:** Function declaration for the HVX histogram kernel.
- **Important symbols/config:** `void hvx_histogram_row(uint8_t *src, int stride, int width, int height, int *hist);`
- **Dependencies:** `stdint.h` types via includer context.
- **Integration role:** C/ASM interface contract between harness and kernel.
- **Risks/study notes:** Signature stability is critical; mismatch with assembly calling expectations breaks silently.

