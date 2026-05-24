# Research: sources/virtualization-containers/qemu/tests/tcg/s390x/pgm-specification-softmmu.S

Source group: `group-036975-89e370797bcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/Makefile.softmmu-target`
- **Purpose/role:** Build and register s390x **system-mode (softmmu)** TCG tests, mostly freestanding kernels and asm exception tests.
- **Key symbols/config:** `QEMU_OPTS` forces `-nographic -serial chardev:output -kernel`; `LINK_SCRIPT=softmmu.ld`; `-nostdlib -static`; per-target `-march=z13 -m64`; `ASM_TESTS`, `MULTIARCH_TESTS`, `PGM_SPECIFICATION_TESTS`.
- **Dependencies/integration:** Pulls `pgm-specification.mak`, links `pgm-specification-softmmu.o`; multiarch tests link `head64.o console.o $(MINILIB_OBJS)`.
- **Risks/study notes:** Tight coupling to linker layout and lowcore assumptions; `EXTFLAGS` can change accel/runtime behavior; plugin memory validation has s390x-specific `--bss-cleared`.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/Makefile.target`
- **Purpose/role:** Build and register s390x **linux-user** TCG tests across baseline and z13/z14/z15 feature sets.
- **Key symbols/config:** Default `CFLAGS+=-march=zEC12 -m64`; feature probes generate `config-cc.mak` (`CROSS_CC_HAS_Z14/Z15`); per-test flags (`-pthread`, `-lm`, `-O2` overrides).
- **Dependencies/integration:** Includes `pgm-specification.mak` + `pgm-specification-user.o`; optional GDB stub runs via `tests/guest-debug/run-test.py`; custom `sha512-mvx` compile rule.
- **Risks/study notes:** Compiler capability gating affects coverage; inline-asm tests needing `-O2` are fragile under toolchain changes; gdb tests only active when `GDB` set.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/add-logical-with-carry.c`
- **Purpose/role:** Validates chained `ALC*` (32/64-bit, reg/mem variants) sum + condition-code behavior.
- **Key symbols/config:** `tests[]` expected `(sum,cc)` transitions; `test32rm/test32mr/test64rm/test64mr`; `ipm` extracts CC.
- **Dependencies/integration:** Standalone user test in `TESTS`; relies on GCC inline asm constraints (`r`, `T`, earlyclobber).
- **Risks/study notes:** Assumes values fit both 32- and 64-bit paths; CC initialization via `xr` is intentional and central to expected transitions.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/bal.S`
- **Purpose/role:** System test for `BAL` behavior in 24-bit mode and link-register PSW bits.
- **Key symbols/config:** Switch via `lpswe start24_psw`; compare `%r0` to `expected_r0`; success/failure wait PSWs.
- **Dependencies/integration:** Freestanding softmmu kernel, depends on lowcore/PSW conventions.
- **Risks/study notes:** Expected link value embeds ILC/CC/PM bits, so any PSW-format bug surfaces immediately.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/br-odd.S`
- **Purpose/role:** Specification-exception test for `br` to odd/unmapped address.
- **Key symbols/config:** `test` loads `odd_addr`, executes `br`; exports `expected_old_psw`.
- **Dependencies/integration:** Listed in `PGM_SPECIFICATION_TESTS`; harness compares SIGILL/old PSW location.
- **Risks/study notes:** Only validates fault PC/PSW target metadata, not recovery flow.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/branch-relative-long.c`
- **Purpose/role:** Tests long-displacement relative branches (`brasl`, `brcl`) across 4GiB span.
- **Key symbols/config:** `DEFINE_ASM` emits raw code labels; allocates huge `MAP_NORESERVE` region; places `br %r14` at base.
- **Dependencies/integration:** User-mode memory mapping behavior is part of test feasibility.
- **Risks/study notes:** 4GiB `mmap` can fail on constrained hosts; test skips by returning 0 on mapping failure.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/cdsg.c`
- **Purpose/role:** Concurrency test for atomic 128-bit compare-double-and-swap (`cdsg`) with two threads.
- **Key symbols/config:** `aligned_quadword val` (16-byte aligned), busy-wait `start`, loop count `n_iterations`.
- **Dependencies/integration:** Requires pthread linkage (`-pthread` in makefile).
- **Risks/study notes:** Busy-spin start barrier is minimal; strong check is final invariant (`val[0]=2N`, `val[1]=4N`).

