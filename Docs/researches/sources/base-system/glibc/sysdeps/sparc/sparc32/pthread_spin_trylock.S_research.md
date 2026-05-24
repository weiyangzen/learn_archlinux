# Research: sources/base-system/glibc/sysdeps/sparc/sparc32/pthread_spin_trylock.S

Source group: `group-003031-99344b049c36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/Implies`
- **Purpose:** Declares sysdeps inheritance for 32-bit SPARC.
- **Important symbols/config:** `wordsize-32`, IEEE formats `ieee754/ldbl-128`, `dbl-64`, `flt-32`.
- **Dependencies/integration:** Drives glibc sysdeps selection and floating ABI expectations.
- **Risks/study notes:** Any mismatch here propagates into type layout/ABI breakage for math and libc interfaces.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/Makefile`
- **Purpose:** Selects SPARC32-specific objects for `gnulib` and `soft-fp`.
- **Important symbols/config:** `divrem := sdiv udiv rem urem`; `sysdep_routines`; `.udiv` wrap via `-Wl,--wrap=.udiv`; `sparc32-quad-routines`.
- **Dependencies/integration:** Connects low-level asm arithmetic and `_Q_*` software quad-float routines into libc/libm builds.
- **Risks/study notes:** `.udiv` wrapping is ABI-sensitive; wrong link behavior creates PLT/self-reference issues noted in comment.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/Versions`
- **Purpose:** Symbol version script for SPARC32 exports.
- **Important symbols/config:** `GLIBC_2.0` exports `.div/.mul/.rem/.udiv/.umul/.urem`; `GLIBC_2.4` exports `_Q_*`; `libm GLIBC_2.23` exports `__sqrtl_finite`.
- **Dependencies/integration:** Enforces runtime ABI compatibility across libc/libm.
- **Risks/study notes:** Changing symbol lists/versions breaks binary compatibility immediately.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/__longjmp.S`
- **Purpose:** SPARC32 `__longjmp` with register-window unwinding and pointer guarding.
- **Important symbols/config:** `JB_SP/JB_FP/JB_PC`; `ST_FLUSH_WINDOWS`; `PTR_DEMANGLE/PTR_DEMANGLE2`; loop over `%fp` windows.
- **Dependencies/integration:** Must match `setjmp.S`, `jmpbuf-offsets.h`, kernel trap semantics, pointer-guard ABI.
- **Risks/study notes:** Incorrect window flushing or demangling causes control-flow corruption; thread-path vs same-stack path is subtle.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/add_n.S`
- **Purpose:** GMP limb addition `__mpn_add_n` for equal-length vectors.
- **Important symbols/config:** Multiple alignment-specialized paths (`V1a/V1b/V2`), block loops (8 limbs / 2 limbs / tail), carry via `addx/addxcc`.
- **Dependencies/integration:** Used by big-integer primitives in glibc’s imported GMP layer.
- **Risks/study notes:** Alignment and carry-save/restore patterns are complex; high regression risk on refactor.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/addmul_1.S`
- **Purpose:** GMP `__mpn_addmul_1`: multiply vector by limb and add into destination.
- **Important symbols/config:** Unrolled 4-limb scheduling, jump-table entry alignment (`LOC(00..11)`), `umul` + `%y` reads for high product.
- **Dependencies/integration:** Core primitive for multi-precision multiplication.
- **Risks/study notes:** Pipeline/latency-tuned ordering is architecture-specific; `%y` hazards and carry chain correctness are critical.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/alloca.S`
- **Purpose:** Implements `__builtin_alloca` ABI helper.
- **Important symbols/config:** `sub %sp, %o0, %sp`; returns `%sp + 96` to preserve register-save area.
- **Dependencies/integration:** Used by compilers/runtime expecting SPARC frame layout.
- **Risks/study notes:** Hardcoded `96` matches ABI convention; wrong value breaks caller stack assumptions.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/backtrace.h`
- **Purpose:** SPARC32 backtrace helpers.
- **Important symbols/config:** `backtrace_flush_register_windows()` trap; `BACKTRACE_STACK_BIAS 0`.
- **Dependencies/integration:** Backtrace logic needs register windows flushed to memory.
- **Risks/study notes:** Missing flush leads to incomplete/incorrect stack unwinds.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/bsd-_setjmp.S`
- **Purpose:** Stub note: `_setjmp` implementation is shared in `setjmp.S`.
- **Important symbols/config:** None beyond indirection.
- **Dependencies/integration:** Keeps BSD alias file structure.
- **Risks/study notes:** Low; only documentation aliasing.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/bsd-setjmp.S`
- **Purpose:** Stub note: `setjmp` implementation is in `setjmp.S`.
- **Important symbols/config:** None.
- **Dependencies/integration:** Alias organization.
- **Risks/study notes:** Low.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/configure`
- **Purpose:** Generated configure fragment enforcing SPARC32 toolchain constraints.
- **Important symbols/config:** Requires `__sparc_v8__ || __sparc_v9__`; rejects CAS codegen needing external `libatomic`.
- **Dependencies/integration:** Build-time gate for valid compiler/target behavior.
- **Risks/study notes:** Generated file; edit `configure.ac` instead. Failures block unsupported toolchains early.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/configure.ac`
- **Purpose:** Source Autoconf logic for SPARC32 checks.
- **Important symbols/config:** `AC_CACHE_CHECK` for v8+/v9 macros; assembly scan for `__atomic_compare_exchange_4`.
- **Dependencies/integration:** Produces `configure`; controls portability guarantees.
- **Risks/study notes:** Toolchain behavior drift can trigger false positives/negatives; keep check minimal and deterministic.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/dl-irel.h`
- **Purpose:** Static/bare irelative relocation handlers for SPARC32.
- **Important symbols/config:** `ELF_MACHINE_IRELA 1`; handles `R_SPARC_IRELATIVE`, `R_SPARC_JMP_IREL`, `R_SPARC_NONE`.
- **Dependencies/integration:** Uses `sparc_fixup_plt`, `GLRO(dl_hwcap)`, loader fatal path.
- **Risks/study notes:** Unexpected reloc types are fatal; IFUNC resolver call signature must remain exact.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/dl-machine.h`
- **Purpose:** Main SPARC32 dynamic-loader machine layer.
- **Important symbols/config:** Host matching (`EM_SPARC`, `EM_SPARC32PLUS`+`HWCAP_SPARC_V9`), GOT/PIC setup macros, `RTLD_START`, relocation dispatch in `elf_machine_rela`, PLT runtime setup/fixups, TLS reloc handling.
- **Dependencies/integration:** Central integration with ld.so (`link_map`, relocation engine, profiling/audit hooks).
- **Risks/study notes:** High complexity and ABI sensitivity (PLT encoding, instruction cache flush, IFUNC/TLS semantics, bootstrap vs non-bootstrap paths).

### `sources/base-system/glibc/sysdeps/sparc/sparc32/dl-plt.h`
- **Purpose:** Encodes SPARC32 PLT patching logic for resolved symbols.
- **Important symbols/config:** Opcode constants (`BA`, `BA_PT`, `SETHI_G1`, `JMP_G1`); `sparc_fixup_plt(reloc, reloc_addr, value, t, do_flush)`.
- **Dependencies/integration:** Called from lazy/bind-now reloc paths.
- **Risks/study notes:** Self-modifying code correctness depends on write ordering + `flush`; thread-safety path (`t`) is crucial.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/dl-trampoline.S`
- **Purpose:** Runtime PLT trampolines for lazy binding and audit profiling.
- **Important symbols/config:** `_dl_runtime_resolve`, `_dl_runtime_profile`, `_dl_profile_save_regs`, `_dl_profile_invoke`; CFI annotations.
- **Dependencies/integration:** Connects PLT entry stubs to `_dl_fixup`/`_dl_profile_fixup`/audit hooks.
- **Risks/study notes:** Register window and frame layout must match audit ABI (`La_sparc32_regs` assumptions).

