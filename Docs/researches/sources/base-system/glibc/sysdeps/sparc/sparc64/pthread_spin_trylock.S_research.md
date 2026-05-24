# Research: sources/base-system/glibc/sysdeps/sparc/sparc64/pthread_spin_trylock.S

Source group: `group-003038-8c10916638ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/Implies`
- **Purpose:** Declares sparc64 sysdeps baseline characteristics.
- **Key symbols/config:** `wordsize-64`, IEEE-754 formats (`ldbl-128`, `dbl-64`, `flt-32`).
- **Dependencies / integration:** Drives glibc sysdeps resolution for type/layout and math behavior.
- **Risks / study notes:** Any mismatch here would cascade into ABI/type incompatibility.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/Makefile`
- **Purpose:** sparc64-specific build flags and per-subdir routine selection.
- **Key symbols/config:** `sysdep-CFLAGS += -Wa,-Av9a -mvis`; assembler `-Av9d`; conditional `sysdep_routines` (`align-cpy`, `_Qp_*` set).
- **Dependencies / integration:** Hooks into glibc top-level make logic; soft-fp and math subdirs consume selected objects.
- **Risks / study notes:** Wrong ISA/VIS flags can silently generate unsupported instructions or ABI drift.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/Versions`
- **Purpose:** Symbol version map for libc/libm exports on sparc64.
- **Key symbols/config:** `__align_cpy_*` at `GLIBC_2.1.1`, `_Qp_*` at `GLIBC_2.2`, `exp2l` in `libm` `GLIBC_2.1`.
- **Dependencies / integration:** Controls dynamic linker symbol resolution and compatibility guarantees.
- **Risks / study notes:** Version-set edits are ABI-sensitive; accidental moves break old binaries.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/add_n.S`
- **Purpose:** `__mpn_add_n` limb-wise big-integer addition with carry.
- **Key symbols/config:** reverse-indexed loop, `addcc/movcs` carry propagation, returns final carry in `%o0`.
- **Dependencies / integration:** GMP-origin mpn primitive used by multi-precision math in libc contexts.
- **Risks / study notes:** Carry/loop-bound correctness is critical; highly register/condition-code dependent.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/addmul_1.S`
- **Purpose:** `__mpn_addmul_1` computes `res += s1 * limb`.
- **Key symbols/config:** 32x32 partial products via `mulx`, manual recombination and carry-limb update.
- **Dependencies / integration:** Core mpn multiplication helper.
- **Risks / study notes:** Complex carry chain; easy to regress with minor scheduling/flag changes.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/align-cpy.S`
- **Purpose:** ABI-mandated aligned copy helpers (`__align_cpy_{1,2,4,8,16}`).
- **Key symbols/config:** optimized 8/4-byte loops; `__align_cpy_2` dispatches to aligned paths or `memcpy`; weak aliases for 16 and 1.
- **Dependencies / integration:** Exported as SPARC v9 ABI helper symbols.
- **Risks / study notes:** Assumes alignment contracts; fallback path correctness matters for odd alignments.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/backtrace.h`
- **Purpose:** sparc64 backtrace-private helpers.
- **Key symbols/config:** `backtrace_flush_register_windows()` emits `flushw`; `BACKTRACE_STACK_BIAS`.
- **Dependencies / integration:** Used by glibc backtrace logic to materialize register windows on stack.
- **Risks / study notes:** Missing `flushw` would produce incomplete stacks on SPARC windowed register ABI.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/dl-irel.h`
- **Purpose:** IFUNC-related indirect relocation handler for static/early loader paths.
- **Key symbols/config:** `ELF_MACHINE_IRELA`, `elf_ifunc_invoke(GLRO(dl_hwcap))`, handles `R_SPARC_IRELATIVE`/`R_SPARC_JMP_IREL`.
- **Dependencies / integration:** Calls `sparc64_fixup_plt`; tied to rtld relocation pass.
- **Risks / study notes:** Wrong relocation-type handling is fatal at startup; must preserve hwcap-based resolver semantics.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/dl-machine.h`
- **Purpose:** Main sparc64 dynamic loader machine backend.
- **Key symbols/config:** PIC/GOT bootstrap (`LOAD_PIC_REG`), load-address derivation, PLT setup, relocation core (`elf_machine_rela`, lazy relocs), `RTLD_START` assembly entry.
- **Dependencies / integration:** Central glue among `ldsodefs`, `dl-plt.h`, TLS checks, symbol resolution, profiling hooks.
- **Risks / study notes:** Extremely ABI/relocation-sensitive; small arithmetic mistakes break dynamic linking or TLS.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/dl-plt.h`
- **Purpose:** Runtime patching of SPARC64 PLT entries.
- **Key symbols/config:** `sparc64_fixup_plt(...)` selects branch/call/sethi+or/jmpl sequences by distance/model; explicit I-cache `flush`.
- **Dependencies / integration:** Called from relocation and lazy-binding paths.
- **Risks / study notes:** Thread-safety and instruction ordering are critical; wrong encoding causes control-flow corruption.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/dl-trampoline.S`
- **Purpose:** PLT resolver/profile trampolines.
- **Key symbols/config:** `_dl_runtime_resolve_{0,1}`, profiling variants, register save/restore frames, `_dl_fixup` / `_dl_profile_fixup` / `_dl_audit_pltexit`.
- **Dependencies / integration:** Invoked by PLT0/PLT1 stubs set up by rtld.
- **Risks / study notes:** Stack frame layout and CFI must match ABI exactly; profiling path is especially delicate.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/hp-timing.h`
- **Purpose:** High-precision timing primitive on sparc64.
- **Key symbols/config:** `hp_timing_t` = `unsigned long`; `HP_TIMING_NOW` uses `rd %tick`.
- **Dependencies / integration:** Shared with generic `hp-timing-common.h`.
- **Risks / study notes:** Tick semantics can vary by CPU/virtualization; callers must handle wrap/monotonic assumptions.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/jmpbuf-unwind.h`
- **Purpose:** Defines setjmp/longjmp unwind tests for unwinder.
- **Key symbols/config:** `_JMPBUF_UNWINDS*` compares addresses against saved `%o6` (stack pointer) plus bias.
- **Dependencies / integration:** Used by exception/unwind interop paths.
- **Risks / study notes:** Off-by-bias/offset errors misclassify unwind boundaries, causing EH bugs.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/lshift.S`
- **Purpose:** `__mpn_lshift` left-shifts limb vectors.
- **Key symbols/config:** returns shifted-out high bits; unrolled loops by 4 limbs.
- **Dependencies / integration:** mpn arithmetic backend.
- **Risks / study notes:** Bit splice correctness across limb boundaries is the core hazard.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/memchr.S`
- **Purpose:** Optimized `memchr`.
- **Key symbols/config:** word-at-a-time zero-byte trick with optional `EIGHTBIT_NOT_RARE`; `ASI_PNF` prefetch loads; alignment prologue.
- **Dependencies / integration:** libc `memchr` + hidden builtin definition.
- **Risks / study notes:** Complex control flow; correctness for tail bytes and high-bit data is key.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/memcmp.S`
- **Purpose:** Optimized `memcmp`/`bcmp`/`__memcmpeq`.
- **Key symbols/config:** aligned and misaligned fast paths; `ASI_PNF`; lexicographic return via condition codes.
- **Dependencies / integration:** libc aliases and hidden defs.
- **Risks / study notes:** Tail masking and sign of return value must exactly match C semantics.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/memcpy.S`
- **Purpose:** High-performance `memcpy`/`mempcpy`, including large-copy VIS paths.
- **Key symbols/config:** VIS/faligndata macros, block copy loops, alignment-specialized scalar loops, FPU enable/disable via `%fprs`.
- **Dependencies / integration:** Core libc copy primitive and `__memcpy_large` helper.
- **Risks / study notes:** Very high complexity; overlap is *not* handled (memcpy contract), and FPU state handling is subtle.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/memmove.S`
- **Purpose:** Overlap-safe move routine.
- **Key symbols/config:** forward-copy fast paths plus backward byte-copy for overlap.
- **Dependencies / integration:** libc `memmove`.
- **Risks / study notes:** Correct direction decision is critical; mostly scalar, less risky than memcpy VIS path.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/memset.S`
- **Purpose:** Optimized `memset` with zero/non-zero specializations.
- **Key symbols/config:** scalar alignment stages + block stores with ASI/VIS for large ranges; FPU register usage.
- **Dependencies / integration:** libc `memset`.
- **Risks / study notes:** Alignment/tail logic dense; must preserve exact byte-fill behavior for all sizes.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/mul_1.S`
- **Purpose:** `__mpn_mul_1` limb-vector times single limb.
- **Key symbols/config:** split 64-bit limb into 32-bit pieces, `mulx` partial products, carry-limb output.
- **Dependencies / integration:** mpn multiplication core.
- **Risks / study notes:** Arithmetic recomposition correctness and carry propagation dominate risk.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/pthread_spin_init.c`
- **Purpose:** Placeholder documenting implementation location.
- **Key symbols/config:** no code; points to `pthread_spin_unlock.S`.
- **Dependencies / integration:** Build/source organization aid.
- **Risks / study notes:** Easy to miss when grepping for `pthread_spin_init`.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/pthread_spin_lock.S`
- **Purpose:** Spinlock acquisition.
- **Key symbols/config:** `ldstub` atomic test-and-set, busy wait with `ldub`, memory barriers.
- **Dependencies / integration:** exports `pthread_spin_lock` with symbol-version compatibility.
- **Risks / study notes:** Busy-spin can be unfair; barrier placement must preserve acquire semantics.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/pthread_spin_trylock.S`
- **Purpose:** Non-blocking spinlock acquisition.
- **Key symbols/config:** `ldstub`; returns `EBUSY` when already locked.
- **Dependencies / integration:** versioned `pthread_spin_trylock`.
- **Risks / study notes:** Return-code ABI must remain exact; barrier semantics still required.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/pthread_spin_unlock.S`
- **Purpose:** Spinlock release and spin-init alias implementation.
- **Key symbols/config:** store barrier then clear byte lock; symbol aliasing for `pthread_spin_init`.
- **Dependencies / integration:** versioned exports for lock/unlock/init.
- **Risks / study notes:** Release barrier is essential for memory ordering guarantees.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/pthreaddef.h`
- **Purpose:** NPTL architecture defaults.
- **Key symbols/config:** `ARCH_STACK_DEFAULT_SIZE` 4 MiB, `STACK_ALIGN` 16, `MINIMAL_REST_STACK` 4096, `CURRENT_STACK_FRAME`.
- **Dependencies / integration:** consumed by pthread stack allocation and startup logic.
- **Risks / study notes:** Stack sizing impacts thread-heavy apps and guard behavior.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_add.c`
- **Purpose:** `_Qp_add` software quad-precision add.
- **Key symbols/config:** `FP_*` soft-fp flow + `QP_HANDLE_EXCEPTIONS` inline `faddq` to trigger hardware exception flags.
- **Dependencies / integration:** part of `_Qp_*` ABI helper family.
- **Risks / study notes:** Dual-path (software result, hardware exception simulation) must stay consistent.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_cmp.c`
- **Purpose:** `_Qp_cmp` quad compare returning FCC code mapping.
- **Key symbols/config:** `FP_CMP_Q`, maps `-1 -> 2`; asm `fcmpq` + `_FPU_GETCW`.
- **Dependencies / integration:** `_Qp_*` compare helper set.
- **Risks / study notes:** Condition-code encoding is SPARC-specific; mapping mistakes break callers.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_cmpe.c`
- **Purpose:** `_Qp_cmpe` ordered compare signaling on unordered.
- **Key symbols/config:** `FP_CMP_Q(..., unordered_exception=2)` + asm `fcmpeq`.
- **Dependencies / integration:** `_Qp_*` exception-sensitive comparison API.
- **Risks / study notes:** NaN/unordered semantics are subtle and observable.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_div.c`
- **Purpose:** `_Qp_div` quad divide.
- **Key symbols/config:** `FP_DIV_Q`, pack, exception simulation via `fdivq`.
- **Dependencies / integration:** soft-fp quad arithmetic layer.
- **Risks / study notes:** division corner cases (0/0, inf, denormals) rely on correct soft-fp macros.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_dtoq.c`
- **Purpose:** double -> quad conversion.
- **Key symbols/config:** `FP_EXTEND(Q,D,...)`, asm `fdtoq`.
- **Dependencies / integration:** conversion entrypoints used by ABI helpers.
- **Risks / study notes:** `_FP_W_TYPE_SIZE` conditional paths must match target word model.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_feq.c`
- **Purpose:** equality predicate for quad values.
- **Key symbols/config:** `FP_CMP_EQ_Q`; asm `fcmpq`; returns `!r`.
- **Dependencies / integration:** boolean predicate variant in `_Qp_*`.
- **Risks / study notes:** NaN handling and FCC decode must match documented behavior.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_fge.c`
- **Purpose:** `>=` predicate.
- **Key symbols/config:** compare flow and FCC bit extraction (`(_fcw >> 36) & 1`), returns `(r <= 0)`.
- **Dependencies / integration:** `_Qp_*` relational helpers.
- **Risks / study notes:** Ordered/unordered relation behavior is easy to misread.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_fgt.c`
- **Purpose:** `>` predicate.
- **Key symbols/config:** FCC decode expression `((_fcw >> 36) & 3) - 3`.
- **Dependencies / integration:** `_Qp_*` relational helper.
- **Risks / study notes:** Non-obvious arithmetic mapping for FCC states.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_fle.c`
- **Purpose:** `<=` predicate.
- **Key symbols/config:** `FP_CMP_Q(...,-2,2)` plus FCC bit test.
- **Dependencies / integration:** `_Qp_*` predicates.
- **Risks / study notes:** Unordered path behavior must stay compatible with historical ABI.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_flt.c`
- **Purpose:** `<` predicate.
- **Key symbols/config:** compare + FCC decode (`r == 1`).
- **Dependencies / integration:** `_Qp_*`.
- **Risks / study notes:** Same FCC decoding fragility as other compare wrappers.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_fne.c`
- **Purpose:** `!=` predicate.
- **Key symbols/config:** `FP_CMP_EQ_Q` then FCC-derived nonzero test.
- **Dependencies / integration:** `_Qp_*` predicate group.
- **Risks / study notes:** NaN != semantics are expected; must remain consistent.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_itoq.c`
- **Purpose:** signed 32-bit int -> quad conversion.
- **Key symbols/config:** `FP_FROM_INT_Q(...,32, unsigned int)`; `QP_NO_EXCEPTIONS`.
- **Dependencies / integration:** conversion helper.
- **Risks / study notes:** Type-width assumptions should remain explicit in callers.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_mul.c`
- **Purpose:** quad multiply.
- **Key symbols/config:** overrides `_FP_MUL_MEAT_RESET_FE`; `FP_MUL_Q`; asm `fmulq`.
- **Dependencies / integration:** soft-fp + sparc64 exception handling model.
- **Risks / study notes:** Rounding-mode control-word interactions are delicate.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_neg.S`
- **Purpose:** quad sign negation.
- **Key symbols/config:** loads two 64-bit halves, `fnegd` on high/sign-containing part.
- **Dependencies / integration:** tiny asm helper in `_Qp_*` set.
- **Risks / study notes:** Assumes sign bit placement in high doubleword of quad format.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_qtod.c`
- **Purpose:** quad -> double conversion.
- **Key symbols/config:** `FP_TRUNC(D,Q,...)`; asm `fqtod`.
- **Dependencies / integration:** conversion layer.
- **Risks / study notes:** precision loss and exception behavior must align with ABI.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_qtoi.c`
- **Purpose:** quad -> signed int (round-toward-zero).
- **Key symbols/config:** `#define FP_ROUNDMODE FP_RND_ZERO`; asm `fqtoi`.
- **Dependencies / integration:** integer conversion helper.
- **Risks / study notes:** overflow/invalid cases rely on soft-fp + exception simulation path.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_qtos.c`
- **Purpose:** quad -> float conversion.
- **Key symbols/config:** `FP_TRUNC(S,Q,...)`; asm `fqtos`.
- **Dependencies / integration:** conversion helper.
- **Risks / study notes:** precision/underflow edge cases are important test targets.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_qtoui.c`
- **Purpose:** quad -> unsigned int (round-toward-zero).
- **Key symbols/config:** `FP_TO_INT_Q(...,32,-1)`; asm `fqtoi`.
- **Dependencies / integration:** unsigned conversion helper.
- **Risks / study notes:** negative input handling semantics are implementation-defined-sensitive.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_qtoux.c`
- **Purpose:** quad -> unsigned long conversion.
- **Key symbols/config:** `FP_TO_INT_Q(...,64,-1)`; asm `fqtox`.
- **Dependencies / integration:** conversion helper.
- **Risks / study notes:** 64-bit overflow behavior and exceptions need validation.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_qtox.c`
- **Purpose:** quad -> signed long conversion.
- **Key symbols/config:** `FP_TO_INT_Q(...,64,1)`; asm `fqtox`.
- **Dependencies / integration:** conversion helper.
- **Risks / study notes:** same conversion-edge risks as above, with signed saturation/invalid concerns.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_sqrt.c`
- **Purpose:** quad square root.
- **Key symbols/config:** `FP_SQRT_Q`; asm `fsqrtq`.
- **Dependencies / integration:** arithmetic helper.
- **Risks / study notes:** negative inputs/NaNs and inexact exceptions are key behavior points.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_stoq.c`
- **Purpose:** float -> quad conversion.
- **Key symbols/config:** `FP_EXTEND(Q,S,...)`; asm `fstoq`.
- **Dependencies / integration:** conversion helper.
- **Risks / study notes:** word-size conditional conversion path needs coverage.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_sub.c`
- **Purpose:** quad subtraction.
- **Key symbols/config:** semiraw unpack/pack path, `FP_SUB_Q`; asm `fsubq`.
- **Dependencies / integration:** arithmetic helper.
- **Risks / study notes:** borrow/cancellation edge cases plus exception mirroring.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_uitoq.c`
- **Purpose:** unsigned int -> quad conversion.
- **Key symbols/config:** `FP_FROM_INT_Q(...,32,unsigned int)`; no exceptions.
- **Dependencies / integration:** conversion helper.
- **Risks / study notes:** straightforward but tied to exact width assumptions.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_util.c`
- **Purpose:** triggers hardware FP exceptions corresponding to soft-fp exception mask.
- **Key symbols/config:** `__Qp_handle_exceptions`; tiny inline FP ops (`fdivs`, `fmuls`, `fdivd`) for each flag.
- **Dependencies / integration:** called by `FP_HANDLE_EXCEPTIONS` / `QP_HANDLE_EXCEPTIONS`.
- **Risks / study notes:** intentionally side-effectful; relies on precise FPU exception behavior.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_uxtoq.c`
- **Purpose:** unsigned long -> quad conversion.
- **Key symbols/config:** `FP_FROM_INT_Q(...,64,unsigned long)`.
- **Dependencies / integration:** conversion helper.
- **Risks / study notes:** minimal logic; ABI width dependency remains.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/qp_xtoq.c`
- **Purpose:** signed long -> quad conversion.
- **Key symbols/config:** `FP_FROM_INT_Q(...,64,unsigned long)` with signed input variable.
- **Dependencies / integration:** conversion helper.
- **Risks / study notes:** signedness interplay in macro arguments is worth re-checking during refactors.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/rawmemchr.S`
- **Purpose:** `rawmemchr` (unbounded scan until byte found).
- **Key symbols/config:** same word-scan byte-detect idiom as `memchr`, but no length termination.
- **Dependencies / integration:** libc hidden/weak aliases.
- **Risks / study notes:** assumes target byte exists; caller misuse can read past valid memory indefinitely.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/rshift.S`
- **Purpose:** `__mpn_rshift` right-shifts limb vectors.
- **Key symbols/config:** unrolled limb stitching; returns shifted-out low bits.
- **Dependencies / integration:** mpn arithmetic backend.
- **Risks / study notes:** cross-limb bit merge logic is the main correctness hotspot.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/rtld-memcpy.c`
- **Purpose:** rtld-local memcpy/mempcpy source inclusion.
- **Key symbols/config:** `NO_MEMPCPY_STPCPY_REDIRECT` and includes generic C implementations.
- **Dependencies / integration:** used for dynamic linker build where full libc symbol redirection is constrained.
- **Risks / study notes:** different implementation from main libc asm path; consistency testing is useful.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/rtld-memmove.c`
- **Purpose:** rtld-local memmove via generic wordcopy implementation.
- **Key symbols/config:** includes `wordcopy.c` and `memmove.c`.
- **Dependencies / integration:** dynamic linker-safe memory move implementation.
- **Risks / study notes:** performance lower than asm path but safer for early rtld environment.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/rtld-memset.c`
- **Purpose:** rtld-local memset plus alias.
- **Key symbols/config:** includes generic `memset.c`; strong alias `__memset_ultra1` in rtld.
- **Dependencies / integration:** satisfies rtld symbol needs without full asm dependencies.
- **Risks / study notes:** alias naming ties into historical symbol expectations.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/sfp-machine.h`
- **Purpose:** sparc64 soft-fp machine configuration for `_Q*`/`_Qp_*`.
- **Key symbols/config:** word type sizes, mul/div meat macros, NaN policy, rounding/exception macros, `QP_HANDLE_EXCEPTIONS`, `QP_CLOBBER`.
- **Dependencies / integration:** foundational header consumed by all quad soft-fp C files.
- **Risks / study notes:** tiny macro changes can alter IEEE behavior globally; high regression impact.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/stackguard-macros.h`
- **Purpose:** stack/ptr guard retrieval macros.
- **Key symbols/config:** loads guards from `%g7+0x28` and `%g7+0x30`.
- **Dependencies / integration:** used by SSP/fortify internals.
- **Risks / study notes:** offset assumptions must match TCB layout exactly.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/start.S`
- **Purpose:** program entry `_start` for elf64-sparc.
- **Key symbols/config:** stack frame setup, argc/argv extraction with `STACK_BIAS`, `__libc_start_main` call, `__data_start`.
- **Dependencies / integration:** earliest libc startup boundary between kernel/rtld and user `main`.
- **Risks / study notes:** ABI register/stack contract is strict; any mismatch breaks all binaries.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/stpcpy.S`
- **Purpose:** `stpcpy` optimized copy returning end pointer.
- **Key symbols/config:** aligned/misaligned fast paths, word-at-a-time NUL detection.
- **Dependencies / integration:** `__stpcpy`, weak alias `stpcpy`, hidden defs.
- **Risks / study notes:** return-pointer calculation paths are numerous; good candidate for focused tests.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/stpncpy.S`
- **Purpose:** `stpncpy` with bounded copy + zero padding and end-pointer return.
- **Key symbols/config:** complex mixed path handling for count exhaustion vs NUL detection.
- **Dependencies / integration:** `__stpncpy`/`stpncpy`.
- **Risks / study notes:** especially error-prone due to dual semantics (padding + pointer return).

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strcat.S`
- **Purpose:** optimized concatenation (`strcat`).
- **Key symbols/config:** first scans dst terminator, then copies src with word NUL detection.
- **Dependencies / integration:** libc `strcat`.
- **Risks / study notes:** two-phase control flow (find end then copy) increases branch complexity.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strchr.S`
- **Purpose:** optimized `strchr` and `strrchr` implementations in one file.
- **Key symbols/config:** separate paths for search-char zero/non-zero; `strrchr` tracks last match.
- **Dependencies / integration:** aliases `index`/`rindex`; hidden builtin defs.
- **Risks / study notes:** many exit labels; verify last-occurrence logic and NUL-stop behavior.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strcmp.S`
- **Purpose:** optimized `strcmp` with aligned and barrel-shift misaligned paths.
- **Key symbols/config:** byte-zero mask derivation and first-difference resolution; named register map macros.
- **Dependencies / integration:** libc `strcmp`.
- **Risks / study notes:** nuanced mask math and misalignment barrel shifting are primary maintenance risks.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strcpy.S`
- **Purpose:** optimized `strcpy`.
- **Key symbols/config:** same alignment and NUL-byte detection strategy as stpcpy, returning original dst.
- **Dependencies / integration:** libc `strcpy`.
- **Risks / study notes:** correctness coupled with end-of-string detection; many specialized tails.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strcspn.S`
- **Purpose:** `strcspn` via 256-bit bitmap of reject set.
- **Key symbols/config:** stack-local bitset (4x64-bit blocks), then bulk scan source bytes.
- **Dependencies / integration:** libc `strcspn`.
- **Risks / study notes:** stack-frame offsets and bit-index calculations must stay synchronized.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strlen.S`
- **Purpose:** optimized `strlen`.
- **Key symbols/config:** aligns down then masks pre-bytes; word NUL-detection and byte-position decode.
- **Dependencies / integration:** libc `strlen`.
- **Risks / study notes:** pre-alignment masking correctness is crucial for unaligned starts.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strncmp.S`
- **Purpose:** bounded string compare.
- **Key symbols/config:** aligned/unaligned paths, word compare with NUL detection, careful tail-by-count handling.
- **Dependencies / integration:** libc `strncmp`.
- **Risks / study notes:** count semantics + NUL semantics interaction is a common regression area.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strncpy.S`
- **Purpose:** bounded copy with zero-fill (`strncpy`).
- **Key symbols/config:** fast copy until NUL or count exhausted; explicit zeroing loops for remainder.
- **Dependencies / integration:** libc `strncpy`.
- **Risks / study notes:** heavy branching around short counts and early-NUL padding.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strpbrk.S`
- **Purpose:** `strpbrk` using stack bitmap of accept set.
- **Key symbols/config:** same 4x64-bit membership table pattern as `strcspn`, returns pointer on first match.
- **Dependencies / integration:** libc `strpbrk`.
- **Risks / study notes:** must distinguish NUL termination vs accepted-character hits correctly.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strrchr.c`
- **Purpose:** source-location marker only.
- **Key symbols/config:** comment points to `strchr.S`.
- **Dependencies / integration:** avoids duplicate implementation.
- **Risks / study notes:** none in code; mainly navigation metadata.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/strspn.S`
- **Purpose:** `strspn` via stack bitmap of accept set.
- **Key symbols/config:** same bitset build as `strcspn/strpbrk`; scans until first non-member.
- **Dependencies / integration:** libc `strspn`.
- **Risks / study notes:** inverse-membership condition vs `strcspn` is easy to invert accidentally during edits.