## `sources/virtualization-containers/qemu/tests/tcg/s390x/cgebra.c`
- **Purpose/role:** Tests `CGEBRA` float->signed-64 conversion edge semantics.
- **Key symbols/config:** `m3=5` (round toward zero), `m4=8` bit should be ignored, checks result/CC/FE flags.
- **Dependencies/integration:** Uses `<fenv.h>` and `-lm`.
- **Risks/study notes:** Verifies precise exception combination `FE_INVALID|FE_INEXACT`, useful for helper correctness.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/cgrl-unaligned.S`
- **Purpose/role:** Fault test for `CGRL` with non-doubleword-aligned operand.
- **Key symbols/config:** `test` executes unaligned `cgrl`; exports `expected_old_psw`.
- **Dependencies/integration:** Included via pgm-specification shared list.
- **Risks/study notes:** Alignment trap behavior is architecture-specific and easy to regress in decode/EA paths.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/chrl.c`
- **Purpose/role:** Tests `CHRL`/`CGHRL` relative-long compare using `.rodata` immediates.
- **Key symbols/config:** Inline asm blocks define local data with label `0:` and run compare+`ipm`; asserts `cc==0`.
- **Dependencies/integration:** Pure user-mode inline asm test.
- **Risks/study notes:** Relies on section switching in inline asm (`.pushsection/.popsection`); toolchain differences can break this style.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/cksm.S`
- **Purpose/role:** System test for `cksm` result and specification exception on invalid form.
- **Key symbols/config:** Computes checksum over buffer, compares to `cksm_exp`; then executes encoded invalid `cksm`.
- **Dependencies/integration:** Uses lowcore program-interruption handler at 0x1d0.
- **Risks/study notes:** Tests both functional result and exception code `6`; second instruction uses raw `.insn` encoding.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/clc.c`
- **Purpose/role:** Verifies partial-state visibility when `CLC` faults on second operand.
- **Key symbols/config:** Signal handler checks `%r0==600` and CC extracted from PSW mask equals 1.
- **Dependencies/integration:** Linux signal ABI (`ucontext_t/mcontext_t`) specific.
- **Risks/study notes:** Strongly tied to glibc/mcontext field layout on s390x; validates that prior `algr` effect survives fault.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/clgebr.c`
- **Purpose/role:** Tests `CLGEBR` float->unsigned compare/convert corner case with negative input.
- **Key symbols/config:** `m3=5`, `m4=8` ignored bit; expects `r1=0`, `cc=3`, `FE_INVALID|FE_INEXACT`.
- **Dependencies/integration:** Uses fenv.
- **Risks/study notes:** Covers invalid conversion path where result saturates/zeros by spec.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/clm.S`
- **Purpose/role:** Tests `CLM` compare behavior and addressing exception path.
- **Key symbols/config:** First compares masked bytes and expects `jle` not taken; second `clm` uses bad address to trigger code 5.
- **Dependencies/integration:** Lowcore-based softmmu exception harness.
- **Risks/study notes:** Combines correctness + fault in one flow; incorrect branch logic can hide exception test.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/clrl-unaligned.S`
- **Purpose/role:** Specification exception check for `CLRL` on non-word-aligned target.
- **Key symbols/config:** `test` instruction + exported `expected_old_psw`.
- **Dependencies/integration:** pgm-specification shared harness.
- **Risks/study notes:** Minimal but important for relative-long alignment handling.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/clst.c`
- **Purpose/role:** Tests `CLST` string-compare with separator handling and continuation (`cc==3` loop).
- **Key symbols/config:** `clst()` updates pointers by reference; test table checks resulting CC and offsets.
- **Dependencies/integration:** User-mode standalone.
- **Risks/study notes:** Pointer post-state is primary oracle; catches subtle restart/termination semantics bugs.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/console.c`
- **Purpose/role:** Provides console/runtime glue for multiarch softmmu tests.
- **Key symbols/config:** Includes `sclp.c`, `memset.c`, `memcpy.c`; defines `__sys_outc`.
- **Dependencies/integration:** Statically reuses firmware sources from `pc-bios/s390-ccw` and SLOF libc.
- **Risks/study notes:** Inclusion-by-source can break if upstream paths/signatures change.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/crl-unaligned.S`
- **Purpose/role:** Fault test for `CRL` with unaligned word address.
- **Key symbols/config:** `test` + `expected_old_psw`.
- **Dependencies/integration:** Shared pgm-spec tests.
- **Risks/study notes:** Simple alignment trap coverage.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/csst.c`
- **Purpose/role:** Exercises `CSST` (compare-and-swap-and-store style) parameter-list behavior.
- **Key symbols/config:** 16-byte aligned `parmlist`, flags in `%r0` (`0x0301`), checks `cc==0` and outputs.
- **Dependencies/integration:** User-mode asm with clobbers for `r0/r1`.
- **Risks/study notes:** Encodes assumptions about operand transfer from parameter list to `op1/op2`.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/cvb.c`
- **Purpose/role:** Comprehensive packed-decimal-to-binary conversion tests for `cvb/cvby/cvbg`.
- **Key symbols/config:** `FAIL` sentinel, `OK32` macro, signal handlers for `SIGFPE/SIGILL`, many boundary vectors.
- **Dependencies/integration:** Signal delivery semantics are part of expected behavior.
- **Risks/study notes:** Strong regression net for decimal conversion, including malformed sign nibble and overflow cases.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/cvd.c`
- **Purpose/role:** Tests binary-to-packed-decimal conversions `cvd/cvdy/cvdg`.
- **Key symbols/config:** Functions return packed BCD blobs (`uint64_t`/`__uint128_t`), checked against literals.
- **Dependencies/integration:** Companion to `cvb.c`.
- **Risks/study notes:** Good baseline for signed boundaries (INT32/INT64 extrema).

## `sources/virtualization-containers/qemu/tests/tcg/s390x/div.c`
- **Purpose/role:** Tests integer divide instruction family (`dr/dlr/dsgr/dlgr`) quotient/remainder placement.
- **Key symbols/config:** Fixed register bindings `%r0/%r1`; asserts expected q/r.
- **Dependencies/integration:** Relies on architected pair-register dividend conventions.
- **Risks/study notes:** Great quick sanity for signed vs unsigned and 32 vs 64-bit variants.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/divide-to-integer.c`
- **Purpose/role:** Large corner-case suite for `DIEBR`/`DIDBR` floating divide-to-integer helpers.
- **Key symbols/config:** Macro-generated wrappers/tests; custom `SIGFPE` handler mutates trapped GPR; validates remainder, quotient, CC, FPC, signal.
- **Dependencies/integration:** Requires `-O2` and signal/ucontext ABI; uses many fuzz-derived vectors.
- **Risks/study notes:** High-value file for helper correctness; brittle to ABI changes and inline-asm register allocation issues.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/epsw.c`
- **Purpose/role:** Tests `EPSW` extraction of PSW fields into GPRs.
- **Key symbols/config:** Sets `cc=1` via `cr`; masks out R/RI bits before compare.
- **Dependencies/integration:** User-mode standalone.
- **Risks/study notes:** Explicitly ignores volatile bits, reducing false failures across implementations.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/ex-branch.c`
- **Purpose/role:** Matrix test of `EX`/`EXRL` targeting many relative branch instructions.
- **Key symbols/config:** Macro-generated `test_*`, `test_ex_*`, `test_exrl_*`; link-register expectations via symbol addresses.
- **Dependencies/integration:** Heavy inline asm and `.org` spacing to force known PC deltas.
- **Risks/study notes:** Complex metaprogramming; failures may stem from address-layout/toolchain differences as much as emulation bugs.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/ex-odd.S`
- **Purpose/role:** Spec-exception test for `EX` on odd/unmapped address.
- **Key symbols/config:** `fail:` label is expected old-PSW address on trap.
- **Dependencies/integration:** pgm-specification harness.
- **Risks/study notes:** Checks trap attribution to execute instruction site.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/ex-relative-long.c`
- **Purpose/role:** Verifies `EX`/`EXRL` over relative-long instruction set (loads, stores, compares, branches).
- **Key symbols/config:** `FOR_EACH_INSN` table defines expected reg/mem/cc outcomes; mask forces use of `%r2`.
- **Dependencies/integration:** Uses static `mem[]` with isolated index to detect addressing bugs.
- **Risks/study notes:** Excellent coverage for execute-time operand substitution; sensitive to inline asm constraints.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/ex-smc.c`
- **Purpose/role:** Tests self-modifying code effects on `EX` target and mask.
- **Key symbols/config:** RWX section `lgfi`, helper `execute()` asm wrapper saves/restores regs.
- **Dependencies/integration:** User-mode SMC behavior and TB invalidation semantics.
- **Risks/study notes:** Direct byte patch (`lgfi[5]`) assumes instruction encoding layout.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/exrl-ssm-early.S`
- **Purpose/role:** Early-exception recognition test for `EXRL` executing `SSM`.
- **Key symbols/config:** Checks program interrupt code `0x6`, ILC `6`, and old PSW match.
- **Dependencies/integration:** Lowcore program-interrupt fields at fixed offsets.
- **Risks/study notes:** Validates suppression point/ILC accounting, common emulator pitfall.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/exrl-trt.c`
- **Purpose/role:** Tests `EXRL` targeting `TRT`.
- **Key symbols/config:** Dynamic length in `%[op1_len]`; checks final CC, `%r1` end pointer, `%r2` table byte.
- **Dependencies/integration:** User-mode inline asm.
- **Risks/study notes:** Good for execute-with-string-instruction state updates.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/exrl-trtr.c`
- **Purpose/role:** Tests `EXRL` targeting `TRTR`.
- **Key symbols/config:** Similar to `exrl-trt.c`, but reverse/related translation-search semantics and expected CC=1.
- **Dependencies/integration:** User-mode.
- **Risks/study notes:** Distinguishes TRT/TRTR corner behavior via register end-state.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/float.h`
- **Purpose/role:** Shared FP test utilities and canonical bit-pattern corpora for short/long/extended formats.
- **Key symbols/config:** `signed_floats`, `default_nans`, `float_sizes`, `e_bits`, `dump_v`, `snan_to_qnan`.
- **Dependencies/integration:** Included by `fma.c` and `vfminmax.c`.
- **Risks/study notes:** Central oracle data; any corruption here invalidates multiple FP test suites.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/fma.c`
- **Purpose/role:** Exhaustive semantic test for fused multiply-add families against PoP-derived behavior tables.
- **Key symbols/config:** `table1/table2`, `interpret_tables`, iterator over classes/values/formats; tests invalid exception behavior.
- **Dependencies/integration:** Uses `float.h`, `fenv`, and asm ops (`maebr`, `madbr`, `wfmaxb` for extended path).
- **Risks/study notes:** High complexity; mismatch debugging needs inspecting table interpretation vs ISA intent.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/head64.S`
- **Purpose/role:** Startup shim for multiarch softmmu tests.
- **Key symbols/config:** Reuses `pc-bios/s390-ccw/start.S` with `main` renamed; calls `sclp_setup`, then `main`, then enters success/failure wait PSW.
- **Dependencies/integration:** Linked into `MULTIARCH_TESTS`.
- **Risks/study notes:** Stack reservation and return-code contract with C `main` are critical.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/hello-s390x-asm.S`
- **Purpose/role:** Minimal syscall smoke test in pure asm.
- **Key symbols/config:** `svc 4` write and `svc 1` exit, with literal string/length.
- **Dependencies/integration:** Built with `-nostdlib` for gdbstub scenario.
- **Risks/study notes:** Basic ABI sanity check for syscall instruction handling.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/hello-s390x.c`
- **Purpose/role:** Minimal libc write smoke test.
- **Key symbols/config:** `write(1,"hello\n",6)` and return 0.
- **Dependencies/integration:** Baseline user-mode test in `TESTS`.
- **Risks/study notes:** Useful “known good” test for harness/runtime health.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/icm.S`
- **Purpose/role:** Tests `ICM` byte-mask insertion and addressing exception behavior.
- **Key symbols/config:** Compares transformed `%r0` against `exp`, then triggers bad-address `icm`.
- **Dependencies/integration:** Softmmu lowcore exception path.
- **Risks/study notes:** Validates both data-lane masking and fault code (`5`).