### `sources/base-system/glibc/sysdeps/sparc/sparc32/dotmul.S`
- **Purpose:** Implements legacy `.mul` ABI entry using SPARC multiply.
- **Important symbols/config:** `smul` result low in `%o0`, high via `%y` returned in `%o1`.
- **Dependencies/integration:** Exported/versioned in `Versions`.
- **Risks/study notes:** Old ABI symbol; must keep calling convention stable.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/ieee754.h`
- **Purpose:** Bitfield unions for IEEE754 float/double/quad layouts.
- **Important symbols/config:** `union ieee754_float/double/ieee854_long_double`; endian-dependent field order; bias constants.
- **Dependencies/integration:** Used by libc/math internals needing bit-level FP inspection.
- **Risks/study notes:** Bitfield layout is compiler/ABI sensitive; endian branches are critical.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/jmpbuf-offsets.h`
- **Purpose:** Defines SPARC jmpbuf slot indexes.
- **Important symbols/config:** `JB_SP=0`, `JB_FP=1`, `JB_PC=2`.
- **Dependencies/integration:** Shared by `setjmp`, `longjmp`, unwind helpers.
- **Risks/study notes:** Any index change requires coordinated assembly updates everywhere.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/jmpbuf-unwind.h`
- **Purpose:** Unwind helper macros using SPARC jmpbuf layout.
- **Important symbols/config:** `_JMPBUF_UNWINDS*`, `_jmpbuf_sp()` with `PTR_DEMANGLE`, `__libc_unwind_longjmp`.
- **Dependencies/integration:** Used by exception/unwind and cancellation paths.
- **Risks/study notes:** Contains typo comment (`lobngjmp`); logic relies on pointer mangling consistency.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/lshift.S`
- **Purpose:** GMP `__mpn_lshift` (left shift limb array).
- **Important symbols/config:** Processes from end; returns shifted-out bits via stack temp (`[%sp+80]`).
- **Dependencies/integration:** Big-int shift primitive.
- **Risks/study notes:** Reverse iteration and mixed `sll/srl/or` chains are easy to break; stack scratch offset is ABI-fragile.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/memchr.S`
- **Purpose:** SPARC v7 optimized `memchr`.
- **Important symbols/config:** Byte-alignment prologue + 32-bit zero-detection trick with `0x01010101/0x80808080`; tail byte checks.
- **Dependencies/integration:** libc exported `memchr` (`weak_alias`, hidden defs).
- **Risks/study notes:** False-positive word test handled by byte verification; bounds logic must preserve `n` exactly.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/memcpy.S`
- **Purpose:** Highly optimized SPARC v7 `memcpy` and `__mempcpy`.
- **Important symbols/config:** Extensive macroized chunk movers (`MOVE_*`, `SMOVE_*`), fast aligned/unaligned paths, dynamic branch-into-tail code.
- **Dependencies/integration:** Core libc hot path; aliases for `memcpy`/`mempcpy`.
- **Risks/study notes:** Very high maintenance risk; overlap is undefined for `memcpy`, but mis-handling align cases causes silent corruption.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/memset.S`
- **Purpose:** Optimized SPARC v7 `memset`.
- **Important symbols/config:** Expands byte to word/dword pattern; big 128-byte loop via `ZERO_BIG_BLOCK`; fine-grained tails.
- **Dependencies/integration:** libc core memory primitive.
- **Risks/study notes:** Entry alignment and small-size tails are branch-dense; easy off-by-one regressions.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/mul_1.S`
- **Purpose:** GMP `__mpn_mul_1` (vector × limb).
- **Important symbols/config:** Unrolled scheduler with `%y` high product reads; jump-table entry for size mod 4.
- **Dependencies/integration:** Multi-precision multiplication backbone.
- **Risks/study notes:** Carry propagation and `%y` timing assumptions are architecture-sensitive.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/pthread_spin_lock.S`
- **Purpose:** SPARC32 `pthread_spin_lock` implementation.
- **Important symbols/config:** Atomic `ldstub` try/acquire; busy wait with `ldub`; symbol versioning to `GLIBC_2_34` plus compat symbol for old `libpthread`.
- **Dependencies/integration:** NPTL spinlock ABI transition (libpthread merge into libc).
- **Risks/study notes:** Pure spin loop can starve under contention; no backoff/pause.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/pthread_spin_trylock.S`
- **Purpose:** SPARC32 non-blocking spin trylock.
- **Important symbols/config:** `ldstub`; returns `EBUSY` on contention; versioned/compat symbols like lock variant.
- **Dependencies/integration:** pthread spinlock API surface.
- **Risks/study notes:** Semantics rely on byte lock state (`0` unlocked).

