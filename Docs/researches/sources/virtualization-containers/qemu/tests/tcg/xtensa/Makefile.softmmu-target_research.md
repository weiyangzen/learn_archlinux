# Research: sources/virtualization-containers/qemu/tests/tcg/xtensa/Makefile.softmmu-target

Source group: `group-036983-08eaae64cd59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/Makefile.softmmu-target`
- **Purpose:** Build/run Xtensa TCG system tests for a specific core (`dc232b`) only when QEMU reports support.
- **Key symbols/config:** `CORE=dc232b`, `XTENSA_USABLE_TESTS` (filters out `crt`, `vectors`), `QEMU_OPTS` (`-M sim -cpu dc232b -semihosting -icount 6 -kernel`), `LDFLAGS=-Tlinker.ld -nostartfiles -nostdlib`.
- **Dependencies:** `linker.ld.S`, `macros.inc`, `crt.S`, `vectors.S`, core headers in `target/xtensa/core-dc232b`.
- **Integration role:** Entry point for test discovery, build rules (`%.o`, `%`), and runtime wiring in TCG harness.
- **Risks/study notes:** Entire suite silently skipped if CPU absent; multiarch explicitly disabled (`undefine MULTIARCH_TESTS`).

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/crt.S`
- **Purpose:** Minimal startup/runtime stub for bare-metal test binaries.
- **Key symbols/config:** `_start`, optional window init (`windowstart/windowbase`), stack from `_fstack`, PS init `0x4000f`, `call0 main`, exit via `simcall`.
- **Dependencies:** `_fstack` from linker script; `main` from `test_suite` macro; semihosting `simcall`.
- **Integration role:** Common CRT linked into every usable Xtensa test.
- **Risks/study notes:** Hard-coded PS mode and semihosting exit ABI assumptions.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/fpu.h`
- **Purpose:** Shared FP/DFP constants and macro test scaffolding.
- **Key symbols/config:** `DFPU`, rounding modes (`FCR_RM_*`), status flags (`FSR_*`), canonical float bit patterns (`F32_*`, `F64_*`), macro families `test_op{1,2,3}*`.
- **Dependencies:** Expects caller-defined `movfp`/`check_res`; uses helpers from `macros.inc` (`assert`, `set_vector`, `test_fail`).
- **Integration role:** Centralizes FP expectations across `test_fp*`/`test_dfp*`.
- **Risks/study notes:** Very macro-heavy; behavior differs by DFPU/FPU2K and rounding bits, easy to misread without expansion.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/linker.ld.S`
- **Purpose:** Xtensa test memory map + vector/text/data section layout.
- **Key symbols/config:** ROM/RAM regions, vector placement at Xtensa-defined VADDRs, `_fstack` provider, endianness-based `OUTPUT_FORMAT`.
- **Dependencies:** `core-isa.h` hardware constants (`XCHAL_*`).
- **Integration role:** Guarantees exception vectors and code land at architecturally meaningful addresses for tests.
- **Risks/study notes:** Correctness depends on `core-isa.h`; bad vector addresses break most exception tests.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/macros.inc`
- **Purpose:** Common test harness macros (suite lifecycle, assertion, vector hook, failure bookkeeping).
- **Key symbols/config:** `test_suite`, `test`, `test_end`, `test_suite_end`, `assert`, `set_vector`, `test_fail`, `exit`.
- **Dependencies:** Vector handler globals from `vectors.S`; semihosting `simcall`.
- **Integration role:** Uniform pass/fail protocol and shared control flow for all assembly tests.
- **Risks/study notes:** Uses fixed labels/symbols (`status`, `result`, label `99`), so macro ordering matters.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_b.S`
- **Purpose:** Register-based branch instruction validation.
- **Key symbols/config:** Tests `bnone/beq/blt/bltu/ball/bbc/bbci/bany/bne/bge/bgeu/bnall/bbs/bbsi`; endian-conditional `BIT` definitions.
- **Dependencies:** `macros.inc`, `core-isa.h` (`XCHAL_HAVE_BE`).
- **Integration role:** Verifies branch decision semantics including bit-indexing/endian-sensitive cases.
- **Risks/study notes:** Many local labels reused; endian branches are easy regression points.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_bi.S`
- **Purpose:** Immediate branch instruction tests.
- **Key symbols/config:** `beqi/bnei/blti/bgei/bltui/bgeui`.
- **Dependencies:** `macros.inc`.
- **Integration role:** Complements `test_b.S` by covering immediate compare forms.
- **Risks/study notes:** Signed vs unsigned paths are key distinction.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_boolean.S`
- **Purpose:** Boolean register-file instruction check.
- **Key symbols/config:** Runs only with `XCHAL_HAVE_BOOLEANS`; tests `all4` and BR side effects.
- **Dependencies:** `macros.inc`.
- **Integration role:** Feature-gated coverage of boolean extension state behavior.
- **Risks/study notes:** Minimal scope; only one op currently exercised.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_break.S`
- **Purpose:** Debug exception behavior (`break`, ibreak, dbreak, icount).
- **Key symbols/config:** `debug_vector`, `EPC_DEBUG`, macros `check_dbreak`, `dbreak_test`; extensive `XCHAL_HAVE_DEBUG/NUM_IBREAK/NUM_DBREAK` gating.
- **Dependencies:** `macros.inc`, debug SRs, vector handlers.
- **Integration role:** High-value validation of debug cause priority and precise EPC/PS capture.
- **Risks/study notes:** Timing/state sensitive; icount priority tests can be brittle in emulator changes.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_bz.S`
- **Purpose:** Zero/non-zero branch primitives.
- **Key symbols/config:** `_beqz/_bnez/bltz/bgez`.
- **Dependencies:** `macros.inc`.
- **Integration role:** Basic control-flow sanity checks.
- **Risks/study notes:** Straightforward; mostly regression guard for decode/condition logic.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_cache.S`
- **Purpose:** Cache/prefetch ops and cache-related exception behavior.
- **Key symbols/config:** Overrides `test_init` to invalidate/unlock cache; `cache_fault` macro validates `epc1/excvaddr/exccause`; many `XCHAL_*CACHE*` gates.
- **Dependencies:** `macros.inc`, MMU/cache config constants.
- **Integration role:** Covers privileged cache instructions and miss/fault semantics.
- **Risks/study notes:** Highly configuration-dependent; some paths compile out on small cores.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_clamps.S`
- **Purpose:** Signed clamp immediate instruction tests.
- **Key symbols/config:** `clamps` with edge/extreme values, gated by `XCHAL_HAVE_CLAMPS`.
- **Dependencies:** `macros.inc`.
- **Integration role:** Validates saturation boundaries.
- **Risks/study notes:** Narrow instruction coverage but good boundary vectors.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_dfp0_arith.S`
- **Purpose:** Double-precision arithmetic behavior including NaN/Inf/rounding/flags.
- **Key symbols/config:** `movfp` via `wfrd`, `check_res` via `rfrd/rfr`; tests `add.d/sub.d/mul.d/madd.d`.
- **Dependencies:** `macros.inc`, `fpu.h`, `XCHAL_HAVE_DFP`.
- **Integration role:** Primary DFP arithmetic conformance suite.
- **Risks/study notes:** Encodes nuanced NaN priority rules; sensitive to spec interpretation.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_exclusive.S`
- **Purpose:** Exclusive load/store pair semantics.
- **Key symbols/config:** `l32ex/s32ex/getex/clrex`, `atomctl` init, gated by `XCHAL_HAVE_EXCLUSIVE`.
- **Dependencies:** `macros.inc`.
- **Integration role:** Validates atomic reservation/write outcome bits.
- **Risks/study notes:** Single-core synthetic checks only; no concurrent interference modeled.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_extui.S`
- **Purpose:** Exhaustive immediate bitfield extract testing.
- **Key symbols/config:** Macro loops over `shiftimm` and `maskimm`, compile-time `.if shift+mask<=32`.
- **Dependencies:** `macros.inc`.
- **Integration role:** Dense coverage for `extui` decode/bit math.
- **Risks/study notes:** Good combinational coverage; relies on assembler constant evaluation.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_flix.S`
- **Purpose:** FLIX bundle execution/dependency behavior.
- **Key symbols/config:** Curly-brace bundled issue groups, `.w18` branch form, loop/bundle dependency checks; gated by `XCHAL_HAVE_FLIX3`.
- **Dependencies:** `macros.inc`.
- **Integration role:** Ensures translator handles multi-op FLIX packets and operand hazards.
- **Risks/study notes:** Packets are decode-sensitive; regressions likely in instruction grouping logic.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_fp0_arith.S`
- **Purpose:** Single-precision arithmetic + NaN model differences (DFPU vs FPU2000).
- **Key symbols/config:** Tests `add.s/sub.s/mul.s/madd.s/msub.s`; conditional sections for `DFPU`.
- **Dependencies:** `macros.inc`, `fpu.h`, `XCHAL_HAVE_FP`.
- **Integration role:** Core FP arithmetic conformance for scalar FP.
- **Risks/study notes:** Dual-behavior expectations are intentional; easy to break if model selection changes.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_fp0_conv.S`
- **Purpose:** Float/int conversion semantics with scaling and rounding modes.
- **Key symbols/config:** Macros `test_ftoi*`, `test_itof*`; ops `round/trunc/floor/ceil/utrunc/float/ufloat`.
- **Dependencies:** `macros.inc`, `fpu.h`, `XCHAL_HAVE_FP`.
- **Integration role:** High-coverage conversion edge-case suite (NaN, inf, overflow, signedness).
- **Risks/study notes:** Extensive expected constants; mistakes are hard to audit without spec cross-check.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_fp0_div.S`
- **Purpose:** Division algorithm instruction sequence validation (`FP_DIV` path).
- **Key symbols/config:** `divs_seq` macro builds division from primitive FP ops; `div_s` wrapper.
- **Dependencies:** `macros.inc`, `fpu.h`, `XCHAL_HAVE_FP_DIV`.
- **Integration role:** Tests both arithmetic results and FSR flags for divide scenarios.
- **Risks/study notes:** Macro is complex and order-dependent; good candidate for stepwise debugging notes.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_fp0_sqrt.S`
- **Purpose:** Square-root sequence correctness (`FP_SQRT` path).
- **Key symbols/config:** `sqrt_seq` macro, checks normal/identity/negative input behavior.
- **Dependencies:** `macros.inc`, `fpu.h`, `XCHAL_HAVE_FP_SQRT`.
- **Integration role:** Covers sqrt micro-sequence translation and flagging.
- **Risks/study notes:** Similar complexity to division sequence; subtle state propagation.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_fp1.S`
- **Purpose:** FP compare predicates and conditional move instructions.
- **Key symbols/config:** `test_ord_all` matrix for ordered/unordered cases, NaN signaling behavior, `mov*` FP conditional moves.
- **Dependencies:** `macros.inc`, `fpu.h`, `XCHAL_HAVE_FP`.
- **Integration role:** Ensures boolean predicate setting and predicated FP moves are spec-correct.
- **Risks/study notes:** NaN-related `FSR_V` expectations differ by op class; easy regression hotspot.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_fp_cpenable.S`
- **Purpose:** Verify FP coprocessor access traps when disabled.
- **Key symbols/config:** Disables `cpenable`, executes `rur fsr`, expects exception cause `32`.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_FP`.
- **Integration role:** Permission/control-path check for FP subsystem.
- **Risks/study notes:** Minimal but important for privilege model.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_interrupt.S`
- **Purpose:** Interrupt masking, software interrupt triggering, priority, and return-state behavior.
- **Key symbols/config:** Soft IRQ mask derivation macros, `clear_interrupts`, `check_l1`, tests for `rsil/waiti/user/high-level/rfi`.
- **Dependencies:** `macros.inc`, `core-isa.h` interrupt layout constants.
- **Integration role:** Broad validation of interrupt entry semantics and PS bits.
- **Risks/study notes:** Strongly feature/topology dependent (`INTLEVEL` availability).

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_load_store.S`
- **Purpose:** Load/store correctness, alignment handling, and exception behavior.
- **Key symbols/config:** Macro families `load_ok_test`, `load_unaligned_test`, `store_ok_test`, `store_unaligned_test`; gates on `XCHAL_UNALIGNED_*`.
- **Dependencies:** `macros.inc`, config macros for hardware unaligned support.
- **Integration role:** Covers data access semantics including strict/relaxed alignment cores.
- **Risks/study notes:** Dual compile-time paths make behavior dependent on core config.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_loop.S`
- **Purpose:** Hardware loop instruction and loop-register semantics.
- **Key symbols/config:** `loop/loopnez/loopgtz`, manual `lcount/lbeg/lend`, invalidation tests.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_LOOPS`.
- **Integration role:** Validates loop control side effects and edge interrupt-like modes (`EXCM`).
- **Risks/study notes:** Branch-in-loop interactions are subtle translator stress cases.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_lsc.S`
- **Purpose:** FP/DFP load-store with immediate/indexed and post-update addressing.
- **Key symbols/config:** Single-precision `lsi/ssi/lsx/ssx` and DFP `ldi/sdi/ldx/sdx`; endianness-aware `F64_HIGH_OFF`.
- **Dependencies:** `macros.inc`, `fpu.h`, `XCHAL_HAVE_FP`/`XCHAL_HAVE_DFP`.
- **Integration role:** Verifies FP memory ops update base register and move correct lane bits.
- **Risks/study notes:** Endianness handling is key for DFP assertions.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_mac16.S`
- **Purpose:** Comprehensive MAC16 datapath and accumulator behavior.
- **Key symbols/config:** `mul/mula/muls` variants across operand sources (`a*`/`m*`), `ACCLO/ACCHI`, `ldinc/lddec`, combined load+MAC forms.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_MAC16`.
- **Integration role:** Deep extension coverage including accumulator sign extension correctness.
- **Risks/study notes:** Very macro-dense; good to trace with expanded assembly for failures.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_max.S`
- **Purpose:** Signed/unsigned max instruction correctness.
- **Key symbols/config:** `max`, `maxu`, includes aliasing cases (`dst==src`).
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_MINMAX`.
- **Integration role:** Arithmetic comparison extension sanity.
- **Risks/study notes:** Small but checks destructive-destination behavior.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_min.S`
- **Purpose:** Signed/unsigned min instruction correctness.
- **Key symbols/config:** `min`, `minu` with aliasing patterns.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_MINMAX`.
- **Integration role:** Pairs with `test_max.S` for min/max extension completeness.
- **Risks/study notes:** Similar regression profile as max tests.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_mmu.S`
- **Purpose:** Full MMU/TLB behavior suite, including autoload and cross-page execution.
- **Key symbols/config:** `pt_setup`, `go_ring`, auto-TLB assertions, many explicit exception cause checks, spanning-way handling.
- **Dependencies:** `macros.inc`, heavy `XCHAL_HAVE_PTP_MMU`/MMU constants, vector handlers.
- **Integration role:** One of the highest-value integration tests for privileged memory translation logic.
- **Risks/study notes:** Very stateful and long; failures require careful phase-by-phase tracing (TLB init, ring transitions, vector target).

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_mul16.S`
- **Purpose:** 16-bit multiply instruction behavior (signed/unsigned).
- **Key symbols/config:** `mul16u` and `mul16s` across sign combinations and aliasing.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_MUL16`.
- **Integration role:** Extension-level arithmetic correctness.
- **Risks/study notes:** Deterministic; mostly decode/ALU guard.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_mul32.S`
- **Purpose:** 32-bit low multiply (`mull`) validation.
- **Key symbols/config:** `mull` only; notes missing `muluh/mulsh` on `dc232b`.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_MUL32`.
- **Integration role:** Base 32-bit multiply coverage for this core.
- **Risks/study notes:** Coverage intentionally limited by core capabilities.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_nsa.S`
- **Purpose:** Leading sign/zero bit count operations.
- **Key symbols/config:** `nsa`, `nsau` edge vectors (0, all-ones, patterned values).
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_NSA`.
- **Integration role:** Bit-manipulation instruction verification.
- **Risks/study notes:** Clear edge-case assertions; low complexity.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_phys_mem.S`
- **Purpose:** Fault behavior for non-physical mappings (with and without MMU page-table fetch path).
- **Key symbols/config:** Optional MMU setup in `test_init`; tests instruction/read/write faults and expected causes.
- **Dependencies:** `macros.inc`, optionally `XCHAL_HAVE_PTP_MMU`.
- **Integration role:** Validates physical address space fault classification.
- **Risks/study notes:** Cause codes differ by MMU/non-MMU path; keep those distinctions explicit.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_quo.S`
- **Purpose:** Quotient instructions (`quou`, `quos`) including divide-by-zero exceptions.
- **Key symbols/config:** Sign combinations, overflow case (`0x80000000 / -1`), expected exccause `6`.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_DIV32`.
- **Integration role:** Integer division arithmetic + trap-path coverage.
- **Risks/study notes:** Signed overflow semantics explicitly tested.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_rem.S`
- **Purpose:** Remainder instructions (`remu`, `rems`) + divide-by-zero handling.
- **Key symbols/config:** Same sign matrix as quotient tests; overflow remainder behavior.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_DIV32`.
- **Integration role:** Complements quotient tests for full divide unit behavior.
- **Risks/study notes:** Ensure interpreter/JIT agree on signed remainder rules.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_rst0.S`
- **Purpose:** Base integer ALU operations and scaled add/sub variants.
- **Key symbols/config:** `and/or/xor/add/sub`, and gated `addx{2,4,8}/subx{2,4,8}`.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_ADDX`.
- **Integration role:** Foundational ALU regression suite.
- **Risks/study notes:** Includes destructive destination alias cases.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_s32c1i.S`
- **Purpose:** Atomic compare-and-store instruction behavior.
- **Key symbols/config:** `s32c1i`, `scompare1`; optional `atomctl` init for newer HW versions.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_S32C1I`.
- **Integration role:** Tests success/fail write semantics for LL/SC-like primitive.
- **Risks/study notes:** Version-gated atomctl path (`XCHAL_HW_VERSION >= 230000`).

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_sar.S`
- **Purpose:** Shift amount register (`sar`) write paths and derived setters.
- **Key symbols/config:** Exercises `wsr sar`, `ssr`, `ssl`, `ssa8l`, `ssa8b`, `ssai`; masks expected SAR domain.
- **Dependencies:** `macros.inc`.
- **Integration role:** Ensures consistent SAR normalization across instruction families.
- **Risks/study notes:** Important for downstream variable-shift correctness.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_sext.S`
- **Purpose:** Sign-extension instruction correctness.
- **Key symbols/config:** `sext` for multiple bit widths and same-register destination cases.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_SEXT`.
- **Integration role:** Bitfield/sign logic coverage.
- **Risks/study notes:** Good edge-value set; low structural complexity.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_shift.S`
- **Purpose:** Broad shift/rotate-source behavior across immediate and SAR-controlled forms.
- **Key symbols/config:** Macro framework for `slli/srai/srli/sll/srl/sra/src` plus SAR-direct variants.
- **Dependencies:** `macros.inc`, SAR semantics from architecture.
- **Integration role:** Stresses both shift instructions and SAR interaction paths.
- **Risks/study notes:** Compile-time expected-value math is dense; failures may be macro-calculation vs emulator mismatch.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_sr.S`
- **Purpose:** Special-register access permission matrix (`rsr/wsr/xsr`) across many SRs.
- **Key symbols/config:** Endian-dependent raw op-byte emission (`LOW__SR`, `HI_*`), `test_sr_mask` expects trap/non-trap by feature.
- **Dependencies:** `macros.inc`, extensive `XCHAL_*` feature macros.
- **Integration role:** Central conformance check for SR accessibility and exception behavior.
- **Risks/study notes:** High maintenance surface; feature table drift can cause many false failures.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_timer.S`
- **Purpose:** Cycle counter and compare-timer interrupt behavior.
- **Key symbols/config:** `make_ccount_delta`, per-timer vector selection macros, masked/unmasked interrupt timing tests.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_CCOUNT`, timer count/interrupt-level constants.
- **Integration role:** Validates timer scheduling, pending bits, and interrupt dispatch.
- **Risks/study notes:** Timing-loop based; potentially sensitive to emulation timing model changes.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/test_windowed.S`
- **Purpose:** Register window mechanism correctness (overflow/underflow, `retw`, `rotw`, `call4/8/12`, `entry`, `movsp`).
- **Key symbols/config:** Heavy macro generation (`all_overflow_tests`, `all_entry_overflow_tests`), explicit vector handler rewiring.
- **Dependencies:** `macros.inc`, `XCHAL_HAVE_WINDOWED`, vector sections from `vectors.S`.
- **Integration role:** Deep validation of one of Xtensa’s most architecture-specific features.
- **Risks/study notes:** Complex control flow and PS/window state transitions; difficult but high-value debugging target.

### `sources/virtualization-containers/qemu/tests/tcg/xtensa/vectors.S`
- **Purpose:** Defines vector stubs and per-vector handler indirection storage.
- **Key symbols/config:** `vector` macro emits `.vector.<name>` + `.vector.<name>.text`, `handler_<name>` pointer word, default fail `simcall`.
- **Dependencies:** `core-isa.h` for conditional vector set; `set_vector` macro in `macros.inc` writes handler pointers.
- **Integration role:** Shared exception/interrupt dispatch backbone used by nearly all trap-oriented tests.
- **Risks/study notes:** Any change to vector prologue/epilogue affects EPC/EXCSAVE expectations across suite.

