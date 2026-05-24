# Research: sources/virtualization-containers/qemu/tests/tcg/hexagon/test_pnew_jump_loads.c

Source group: `group-036919-d5c031cba456`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/hvx_misc.c`
- **Purpose:** Broad HVX semantic regression suite for `.tmp/.cur/.new`, aligned vs unaligned vector memory ops, predicated behavior, saturating arithmetic, pair semantics, and macro-generated ALU/predicate tests.
- **Key symbols/config:** `err`; global buffers from `hvx_misc.h`; tests like `test_load_tmp*`, `test_masked_store`, `test_max_temps`; macro-expanded `TEST_VEC_OP*` and `TEST_PRED_OP2`.
- **Dependencies:** `hvx_misc.h` (buffer layout, check helpers, test macros), inline Hexagon HVX asm, libc (`memset`, `memcpy`).
- **Integration role:** Core HVX misc coverage for QEMU TCG Hexagon; `main()` runs all cases and emits `PASS/FAIL`.
- **Risks:** Very sensitive to packet timing/new-value semantics; heavy inline-asm clobber assumptions; expected values encode precise architectural edge behavior.
- **Study notes:** Start with `.tmp/.cur/.new` tests, then aligned/unaligned `vmem/vmemu/vmemu store`, then macro-generated ALU/predicate cases.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/hvx_misc.h`
- **Purpose:** Shared HVX test harness types/macros/data for `hvx_misc`-style tests.
- **Key symbols/config:** `MMVector` union (128B max vector), `MAX_VEC_SIZE_BYTES`, `BUFSIZE/OUTSIZE/MASKMOD`, aligned globals (`buffer0/1/mask/output/expect`), `init_buffers()`, `CHECK_OUTPUT_FUNC`, operation/predicate test macros.
- **Dependencies:** `err` defined by including C file; stdint/stdio.
- **Integration role:** Centralizes expected-value computation and generic test generation.
- **Risks:** Globals in header imply single translation unit usage pattern; predicate mask expression `i + j % MASKMOD` relies on C precedence.
- **Study notes:** Understand this header first; most HVX test files are thin wrappers around these macros/buffers.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/invalid-encoding.c`
- **Purpose:** Verifies invalid instruction encodings trap as `SIGILL`.
- **Key symbols/config:** `resume_pc`, `handle_sigill`, `test_invalid_duplex`, `test_invalid_nonduplex`; raw `.word` encodings.
- **Dependencies:** Linux user-mode signal/ucontext behavior (`uc_mcontext.r0/pc`).
- **Integration role:** Decoder/translator negative tests for illegal encodings.
- **Risks:** Host ABI/ucontext field naming is architecture-specific; brittle if signal frame layout changes.
- **Study notes:** Pattern is “inject bad word, recover via handler, assert `SIGILL` value in `r0`”.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/invalid-slots.c`
- **Purpose:** Ensures invalid packet slot assignment is rejected (`SIGILL`).
- **Key symbols/config:** `test_invalid_slots` emits packet with conflicting slot usage via `.word`; same resume-via-signal pattern.
- **Dependencies:** Same signal/ucontext mechanism as other illegal-instruction tests.
- **Integration role:** Packet formation validity test, complementing invalid-encoding coverage.
- **Risks:** Encoding comments and `.word` constants must stay aligned with decoder rules.
- **Study notes:** Compare with `invalid-encoding.c` and `multiple-writes.c` for shared fault-handling idiom.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/load_align.c`
- **Purpose:** Tests `mem{b,h}_fifo` load-align instructions across 8 addressing modes (16 variants).
- **Key symbols/config:** Macro families `LOAD_*`, `TEST_*` for `_io,_ur,_ap,_pr,_pbr,_pi,_pci,_pcr`; aligned `buf`.
- **Dependencies:** `hex_test.h` (`check64/checkp`), inline asm using `m0/m1/cs0/cs1`.
- **Integration role:** Addressing-mode and pointer-update semantics regression suite.
- **Risks:** Circular/bit-reverse modes are easy to mis-implement; expected values hardcode precise byte-lane evolution.
- **Study notes:** Read one mode end-to-end (`_io`) then map the same assertion pattern to other modes.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/load_unpack.c`
- **Purpose:** Validates unpacking loads (`memubh/membh` forms) for signed/unsigned and 2-/4-element variants across addressing modes.
- **Key symbols/config:** `BxW_LOAD_*`, `TEST_*`; `init_buf()` seeds alternating sign bits.
- **Dependencies:** `hex_test.h`; addressing mode state registers (`m0/m1/cs0/cs1`).
- **Integration role:** Checks sign/zero extension correctness plus address-update behavior.
- **Risks:** Expected literals are dense; one apparent odd literal formatting (`0x0040083`) is easy to misread.
- **Study notes:** Separate concerns: extension behavior vs pointer progression.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/mem_noshuf.c`
- **Purpose:** Verifies `:mem_noshuf` packet ordering, especially overlap cases (store-before-load semantics).
- **Key symbols/config:** Macro-generated store/load width combinations (`MEM_NOSHUF32/64`), predicated/cancel helpers (`pred_*`, `cancel_*`), `Memory` union.
- **Dependencies:** `hex_test.h`, inline packet attributes.
- **Integration role:** Critical memory-ordering semantic test for TCG packet execution.
- **Risks:** Overlap-dependent expected results are highly sensitive to execution ordering; predicate polarity mistakes are easy.
- **Study notes:** Focus first on same-address cases, then predicated cancellation and post-increment variants.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/mem_noshuf_exception.c`
- **Purpose:** Ensures `:mem_noshuf` exception behavior is transactional (faulting store does not commit).
- **Key symbols/config:** `should_not_change`, `ok_to_change`, `segv_caught`, `sig_segv`, `setjmp/longjmp`.
- **Dependencies:** POSIX signals/jmp; `hex_test.h`.
- **Integration role:** Exception-atomicity regression for packet semantics.
- **Risks:** Control flow relies on signal delivery and longjmp correctness; pointer cast checks (`(int)p`) are simplistic.
- **Study notes:** Two key assertions: faulting load prevents store commit; false-predicated load neither faults nor post-increments.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/misc.c`
- **Purpose:** Large scalar semantic suite for assorted Hexagon behaviors: `.new`, predication, control regs, compare/jump timing, CABAC gating, bitcount, rounding, etc.
- **Key symbols/config:** Many inline helpers (`S4_*`, `L2_ploadrifnew_pi`, `cmpnd_cmp_jump`, `SL2_return_tnew`, `decbin`, `auto_and`); `CORE_HAS_CABAC`.
- **Dependencies:** `hex_test.h`, arch macro `__HEXAGON_ARCH__`.
- **Integration role:** Catch-all regression bucket for non-HVX core semantics.
- **Risks:** Very broad scope; architecture-conditional paths can hide regressions on some targets.
- **Study notes:** Treat as thematic clusters: store-new tests, predication timing, control-register aliasing, math primitives.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/multi_result.c`
- **Purpose:** Tests instructions with multiple architectural outputs (GPR + predicate + USR flags).
- **Key symbols/config:** Wrappers for `sfrecipa`, `sfinvsqrta`, `vacsh`, `vminub`, `add/sub :carry`.
- **Dependencies:** `hex_test.h`; direct `usr` manipulation for overflow-bit inspection.
- **Integration role:** Validates helper lowering where one instruction returns data plus side-channel state.
- **Risks:** Requires correct predicate materialization and USR side effects in same packet.
- **Study notes:** `vacsh` is the richest case (value + predicate + overflow bit).

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/multiple-writes.c`
- **Purpose:** Validates duplicate-destination register write detection rules.
- **Key symbols/config:** `test_legal_predicated`, `test_static_pair_overlap`, `test_mixed_writes`, `test_zero`; `.word` packets.
- **Dependencies:** SIGILL resume handler + ucontext mutation.
- **Integration role:** Translator-time legality checks for packet write conflicts.
- **Risks:** Rule distinction (legal complementary predicates vs illegal unconditional overlap) is subtle.
- **Study notes:** Good reference for static-vs-runtime conflict model in Hexagon packets.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/overflow.c`
- **Purpose:** Tests USR overflow/fp-invalid behavior, including exception interaction.
- **Key symbols/config:** `satub`, `read_usr_overflow`, `test_packet`, `sig_segv`.
- **Dependencies:** `hex_test.h`, POSIX signal/jump.
- **Integration role:** Side-effect correctness for USR bits across normal and faulting execution.
- **Risks:** Must avoid leaking overflow bit on faulted packet; loop config bits (`lpcfg`) also validated.
- **Study notes:** Distinguish per-instruction overflow tests vs multi-op packet bit accumulation.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/preg_alias.c`
- **Purpose:** Tests aliasing between predicate regs (`p0..p3`) and control regs (`c4`, `c5:4`), including packet read timing.
- **Key symbols/config:** `preg_alias*`, `creg_alias*`, `PRegs` union, `test_packet`.
- **Dependencies:** `hex_test.h`.
- **Integration role:** Register-file alias coherence and packet “old vs new value” behavior.
- **Risks:** Alias semantics are easy to regress during register model refactors.
- **Study notes:** `test_packet` explicitly checks that in-packet `c4` writes don’t retroactively alter predicate reads.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/read_write_overlap.c`
- **Purpose:** Covers instructions where destination is written before all reads complete (self-alias hazards).
- **Key symbols/config:** `insert`, `insert_rp`, `vasrw` wrapper, `swiz`; forced use of `r7`.
- **Dependencies:** `hex_test.h`.
- **Integration role:** Prevents TCG temporary aliasing bugs in read/write overlap paths.
- **Risks:** Translator optimizations that short-circuit writes can corrupt source reads.
- **Study notes:** Designed as targeted regression for operand-evaluation ordering.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/reg_mut.c`
- **Purpose:** Writes control registers/pairs and verifies mutable/immutable behavior (including prohibited PC writes via raw encodings).
- **Key symbols/config:** macros `WRITE_REG_*`; encoded words `PC_EQ_R0`, `C9_8_EQ_R1_0`.
- **Dependencies:** `hex_test.h`, inline asm with encoded instructions.
- **Integration role:** Control-register mutability and masking semantics tests.
- **Risks:** Uses assembler-bypassed encodings; behavior may vary with privilege/model assumptions.
- **Study notes:** Key idea is “write attempt then readback must differ for protected regs”.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/scatter_gather.c`
- **Purpose:** Comprehensive HVX scatter/gather testbed: 16-bit, 32-bit, and 16-with-32-offset forms; masked and accumulate variants.
- **Key symbols/config:** large `vtcm` scratch, offset/value/predicate generators, `vector_*` asm ops, scalar reference `scalar_*`, `sync_scatter/gather`.
- **Dependencies:** HVX vector types, inline asm, libc memset/printf.
- **Integration role:** High-coverage functional equivalence between HVX ops and scalar reference model.
- **Risks:** Ordering/synchronization (`scatter_release` + dummy load) is crucial; shuff/deal lane ordering is easy to break.
- **Study notes:** Use scalar `check_*` functions as the executable spec for each vector routine.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/signal_context.c`
- **Purpose:** Stress-tests signal context save/restore for predicate and circular buffer registers under timer-delivered `SIGUSR1`.
- **Key symbols/config:** signal handler clobbers `p0..p3`, `cs0/cs1`; loop repeatedly validates preserved values.
- **Dependencies:** POSIX timers/signals; inline asm loop (`loop0`).
- **Integration role:** Ensures async signal handling doesn’t corrupt guest architectural state.
- **Risks:** Timing-sensitive; relies on frequent signal interrupts.
- **Study notes:** Handler intentionally writes conflicting values; main loop checks restoration robustness.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_abs.S`
- **Purpose:** Minimal asm smoke test for `abs`.
- **Key symbols/config:** compares `abs(-2)` with `2`, branches to `pass/fail`.
- **Dependencies:** harness-provided `pass/fail` labels.
- **Integration role:** basic instruction sanity sample.
- **Risks:** None beyond harness linkage.
- **Study notes:** Demonstrates packetized compare + `p0.new` branch style.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_bitcnt.S`
- **Purpose:** Verifies `cl0`/`ct0` on 32-bit and pair inputs.
- **Key symbols/config:** checks expected leading/trailing zeros for fixed constants.
- **Dependencies:** pass/fail harness labels.
- **Integration role:** bit-count primitive regression.
- **Risks:** Constant expectations assume exact bit-width semantics.
- **Study notes:** Good quick reference for pair (`r1:0`) count behavior.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_bitsplit.S`
- **Purpose:** Smoke test for `bitsplit`.
- **Key symbols/config:** `r3:2 = bitsplit(r1,#3)` then checks both outputs.
- **Dependencies:** pass/fail labels.
- **Integration role:** sample two-result scalar op test.
- **Risks:** none significant.
- **Study notes:** Useful tiny pattern for pair-result assertions.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_call.S`
- **Purpose:** Tests call/return and duplex-like flow by mutating a string and issuing Linux `write`.
- **Key symbols/config:** `_start`, `test`, local `write` wrapper (`trap0` syscall 64), `dummy_buffer`.
- **Dependencies:** Linux syscall ABI, pass label.
- **Integration role:** end-to-end control flow + memory store side effect.
- **Risks:** syscall numbers/ABI are target-specific.
- **Study notes:** Confirms call linkage and return register behavior.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_clobber.S`
- **Purpose:** Demonstrates caller-save/restore around clobbered registers.
- **Key symbols/config:** frame alloc, save `r17:16`, clobber, restore, compare.
- **Dependencies:** pass/fail labels.
- **Integration role:** stack/frame and register preservation sanity.
- **Risks:** assumes expected frame behavior around `deallocframe`.
- **Study notes:** concise model for manual save/restore sequence.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_cmp.S`
- **Purpose:** Checks signed `<` and unsigned `>` comparisons with same operands.
- **Key symbols/config:** `cmp.lt` then `cmp.gtu` on `-2` vs `0`.
- **Dependencies:** pass/fail.
- **Integration role:** predicate compare correctness.
- **Risks:** none significant.
- **Study notes:** highlights signedness split in compare ops.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_dotnew.S`
- **Purpose:** Tests `.new` on scalar stores into stack slots.
- **Key symbols/config:** stores `r0/r1/r2.new`, reloads, multiplies, validates.
- **Dependencies:** pass/fail, stack frame ops.
- **Integration role:** `.new` write visibility semantics.
- **Risks:** packet ordering bugs can invert/stale store data.
- **Study notes:** straightforward scalar analog to HVX `.new` tests.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_ext.S`
- **Purpose:** Immediate extender sanity check.
- **Key symbols/config:** loads and compares extended immediate `##-559038737`.
- **Dependencies:** pass/fail labels.
- **Integration role:** decode/immext path smoke test.
- **Risks:** minimal.
- **Study notes:** one-instruction verification target.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_fibonacci.S`
- **Purpose:** Simple control-flow/loop arithmetic test via Fibonacci progression.
- **Key symbols/config:** loop with predicate branch, final compare to `144`.
- **Dependencies:** pass/fail.
- **Integration role:** branch+dataflow behavioral sample.
- **Risks:** logic is intentionally minimal and non-general.
- **Study notes:** validates repeated packet execution and compare-jump sequencing.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_hl.S`
- **Purpose:** Tests high/low halfword assignment to register (`r0.H`, `r0.L`).
- **Key symbols/config:** expected combined constant `2752581`.
- **Dependencies:** pass/fail.
- **Integration role:** partial-register write semantics.
- **Risks:** none significant.
- **Study notes:** compact check for HI/LO field writes.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_hwloops.S`
- **Purpose:** Hardware loop (`loop0`) smoke test.
- **Key symbols/config:** loop count 10, increment accumulator, check final value.
- **Dependencies:** pass/fail.
- **Integration role:** loop setup/endloop execution correctness.
- **Risks:** low.
- **Study notes:** minimal template for `loop0 ... :endloop0`.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_jmp.S`
- **Purpose:** Basic jump operation validation.
- **Key symbols/config:** direct `jump pass`; inline fail path via `exit_group`.
- **Dependencies:** Linux syscall trap ABI, pass label.
- **Integration role:** fundamental control-transfer test.
- **Risks:** none beyond syscall ABI.
- **Study notes:** keeps fail logic local in case jump handling is broken.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_lsr.S`
- **Purpose:** Tests logical shift right and pair left shift edge behavior.
- **Key symbols/config:** `lsr`, `lsl` on `r1:0`, two-stage assertions.
- **Dependencies:** pass/fail.
- **Integration role:** shift semantics including negative shift operand handling.
- **Risks:** edge-case expectations are architecture-specific.
- **Study notes:** includes both scalar and pair shift checks.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_mpyi.S`
- **Purpose:** Simple multiply instruction check (`mpyi`).
- **Key symbols/config:** `4*6==24`.
- **Dependencies:** pass/fail labels.
- **Integration role:** arithmetic smoke test.
- **Risks:** minimal.
- **Study notes:** canonical tiny opcode test.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_packet.S`
- **Purpose:** Validates packet writeback timing (writes visible after packet completes).
- **Key symbols/config:** loads/stores around one packet using `r2/r3`.
- **Dependencies:** pass/fail, stack frame.
- **Integration role:** core VLIW packet semantics check.
- **Risks:** translator writeback scheduling regressions.
- **Study notes:** good minimal example of intra-packet read/write ordering assertion.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_pnew_jump_loads.c`
- **Purpose:** Exhaustive `.new` predicate branch/load/store behavior, especially non-standard predicate values (`0xFE`, bit0 clear).
- **Key symbols/config:** `PRED_VAL`, tests for `gen_cond_jump`, `gen_cond_jumpr`, duplex `jumpr31`, `tstbit0` jump paths, conditional loads/stores.
- **Dependencies:** `hex_test.h`, inline asm.
- **Integration role:** Directly targets distinct TCG lowering paths and bit0 predicate semantics.
- **Risks:** Easy to regress if implementation treats predicate as non-zero rather than LSB.
- **Study notes:** This is a key decoder/translator conformance suite for `.new` predicates.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_reorder.S`
- **Purpose:** Tests `.new` use appearing before defining instruction in same packet.
- **Key symbols/config:** packet with `if (p0.new) jump` preceding `p0 = r4`.
- **Dependencies:** pass/fail.
- **Integration role:** packet dependency/reorder semantics.
- **Risks:** scheduler-style transformations can break this subtle rule.
- **Study notes:** verifies forward `.new` consumption semantics.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_round.S`
- **Purpose:** Compares `round` vs `cround` behavior.
- **Key symbols/config:** `round(200,#4)==13`, `cround(200,#4)==12`.
- **Dependencies:** pass/fail.
- **Integration role:** rounding mode semantics regression.
- **Risks:** low.
- **Study notes:** clear example of tie-handling difference.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_vavgw.S`
- **Purpose:** Tests `vavgw` pair operation with rounding.
- **Key symbols/config:** `r1:0 = vavgw(...):crnd`; checks both halves equal `2`.
- **Dependencies:** pass/fail.
- **Integration role:** packed word-average semantics.
- **Risks:** low.
- **Study notes:** verifies both low/high outputs from pair op.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_vcmpb.S`
- **Purpose:** Verifies vector byte compare result mask in predicate register.
- **Key symbols/config:** `p2 = vcmpb.eq(...)`, expected `p2` value `0xf0`.
- **Dependencies:** pass/fail.
- **Integration role:** vector compare-to-predicate path.
- **Risks:** predicate lane packing mismatches.
- **Study notes:** pairs with `test_vcmpw.S` for element-size variation.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_vcmpw.S`
- **Purpose:** Verifies vector word compare predicate mask behavior.
- **Key symbols/config:** `p2 = vcmpw.eq(...)` expected `0xf0`.
- **Dependencies:** pass/fail.
- **Integration role:** word-lane predicate generation.
- **Risks:** same as `vcmpb`.
- **Study notes:** compare with byte version to isolate lane-width handling.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_vlsrw.S`
- **Purpose:** Tests `vlsrw` packed shift behavior.
- **Key symbols/config:** shifts pair then combines with scalar add; expected zero.
- **Dependencies:** pass/fail.
- **Integration role:** packed shift regression.
- **Risks:** edge-case lane carry assumptions.
- **Study notes:** tiny but non-obvious expected value path.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_vmaxh.S`
- **Purpose:** Tests pair halfword max instruction.
- **Key symbols/config:** `r1:0 = vmaxh(...)` with checks on low/high words.
- **Dependencies:** pass/fail.
- **Integration role:** SIMD halfword max semantics.
- **Risks:** low.
- **Study notes:** complements `test_vminh.S`.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_vminh.S`
- **Purpose:** Tests pair halfword min instruction.
- **Key symbols/config:** `r1:0 = vminh(...)` and expected outputs.
- **Dependencies:** pass/fail.
- **Integration role:** SIMD halfword min semantics.
- **Risks:** comment text appears to mention max in places; code checks min behavior.
- **Study notes:** verify by expected constants, not prose comments.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_vpmpyh.S`
- **Purpose:** Tests polynomial multiply halfword vector op.
- **Key symbols/config:** `r1:0 = vpmpyh(r0,r1)` with fixed expected pair.
- **Dependencies:** pass/fail.
- **Integration role:** specialized arithmetic opcode sanity.
- **Risks:** low.
- **Study notes:** useful fixed-vector reference.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/test_vspliceb.S`
- **Purpose:** Tests byte splice between 64-bit pair operands.
- **Key symbols/config:** `vspliceb(...,#5)` expected high/low word checks.
- **Dependencies:** pass/fail.
- **Integration role:** lane-splice semantic check.
- **Risks:** low.
- **Study notes:** validates cross-register-byte concatenation.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/unaligned_pc.c`
- **Purpose:** Verifies `SIGBUS` behavior for unaligned PC/control-flow edge cases (`dealloc_return`, `endloop`, multi-COF jump).
- **Key symbols/config:** `completed_tests`, `after_test`, `sigbus_handler`, naked `test_return`, unaligned text section symbol.
- **Dependencies:** POSIX signals/setjmp; custom section placement via inline asm.
- **Integration role:** exception correctness for control-flow instructions hitting unaligned targets/state.
- **Risks:** toolchain/linker section/`.org` behavior sensitive; pointer/int casts and naked function assumptions are brittle.
- **Study notes:** harness advances through test array via `siglongjmp` after each expected `SIGBUS`.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/usr.c`
- **Purpose:** Extensive USR side-effect verification suite across saturating integer, vector, floating-point, conversion, and compare instructions.
- **Key symbols/config:** large macro template system (`FUNC_*`, `TEST_*`), USR bit masks from `hex_test.h` (`USR_OVF`, `USR_FPINVF`, etc.), arch feature gates (`CORE_HAS_AUDIO`, `CORE_IS_V67`), `test_usr_packets`.
- **Dependencies:** `hex_test.h` constants/checkers and NaN test constants; inline asm with `usr`/predicates.
- **Integration role:** Primary conformance suite for status-bit behavior and multi-op packet USR accumulation.
- **Risks:** Very large matrix; macro complexity can obscure failures; architecture-conditional coverage gaps by build target.
- **Study notes:** Treat as generated test matrix: instruction wrapper correctness first, then expected-bit assertions.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/v68_hvx.c`
- **Purpose:** Tests v68 HVX `v6mpy` behavior against fixed reference table.
- **Key symbols/config:** `init_v6mpy_buffers`, `v6mpy_ref` include, `test_v6mpy`.
- **Dependencies:** `hvx_misc.h` harness, `v6mpy_ref.c.inc`.
- **Integration role:** Version-specific HVX opcode regression.
- **Risks:** Reference table must stay synchronized with instruction spec.
- **Study notes:** deterministic golden-vector approach.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/v68_scalar.c`
- **Purpose:** Tests scalar instructions introduced in v68 (acquire/release loads/stores and release barriers).
- **Key symbols/config:** `memw_aq`, `memd_aq`, `release(:at/:st)`, `memw_rl/memd_rl`.
- **Dependencies:** local check helpers; inline asm.
- **Integration role:** version-gated scalar ISA coverage.
- **Risks:** Mostly semantic no-ops in emulator could mask ordering bugs unless broader concurrency tests exist.
- **Study notes:** here it validates functional read/write effects, not inter-thread ordering.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/v69_hvx.c`
- **Purpose:** Tests v69 HVX instructions and `.tmp` assignment/combine semantics.
- **Key symbols/config:** software helpers `fVROUND/fVSATUB/fVSATUH`; tests for `vasr ... :sat/:rnd:sat`, `vassign_tmp`, `vcombine_tmp`, `vmpyuhvs`.
- **Dependencies:** `hvx_misc.h` buffers/checkers.
- **Integration role:** version-specific HVX functional coverage with scalar expected-value modeling.
- **Risks:** shift-mask and saturation corner cases; packet timing for `.tmp` pair writes.
- **Study notes:** expected-value loops are the executable spec for each opcode variant.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/v6mpy_ref.c.inc`
- **Purpose:** Golden reference data for `v68_hvx.c` `v6mpy` test.
- **Key symbols/config:** static initializer matrix `v6mpy_ref[BUFSIZE][lanes]`.
- **Dependencies:** included directly in C source.
- **Integration role:** deterministic oracle for vector result comparison.
- **Risks:** opaque constants; difficult to audit manually.
- **Study notes:** regenerate from trusted model if opcode semantics evolve.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/v73_scalar.c`
- **Purpose:** Tests v73 scalar additions `callrh` and `jumprh`.
- **Key symbols/config:** `callrh()` wrapper with broad caller-save clobber list, `test_jumprh`, `my_func_called`.
- **Dependencies:** inline asm, local check helpers.
- **Integration role:** version-specific control-flow instruction coverage.
- **Risks:** clobber list completeness is important for compiler correctness.
- **Study notes:** one test validates function invocation side effect; other validates control transfer targeting.

## `sources/virtualization-containers/qemu/tests/tcg/hexagon/vector_add_int.c`
- **Purpose:** Plain C loop sanity test (non-inline-asm) to validate basic execution/vectorizable workload and bounds.
- **Key symbols/config:** global arrays `gA/gB/gC[401]`, `vector_add_int()`, sentinel `gA[400]`.
- **Dependencies:** stdio only.
- **Integration role:** simple end-to-end functional smoke test in suite.
- **Risks:** Minimal; no ISA-specific edge coverage.
- **Study notes:** useful as baseline harness sanity check before low-level asm tests.