## `sources/virtualization-containers/qemu/tests/tcg/s390x/ipm.c`
- **Purpose/role:** Tests `ipm` captures condition-code bits in expected mask position.
- **Key symbols/config:** Executes `clc`, then `ipm` into 64-bit var and compares exact constant.
- **Dependencies/integration:** User-mode.
- **Risks/study notes:** Exact-mask compare catches subtle bit placement bugs.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/laalg.c`
- **Purpose/role:** Tests atomic add logical (`LAALG`) result/CC semantics.
- **Key symbols/config:** Pre-seeds CC source via `slgfi`; checks returned old value and updated memory.
- **Dependencies/integration:** User-mode with memory operand constraint `+T`.
- **Risks/study notes:** Asserts full `ipm` value, not only CC nibble.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/lae.c`
- **Purpose/role:** Tests `LAE` address calculation and access-register side effects.
- **Key symbols/config:** Reads/restores `%a2` with `ear/sar`; hard-binds `%r2`.
- **Dependencies/integration:** Sensitive to compiler support; comment notes clang limitation.
- **Risks/study notes:** AR state checks catch emulation gaps outside plain GPR arithmetic.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/larl.c`
- **Purpose/role:** Verifies `LARL` large displacement calculation.
- **Key symbols/config:** Computes expected via `algfi` to avoid compiler auto-`larl` confusion.
- **Dependencies/integration:** User-mode simple compare.
- **Risks/study notes:** Good pattern for avoiding self-referential compiler codegen effects.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/lcbb.c`
- **Purpose/role:** Tests `LCBB` cache-block boundary count across all `m3` modes.
- **Key symbols/config:** Aligned 4K `buf`; `test_lcbb` asserts low 32 bits + CC.
- **Dependencies/integration:** User-mode inline asm with immediates.
- **Risks/study notes:** Boundary addresses (`63,127,...`) are intentional edge vectors.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/lgrl-unaligned.S`
- **Purpose/role:** Fault test for `LGRL` unaligned doubleword access.
- **Key symbols/config:** `test` + `expected_old_psw`.
- **Dependencies/integration:** pgm-spec list.
- **Risks/study notes:** Alignment exception coverage.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/llgfrl-unaligned.S`
- **Purpose/role:** Fault test for `LLGFRL` unaligned word access.
- **Key symbols/config:** `expected_old_psw` stores short padding variant.
- **Dependencies/integration:** pgm-spec tests.
- **Risks/study notes:** Complements other RL alignment tests.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/locfhr.c`
- **Purpose/role:** Tests `LOCFHR` conditional low-halfword replacement.
- **Key symbols/config:** Sets CC via `spm`; immediate mask `m3` controls condition.
- **Dependencies/integration:** User-mode.
- **Risks/study notes:** Focused on halfword-lane merge semantics, not full register replace.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/long-double.c`
- **Purpose/role:** Basic sanity check for long-double arithmetic.
- **Key symbols/config:** Small integer-domain loops for add/mul/sub exact equality.
- **Dependencies/integration:** Uses C arithmetic only, no inline asm.
- **Risks/study notes:** Not exhaustive; intended as coarse FP pipeline sanity.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/lpsw.S`
- **Purpose/role:** Tests `LPSW` loading short PSW and supervisor-call old PSW contents.
- **Key symbols/config:** Sets SVC new PSW at 0x1c0; compares saved `svc_old_psw` to expected full PSW.
- **Dependencies/integration:** Softmmu lowcore layout assumptions.
- **Risks/study notes:** Verifies mode bits translation from short to full PSW.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/lpswe-early.S`
- **Purpose/role:** Early exception recognition test for invalid `LPSWE` operand.
- **Key symbols/config:** Invalid bit0 in `bad_psw`; expects spec exception code `0x6`, ILC=0, old PSW copy.
- **Dependencies/integration:** Lowcore fields including `ilc`/`program_old_psw`.
- **Risks/study notes:** Early-fault semantics are easy emulator bug source.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/lpswe-unaligned.S`
- **Purpose/role:** Fault test for `LPSWE` from unaligned address.
- **Key symbols/config:** Loads unaligned pointer via `larl`, executes `lpswe 0(%r1)`, exports expected trap PSW.
- **Dependencies/integration:** pgm-spec path.
- **Risks/study notes:** Ensures alignment checks happen before state transition.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/lra.S`
- **Purpose/role:** Tests `LRA` response to translation/ASCE issues.
- **Key symbols/config:** Input/expected register values include exception indicator bits.
- **Dependencies/integration:** Freestanding softmmu.
- **Risks/study notes:** Encodes architecture-specific result (`...80000038`) for ASCE type exception.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/lrl-unaligned.S`
- **Purpose/role:** Fault test for `LRL` unaligned word access.
- **Key symbols/config:** `test` + `expected_old_psw`.
- **Dependencies/integration:** pgm-spec set.
- **Risks/study notes:** Another RL alignment case for coverage completeness.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/mc.S`
- **Purpose/role:** Tests `MC` monitor call behavior: normal, monitor-event exception, and specification exception.
- **Key symbols/config:** Configures control register 8 monitor class; dispatches faults by old PSW address.
- **Dependencies/integration:** Lowcore + control-register emulation.
- **Risks/study notes:** Multi-phase control flow; if first phase fails, later checks are skipped.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/mdeb.c`
- **Purpose/role:** Tests `MDEB/MDEBR` multiply-add style FP op results.
- **Key symbols/config:** Uses union overlay float/double; asserts numeric range around 1.2345*6.789.
- **Dependencies/integration:** User-mode FP asm.
- **Risks/study notes:** Range check (not exact bits) tolerates minor rounding differences.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/mie3-compl.c`
- **Purpose/role:** Tests MIE3 logical-complement instructions via raw encodings.
- **Key symbols/config:** `FbinOp` macro emits `.insn rrf` variants (`ncrk`, `nnrk`, `nxrk`, etc. 32/64-bit).
- **Dependencies/integration:** Requires instruction availability in target CPU.
- **Risks/study notes:** Expected constants include preloaded upper bits (`llihf`), so value construction matters.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/mie3-mvcrl.c`
- **Purpose/role:** Tests `MVCRL` utility behavior and robustness with nonconformant `r0` bits.
- **Key symbols/config:** `mvcrl()` uses `.insn sse`; `test()` does in-place hole insertion in string.
- **Dependencies/integration:** MIE3 facility support.
- **Risks/study notes:** `test_bad_r0` intentionally undefined-by-future-compat behavior; only asserts no crash.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/mie3-sel.c`
- **Purpose/role:** Tests MIE3 select instructions (`selre`, `selgrz`, `selfhrnz`) via raw encodings.
- **Key symbols/config:** `Fi3` macro sets condition with `ltgr` then executes instruction.
- **Dependencies/integration:** Facility-gated user-mode test.
- **Risks/study notes:** Return code inverted style (`nonzero on mismatch`) is compact but less diagnostic.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/mvc-smc.c`
- **Purpose/role:** Tests precise self-modifying code using `MVC` to overwrite executable buffer.
- **Key symbols/config:** Emits synthetic function bytes, executes via function pointer, patches TB with `memcpy_mvc` (`mvc` + `exrl` tail).
- **Dependencies/integration:** Multiarch runtime (`minilib.h`), RWX buffer assumptions.
- **Risks/study notes:** TB invalidation/cache consistency is core target; byte-level codegen makes maintenance delicate.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/mvc.c`
- **Purpose/role:** Validates `MVC` page-fault atomicity and boundary behavior.
- **Key symbols/config:** Uses `mprotect`, `sigsetjmp/siglongjmp`, `mvc_256` over page edges.
- **Dependencies/integration:** POSIX VM/signal behavior.
- **Risks/study notes:** Strongly checks “no partial writes on fault”, a critical memory-side-effect property.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/mvo.c`
- **Purpose/role:** Tests packed-decimal `MVO` nibble move/formatting.
- **Key symbols/config:** Moves 3-byte source into 4-byte destination field and compares byte-for-byte.
- **Dependencies/integration:** User-mode, no extra libs.
- **Risks/study notes:** Good for nibble alignment correctness.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/mxdb.c`
- **Purpose/role:** Tests `MXDB/MXDBR` extended-precision multiply behavior.
- **Key symbols/config:** Union overlays `double[2]` and `long double`; checks approximate result range.
- **Dependencies/integration:** User FP path.
- **Risks/study notes:** Approximate assertions avoid hard bit-exact dependency.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/noexec.c`
- **Purpose/role:** s390x binding for shared no-execute test framework.
- **Key symbols/config:** Supplies arch hooks (`arch_mcontext_pc`, `arch_mcontext_arg`, `arch_flush` no-op); defines asm snippets (`noexec_*`, `exrl_*`) and test cases.
- **Dependencies/integration:** Includes `../multiarch/noexec.c.inc`.
- **Risks/study notes:** Depends on signal context ABI and page-protection behavior; cross-page cases stress precise fault PC.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/pack.c`
- **Purpose/role:** Tests `PACK` conversion of zoned decimal bytes to packed form in-place.
- **Key symbols/config:** Operates on subrange `pack 2(4,data),2(4,data)` and checks expected bytes.
- **Dependencies/integration:** User-mode.
- **Risks/study notes:** In-place overlapping operation catches operand-order mistakes.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/per.S`
- **Purpose/role:** Tests Program Event Recording successful-branching events.
- **Key symbols/config:** Enables PER via control regs 9-11; executes several branch forms; handler checks `program_interruption_code`, `per_code`, `per_address`, old PSW.
- **Dependencies/integration:** Softmmu lowcore + PER emulation support.
- **Risks/study notes:** Complex event sequencing; any mismatch in PSW/per-address capture fails.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/pgm-specification-softmmu.S`
- **Purpose/role:** Shared softmmu harness for specification-exception tests.
- **Key symbols/config:** Common `_start`, `pgm` handler validates code `0x6`, adjusts expected old PSW with `ilc`, compares to actual.
- **Dependencies/integration:** Linked into each pgm-spec asm test via makefile.
- **Risks/study notes:** Central harness correctness is critical; wrong ILC adjustment would invalidate all member tests.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/pgm-specification-user.c`
- **Purpose/role:** Shared linux-user harness for specification-exception tests.
- **Key symbols/config:** Installs `SIGILL` handler; compares `si_addr` with `expected_old_psw[1]`; calls external `test()`.
- **Dependencies/integration:** Paired with per-test asm files exporting `test` and `expected_old_psw`.
- **Risks/study notes:** Uses `_exit` in handler for async-signal safety.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/pgm-specification.mak`
- **Purpose/role:** Central list of pgm-specification test targets.
- **Key symbols/config:** `PGM_SPECIFICATION_TESTS` includes odd-branch/EX/unaligned RL/LPSWE/store cases.
- **Dependencies/integration:** Included by both user and softmmu makefiles.
- **Risks/study notes:** Manifest drift (missing new tests) can silently reduce coverage.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/precise-smc-softmmu.S`
- **Purpose/role:** Softmmu precise self-modifying code test with vector stores patching future instructions.
- **Key symbols/config:** Two phases patch `sgr` into `agr` then into divide-by-zero; checks divide exception and exact old PSW.
- **Dependencies/integration:** Requires vector/AFP enable in control reg (`c0`), lowcore handler.
- **Risks/study notes:** Extremely sensitive to TB boundaries (`jg`/padding) and patch offsets.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/precise-smc-user.c`
- **Purpose/role:** Linux-user precise SMC test by patching live code with `vstl`.
- **Key symbols/config:** `mprotect` to RWX, `patch`/`smc` extern symbols aligned at byte granularity; expects value doubled to 42.
- **Dependencies/integration:** User VM permissions and vector instruction support.
- **Risks/study notes:** Relies on exact inline-asm layout (`.org`, embedded labels).