### `sources/base-system/glibc/sysdeps/sparc/sparc32/pthreaddef.h`
- **Purpose:** SPARC thread defaults/constants.
- **Important symbols/config:** `ARCH_STACK_DEFAULT_SIZE=2MiB`, `STACK_ALIGN=16`, `MINIMAL_REST_STACK=2048`, `CURRENT_STACK_FRAME`.
- **Dependencies/integration:** Used by thread creation and stack management internals.
- **Risks/study notes:** Hard-coded stack frame arithmetic (`+2*64`) assumes ABI window-save model.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_add.c`
- **Purpose:** `_Q_add` software quad-precision addition.
- **Important symbols/config:** `FP_UNPACK_SEMIRAW_Q`, `FP_ADD_Q`, `FP_PACK_SEMIRAW_Q`, `FP_HANDLE_EXCEPTIONS`.
- **Dependencies/integration:** `soft-fp.h`, `quad.h`, exported `_Q_*` ABI.
- **Risks/study notes:** Exception/rounding behavior must match SPARC quad ABI expectations.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_cmp.c`
- **Purpose:** `_Q_cmp` condition-code style compare.
- **Important symbols/config:** `FP_CMP_Q(r, B, A, 3, 1)` and remap `-1 -> 2`.
- **Dependencies/integration:** soft-fp compare semantics.
- **Risks/study notes:** Nonstandard return encoding; callers depend on exact mapping.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_cmpe.c`
- **Purpose:** `_Q_cmpe` compare with unordered exception signaling.
- **Important symbols/config:** `FP_CMP_Q(..., 3, 2)`; remap `-1 -> 2`.
- **Dependencies/integration:** soft-fp exception path.
- **Risks/study notes:** Distinguish from `_Q_cmp` only by exception mode argument.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_div.c`
- **Purpose:** `_Q_div` software quad division.
- **Important symbols/config:** full unpack/pack (`FP_UNPACK_Q`, `FP_DIV_Q`, `FP_PACK_Q`) + rounding init.
- **Dependencies/integration:** soft-fp core.
- **Risks/study notes:** Division edge cases (NaN/inf/zero) delegated to macro layer; ABI depends on it.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_dtoq.c`
- **Purpose:** Convert `double` to `long double` quad (`_Q_dtoq`).
- **Important symbols/config:** `FP_EXTEND(Q,D,...)` branches on `_FP_W_TYPE_SIZE`.
- **Dependencies/integration:** `double.h`, `quad.h`, machine fp-word size config.
- **Risks/study notes:** Word-size conditional must stay synchronized with `sfp-machine.h`.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_feq.c`
- **Purpose:** `_Q_feq` predicate `a == b`.
- **Important symbols/config:** `FP_CMP_EQ_Q`; returns `!r`.
- **Dependencies/integration:** soft-fp compare helper.
- **Risks/study notes:** Inverted return is intentional and easy to misread.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_fge.c`
- **Purpose:** `_Q_fge` predicate `a >= b`.
- **Important symbols/config:** `FP_CMP_Q(r, B, A, 3, 2)` then `return (r <= 0)`.
- **Dependencies/integration:** soft-fp compare contract.
- **Risks/study notes:** Depends on specific comparator ordering and code values.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_fgt.c`
- **Purpose:** `_Q_fgt` predicate `a > b`.
- **Important symbols/config:** same compare macro, returns `r == -1`.
- **Dependencies/integration:** `_Q_f*` predicate family.
- **Risks/study notes:** Return mapping tightly coupled to `FP_CMP_Q` encoding.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_fle.c`
- **Purpose:** `_Q_fle` predicate `a <= b`.
- **Important symbols/config:** compare args `(-2,2)` and `return (r >= 0)`.
- **Dependencies/integration:** soft-fp compare mode variation.
- **Risks/study notes:** Different compare flags vs other predicates; subtle.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_flt.c`
- **Purpose:** `_Q_flt` predicate `a < b`.
- **Important symbols/config:** compare and `return (r == 1)`.
- **Dependencies/integration:** `_Q_f*` family.
- **Risks/study notes:** Same compare call as `_Q_fgt`; only post-check differs.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_fne.c`
- **Purpose:** `_Q_fne` predicate `a != b`.
- **Important symbols/config:** `FP_CMP_EQ_Q` then return raw `r`.
- **Dependencies/integration:** soft-fp eq comparator.
- **Risks/study notes:** Return value is direct comparator output, not normalized bool by `!`.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_itoq.c`
- **Purpose:** Convert signed 32-bit int to quad.
- **Important symbols/config:** `FP_NO_EXCEPTIONS`; `FP_FROM_INT_Q(...,32, unsigned int)`.
- **Dependencies/integration:** soft-fp integer conversion macros.
- **Risks/study notes:** Suppresses FP exceptions intentionally for this ABI routine.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_lltoq.c`
- **Purpose:** Convert signed 64-bit int to quad.
- **Important symbols/config:** `FP_NO_EXCEPTIONS`; `FP_FROM_INT_Q(...,64,unsigned long long)`.
- **Dependencies/integration:** soft-fp conversion.
- **Risks/study notes:** Signed source copied into temp `b`; macro decides interpretation.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_mul.c`
- **Purpose:** `_Q_mul` quad multiplication.
- **Important symbols/config:** `FP_UNPACK_Q`, `FP_MUL_Q`, `FP_PACK_Q`, exception handling.
- **Dependencies/integration:** soft-fp arithmetic path.
- **Risks/study notes:** Rounding mode fetched at runtime; environment-sensitive behavior.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_neg.c`
- **Purpose:** `_Q_neg` negates quad sign.
- **Important symbols/config:** Fast path toggles sign bit in raw words based on endian/word-size; fallback uses `FP_NEG_Q`.
- **Dependencies/integration:** `soft-fp.h` macros and compile-time layout constants.
- **Risks/study notes:** Bit-index logic is layout-critical; fallback protects unusual configs.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_qtod.c`
- **Purpose:** Convert quad to double.
- **Important symbols/config:** `FP_TRUNC(D,Q,...)`; semiraw unpack/pack.
- **Dependencies/integration:** `double.h`, `quad.h`.
- **Risks/study notes:** Precision loss and inexact exceptions are expected behavior.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_qtoi.c`
- **Purpose:** Convert quad to signed int (`round toward zero`).
- **Important symbols/config:** `#define FP_ROUNDMODE FP_RND_ZERO`; `FP_TO_INT_Q(...,32,1)`.
- **Dependencies/integration:** soft-fp to-int path.
- **Risks/study notes:** Overflow/invalid behavior comes from macro policy + exception handling.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_qtoll.c`
- **Purpose:** Convert quad to signed long long (`round toward zero`).
- **Important symbols/config:** `FP_TO_INT_Q(...,64,1)`.
- **Dependencies/integration:** same conversion framework as `_Q_qtoi`.
- **Risks/study notes:** Large-range edge handling is macro-defined; verify with ABI tests.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_qtos.c`
- **Purpose:** Convert quad to float.
- **Important symbols/config:** `FP_TRUNC(S,Q,...)` conditional on `_FP_W_TYPE_SIZE`.
- **Dependencies/integration:** `single.h`, `quad.h`.
- **Risks/study notes:** High chance of overflow/underflow/inexact flags on conversion.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_qtou.c`
- **Purpose:** Convert quad to unsigned int (`round toward zero`).
- **Important symbols/config:** `FP_TO_INT_Q(...,32,-1)`.
- **Dependencies/integration:** soft-fp unsigned conversion semantics.
- **Risks/study notes:** Negative input behavior is macro-policy-dependent (typically invalid/undefined result + flags).

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_qtoull.c`
- **Purpose:** Convert quad to unsigned long long (`round toward zero`).
- **Important symbols/config:** `FP_TO_INT_Q(...,64,-1)`.
- **Dependencies/integration:** soft-fp conversion pipeline.
- **Risks/study notes:** Same signedness edge concerns as `_Q_qtou`.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_sqrt.c`
- **Purpose:** `_Q_sqrt` quad square root.
- **Important symbols/config:** `FP_SQRT_Q` with full unpack/pack.
- **Dependencies/integration:** soft-fp math emulation.
- **Risks/study notes:** Domain/NaN/rounding exceptions are macro-driven and must match ABI.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_stoq.c`
- **Purpose:** Convert float to quad.
- **Important symbols/config:** `FP_EXTEND(Q,S,...)` with word-size branch.
- **Dependencies/integration:** `single.h`, `quad.h`.
- **Risks/study notes:** Uses raw packing/unpacking; exception behavior from soft-fp.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_sub.c`
- **Purpose:** `_Q_sub` quad subtraction.
- **Important symbols/config:** semiraw unpack/pack (`FP_SUB_Q` path).
- **Dependencies/integration:** soft-fp core arithmetic.
- **Risks/study notes:** Semiraw choice differs from some other ops; preserve consistency with legacy behavior.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_ulltoq.c`
- **Purpose:** Convert unsigned long long to quad.
- **Important symbols/config:** `FP_NO_EXCEPTIONS`; `FP_FROM_INT_Q(...,64,unsigned long long)`.
- **Dependencies/integration:** soft-fp conversion.
- **Risks/study notes:** No exception simulation for this routine by design.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_util.c`
- **Purpose:** Helper to simulate FP exception side effects for `_Q_*`.
- **Important symbols/config:** `___Q_simulate_exceptions(int)` triggers real FP ops (`fdivs/fmuls/fdivd`) based on bitmask; `___Q_zero`.
- **Dependencies/integration:** Called from `FP_HANDLE_EXCEPTIONS` in `sfp-machine.h`.
- **Risks/study notes:** Relies on hardware FP instructions being available and side effects matching expected flags.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/q_utoq.c`
- **Purpose:** Convert unsigned int to quad.
- **Important symbols/config:** `FP_NO_EXCEPTIONS`; `FP_FROM_INT_Q(...,32,unsigned int)`.
- **Dependencies/integration:** soft-fp conversion.
- **Risks/study notes:** Straight conversion wrapper; low local complexity.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/rem.S`
- **Purpose:** Implements legacy signed remainder symbol `.rem`.
- **Important symbols/config:** `sdivcc` quotient with overflow fixup, `smul` back-multiply, subtract.
- **Dependencies/integration:** paired with `.div/.udiv/.urem` ABI set.
- **Risks/study notes:** Signed overflow path (`bvs`) correctness is critical.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/rshift.S`
- **Purpose:** GMP `__mpn_rshift` (right shift limb array).
- **Important symbols/config:** forward iteration, saved return bits in stack temp, unrolled loops.
- **Dependencies/integration:** big-int shift primitive complementing `lshift`.
- **Risks/study notes:** Similar carry/bit-splice fragility as `lshift`.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/sdiv.S`
- **Purpose:** Implements legacy signed divide symbol `.div`.
- **Important symbols/config:** sign-extend into `%y`; `sdivcc`; overflow adjustment with `xnor`.
- **Dependencies/integration:** exported through symbol version map.
- **Risks/study notes:** Hardware divide corner behavior handled manually.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/setjmp.S`
- **Purpose:** SPARC `setjmp/_setjmp/__sigsetjmp` save context with optional signal mask.
- **Important symbols/config:** `ST_FLUSH_WINDOWS`, pointer mangling (`PTR_MANGLE*`), stores `JB_PC/JB_SP/JB_FP`, tail-call `__sigjmp_save`.
- **Dependencies/integration:** Must pair exactly with `__longjmp.S` and jmpbuf offsets.
- **Risks/study notes:** PC/SP/FP mangling consistency is security-critical.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/sfp-machine.h`
- **Purpose:** SPARC soft-fp machine backend for `_Q_*`.
- **Important symbols/config:** word type sizes; mul/div “meat” macros; NaN policy (`_FP_CHOOSENAN`), custom frac add/sub asm, rounding mode extraction from FPU control word, exception bits + `FP_HANDLE_EXCEPTIONS`.
- **Dependencies/integration:** Central config for all quad software ops and exception simulation (`q_util.c`).
- **Risks/study notes:** Extremely sensitive macro layer; small edits can alter IEEE behavior globally.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/stackguard-macros.h`
- **Purpose:** Accessors for stack/pointer canaries from TLS-like area.
- **Important symbols/config:** load from `%g7+0x14` and `%g7+0x18`.
- **Dependencies/integration:** Used by stack protector / pointer guard internals.
- **Risks/study notes:** Offsets are ABI-fixed; mismatch breaks hardening.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/start.S`
- **Purpose:** Program entry `_start` for ELF32 SPARC.
- **Important symbols/config:** sets frame, extracts `argc/argv`, loads `main`, passes rtld finalizer in `%o5`, calls `__libc_start_main`, defines `__data_start`.
- **Dependencies/integration:** Hand-off from kernel/rtld into libc initialization.
- **Risks/study notes:** Stack offset constants must match SPARC calling/frame conventions exactly.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/stpcpy.S`
- **Purpose:** Optimized `__stpcpy` returning end pointer.
- **Important symbols/config:** word-at-a-time zero-byte detection; optional `EIGHTBIT_NOT_RARE` refinement.
- **Dependencies/integration:** aliasing to `stpcpy`, hidden defs for libc internal calls.
- **Risks/study notes:** Fast-test false positives are intentionally tolerated; byte finalization preserves correctness.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/strcat.S`
- **Purpose:** Optimized `strcat` (find end of dest then copy src).
- **Important symbols/config:** two-phase algorithm with alignment-aware word scanning and copying; optional `EIGHTBIT_NOT_RARE`.
- **Dependencies/integration:** libc exported `strcat`.
- **Risks/study notes:** Very branch-heavy unaligned paths; correctness depends on precise null-byte detection.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/strchr.S`
- **Purpose:** Implements `strchr` and `strrchr` in assembly.
- **Important symbols/config:** word-based detection for target or `'\0'`; separate logic for `c==0`; aliases `index/rindex`.
- **Dependencies/integration:** libc string search API.
- **Risks/study notes:** Dual-target detection (`match` or null) is subtle; alignment prologues duplicated across variants.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/strcmp.S`
- **Purpose:** Optimized string compare.
- **Important symbols/config:** aligned fast path + special misaligned-source path using `save` frame and shifted word merge.
- **Dependencies/integration:** libc `strcmp`.
- **Risks/study notes:** Misalignment handler is complex and risky; any wrong byte-order merge yields incorrect lexical ordering.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/strcpy.S`
- **Purpose:** Optimized `strcpy`.
- **Important symbols/config:** aligned and misaligned destination paths; word-at-a-time zero search; optional `EIGHTBIT_NOT_RARE`.
- **Dependencies/integration:** libc core string copy.
- **Risks/study notes:** Similar hazards as `stpcpy`/`strcat`; many duplicated micro-paths increase bug surface.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/strlen.S`
- **Purpose:** Optimized `strlen`.
- **Important symbols/config:** aligns pointer downward, masks leading bytes, word zero-byte detection with subtract/bitmask trick.
- **Dependencies/integration:** libc hot-path string length primitive.
- **Risks/study notes:** Initial masking for unaligned start is key; errors produce early/late length results.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/strrchr.c`
- **Purpose:** Stub note that `strrchr` is implemented in `strchr.S`.
- **Important symbols/config:** None.
- **Dependencies/integration:** Source organization only.
- **Risks/study notes:** Low.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/sub_n.S`
- **Purpose:** GMP `__mpn_sub_n` subtract equal-length limb vectors.
- **Important symbols/config:** mirrors `add_n` structure with multiple alignment variants and `subxcc` borrow chain.
- **Dependencies/integration:** Big-int subtraction primitive.
- **Risks/study notes:** Borrow save/restore and path symmetry are easy regression points.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/submul_1.S`
- **Purpose:** GMP `__mpn_submul_1`: subtract (vector × limb) from destination.
- **Important symbols/config:** reverse-offset loop; `umul` + `%y` + carry/borrow accumulation in `%o0`.
- **Dependencies/integration:** Multi-precision division/multiplication algorithms.
- **Risks/study notes:** Combined multiply-carry-subtract chain is compact but delicate.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/tst-audit.h`
- **Purpose:** SPARC32 test-time audit hook naming for PLT enter/exit tests.
- **Important symbols/config:** maps generic test names to `la_sparc32_*` types/functions.
- **Dependencies/integration:** Used by dynamic linker audit test suite.
- **Risks/study notes:** Test harness glue; ABI mismatch here breaks tests, not runtime behavior.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/udiv.S`
- **Purpose:** Legacy unsigned divide symbol `.udiv`.
- **Important symbols/config:** clears `%y`, performs `udiv`; `strong_alias(.udiv, __wrap_.udiv)`.
- **Dependencies/integration:** Tied to Makefile linker `--wrap=.udiv` workaround.
- **Risks/study notes:** Wrapper alias is central to avoiding unintended PLT indirection in libc/libgcc interaction.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/umul.S`
- **Purpose:** Legacy unsigned multiply symbol `.umul`.
- **Important symbols/config:** `umul` result low in `%o0`, high via `%y` returned in `%o1`.
- **Dependencies/integration:** Exported arithmetic ABI helper.
- **Risks/study notes:** Calling convention must remain stable for old consumers.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/urem.S`
- **Purpose:** Legacy unsigned remainder symbol `.urem`.
- **Important symbols/config:** quotient via `udiv`, product via `umul`, remainder by subtraction.
- **Dependencies/integration:** Part of `.div/.rem/.udiv/.urem` family.
- **Risks/study notes:** Assumes division semantics and no divide-by-zero handling in wrapper; callers must satisfy preconditions.