## `sources/virtualization-containers/qemu/tests/tcg/s390x/rxsbg.c`
- **Purpose/role:** Tests `RXSBG` bit-field rotate/extract with CC outcomes.
- **Key symbols/config:** Helper emits instruction + `ipm`; two cases verify CC0 and CC1 with unchanged results.
- **Dependencies/integration:** User-mode.
- **Risks/study notes:** Immediate fields encode bit positions and options; easy to regress in decoder.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/sam.S`
- **Purpose/role:** Tests `SAM24` specification exception suppression under DAT/home-space mode.
- **Key symbols/config:** Builds page tables manually; enters DAT PSW; expects fault old PSW at suppressed location.
- **Dependencies/integration:** Softmmu translation, control regs, lowcore handler.
- **Risks/study notes:** Highly architecture-specific paging setup; failures can come from MMU setup or instruction semantics.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/sckc.S`
- **Purpose/role:** Tests clock comparator interrupts and external-interrupt return flow.
- **Key symbols/config:** Enables subclass mask, programs comparator via `stck/sckc`, counts events in handler until threshold.
- **Dependencies/integration:** External interrupt lowcore PSWs and timing behavior.
- **Risks/study notes:** Time-dependent loop but bounded by counter; checks return to interrupted PSW path.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/shift.c`
- **Purpose/role:** Broad randomized-vector test for many shift/rotate instructions and CCs.
- **Key symbols/config:** Macro-generated wrappers for single/double register forms; large `tests[]` with expected result/cc.
- **Dependencies/integration:** Uses fixed register pairs for double-word instructions.
- **Risks/study notes:** Dense macro code; high coverage but debugging requires mapping generated function to instruction form.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/signals-s390x.c`
- **Purpose/role:** End-to-end signal semantics test (SIGILL/SIGSEGV), including PSW addr, si_addr, and unwinding/backtrace.
- **Key symbols/config:** asm-defined faulting functions (`illegal_op`, `stg`, `mvc_8`) and asm `main` for controlled unwind marker.
- **Dependencies/integration:** glibc signal/unwind APIs (`backtrace`, `ucontext`), VM map/protect recovery.
- **Risks/study notes:** ABI/unwinder sensitive; one of the higher-maintenance tests.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/softmmu.ld`
- **Purpose/role:** Linker script for system-test kernels.
- **Key symbols/config:** `ENTRY(_start)`; places `.head` then `.text` at address 0; discards all other sections.
- **Dependencies/integration:** Consumed by softmmu makefile for asm kernels.
- **Risks/study notes:** Aggressive `/DISCARD/` means unexpected section usage breaks silently at runtime.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/ssm-early.S`
- **Purpose/role:** Early exception recognition test for `SSM`.
- **Key symbols/config:** `ssm_op` sets invalid bit; expects code `0x6`, ILC `4`, specific old PSW mask bits.
- **Dependencies/integration:** Lowcore program-interrupt state.
- **Risks/study notes:** Complements `exrl-ssm-early` and `stosm-early` for suppression timing consistency.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/stgrl-unaligned.S`
- **Purpose/role:** Fault test for `STGRL` with unaligned doubleword target.
- **Key symbols/config:** Simple `test` + `expected_old_psw`.
- **Dependencies/integration:** pgm-spec list.
- **Risks/study notes:** Store-side alignment trap coverage.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/stosm-early.S`
- **Purpose/role:** Early exception recognition test for `STOSM`.
- **Key symbols/config:** Executes `stosm ssm_op,0x10`; expects code `0x6`, ILC `4`, old PSW mask with bit 3 set.
- **Dependencies/integration:** Lowcore handler.
- **Risks/study notes:** Validates status-mask side effects are reflected in saved PSW on fault.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/stpq.S`
- **Purpose/role:** Tests `STPQ` storing register pair to memory.
- **Key symbols/config:** Loads `%r0/%r1`, stores to `stored_value`, compares 16 bytes.
- **Dependencies/integration:** Softmmu asm kernel.
- **Risks/study notes:** Direct byte compare catches ordering/endian mistakes.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/strl-unaligned.S`
- **Purpose/role:** Fault test for `STRL` on unaligned word target.
- **Key symbols/config:** `test` + expected old PSW.
- **Dependencies/integration:** pgm-spec harness.
- **Risks/study notes:** Completes alignment matrix for RL stores.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/trap.c`
- **Purpose/role:** Tests trap-on-condition instructions (`cgitne`, `citne`) signaling behavior.
- **Key symbols/config:** Installs SIGFPE/SIGILL handler, runs asm sequence with zero/nonzero values, validates signal counts.
- **Dependencies/integration:** Linux signal delivery semantics.
- **Risks/study notes:** Checks `si_code==0` assumption for SIGFPE; portability beyond Linux s390x may differ.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/ts.c`
- **Purpose/role:** Tests `TS` (test-and-set) CC and byte mutation semantics.
- **Key symbols/config:** Helper returns CC nibble from `ipm`; tests with initial `0x80` and `0x7f`.
- **Dependencies/integration:** User-mode.
- **Risks/study notes:** Simple lock-primitive semantic check.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/unaligned-lowcore.S`
- **Purpose/role:** Softmmu test for vector store with lowcore protection/unaligned target near lowcore.
- **Key symbols/config:** Enables lowcore protection + AFP/VX in `c0`; executes `vst %v0,_unaligned`.
- **Dependencies/integration:** Depends on control-register and lowcore-protection emulation.
- **Risks/study notes:** Minimal assertions (quiesce wait only); mainly “must not crash/wrongly fault” style.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/vcksm.c`
- **Purpose/role:** Tests vector checksum instruction `VCKSM`.
- **Key symbols/config:** Uses `S390Vector` from `vx.h`; compares full result vector against expected checksum value.
- **Dependencies/integration:** Requires vector facility (z13 tests).
- **Risks/study notes:** Strong bit-exact expected output.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/vfminmax.c`
- **Purpose/role:** Large semantic test for vector FP min/max modes across NaN/signed-zero policies.
- **Key symbols/config:** Runtime-patched RWX `insn` bytes for `vfmin/vfmax`; extensive policy tables keyed by `m6`; iterates formats/lane packing.
- **Dependencies/integration:** Uses `float.h`, `fenv`, vector facility.
- **Risks/study notes:** One of the densest oracle-driven tests; table interpretation correctness is crucial.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/vistr.c`
- **Purpose/role:** Tests `VISTR` string isolate for 16-bit and 32-bit element sizes.
- **Key symbols/config:** `vistr()` wrapper with immediates `m3/m5`; checks zeroing past terminator.
- **Dependencies/integration:** Depends on `vx.h` and vector facility.
- **Risks/study notes:** Error messages have minor typo (`vitrh/vitrf`) but logic is clear.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/vrep.c`
- **Purpose/role:** Tests `VREP` element replication and invalid-index SIGILL behavior.
- **Key symbols/config:** SIGILL handler inspects faulting opcode bytes and writes marker to `%r2`; tests valid and invalid `i2/m4` combos.
- **Dependencies/integration:** Signal ABI + vector facility.
- **Risks/study notes:** Signal-based negative testing catches decoder bounds checks.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/vstl.c`
- **Purpose/role:** Tests vector store-left `VSTL` partial/full store lengths.
- **Key symbols/config:** Stores with `r3=0`, `1`, `-1`; verifies exact buffer mutations.
- **Dependencies/integration:** Vector facility and `vx.h`.
- **Risks/study notes:** Good coverage of length interpretation including all-bytes case.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/vx.h`
- **Purpose/role:** Shared vector type definitions for s390x vector tests.
- **Key symbols/config:** `S390Vector` union views (`d/w/h/b/f/fd/v`) and element-size constants `ES8..ES64`.
- **Dependencies/integration:** Included by most `v*`/`vxeh2_*` tests.
- **Risks/study notes:** Central ABI helper; layout assumptions must match compiler for inline asm operands.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/vxeh2_vcvt.c`
- **Purpose/role:** Tests Vector Enhancements Facility 2 convert instructions (`vcfps/vcfpl/vcsfp/vclfp`).
- **Key symbols/config:** `M4_XxC` mode selection; compares converted lanes against expected ints/floats.
- **Dependencies/integration:** Built only when z15 support detected.
- **Risks/study notes:** Uses exact equality for float outputs where values are integral/near-integer.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/vxeh2_vlstr.c`
- **Purpose/role:** Tests VXEH2 reversed/element vector load-store instructions (`vler`, `vster`, `vlbr`, `vstbr`, etc.).
- **Key symbols/config:** `vtst` macro compares full vectors; additional scalar spot-checks for element-specific ops.
- **Dependencies/integration:** z15-gated vector test using `vx.h`.
- **Risks/study notes:** Mixed instruction family in one file; failures require isolating which helper path failed.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/vxeh2_vs.c`
- **Purpose/role:** Tests VXEH2 vector shift instructions (`vsl`, `vsra`, `vsrl`, `vsld`, `vsrd`).
- **Key symbols/config:** Constructed per-byte shift counts in `vsi`; compares against fixed expected vectors.
- **Dependencies/integration:** z15 feature tests.
- **Risks/study notes:** Validates both arithmetic/logical and double-vector shift forms.

## `sources/virtualization-containers/qemu/tests/tcg/s390x/vxeh2_vstrs.c`
- **Purpose/role:** Tests `VSTRS` vector string-search behavior for multiple corner cases.
- **Key symbols/config:** `vstrs()` wrapper returns CC; targeted tests for ignored match, empty needle, max length, and no match.
- **Dependencies/integration:** z15 vector feature path, `vx.h`.
- **Risks/study notes:** Case-based checks are concise but meaningful for control-code semantics and result index conventions.

