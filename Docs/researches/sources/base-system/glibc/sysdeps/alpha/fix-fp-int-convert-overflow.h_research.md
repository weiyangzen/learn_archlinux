# Research: sources/base-system/glibc/sysdeps/alpha/fix-fp-int-convert-overflow.h

Source group: `group-002635-1823e162f096`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/alpha/Implies`
- **Purpose:** Declares inherited sysdeps for Alpha.
- **Key symbols/config:** `wordsize-64`, IEEE formats `ldbl-128`, `dbl-64`, `flt-32`.
- **Dependencies:** glibc sysdeps resolver.
- **Integration role:** Forces Alpha builds onto 64-bit ABI and IEEE FP layouts.
- **Risks/study notes:** Any mismatch with compiler/ABI FP assumptions would silently break math/ABI compatibility.

### `sources/base-system/glibc/sysdeps/alpha/Makefile`
- **Purpose:** Alpha-specific build rules/flags/routine selection by subdir.
- **Key symbols/config:** `sysdep_routines += ...`; `sysdep-CFLAGS += -mieee -mfp-rounding-mode=d`; special CFLAGS for rtld/math/profiling; soft-fp routing.
- **Dependencies:** GCC Alpha flags, glibc subdir build system, soft-fp sources.
- **Integration role:** Central switchboard deciding which Alpha assembly/C helpers are built and with what FP semantics.
- **Risks/study notes:** FP exception/rounding flags are correctness-critical; rtld `-mbuild-constants` constraint is loader-startup-critical.

### `sources/base-system/glibc/sysdeps/alpha/Subdirs`
- **Purpose:** Adds Alpha subdirectory builds.
- **Key symbols/config:** `soft-fp`.
- **Dependencies:** glibc recursive make.
- **Integration role:** Ensures software FP emulation objects are included for Alpha.
- **Risks/study notes:** Missing subdir would cause unresolved `_Ots*`/soft-fp paths.

### `sources/base-system/glibc/sysdeps/alpha/Versions`
- **Purpose:** Version-script symbol exports for Alpha.
- **Key symbols/config:** `GLIBC_2.0` divide/remainder helpers; `GLIBC_2.3.4` `_Ots*`; libm `__atan2`; `GLIBC_2.18` `__sqrt*_finite`.
- **Dependencies:** linker symbol versioning.
- **Integration role:** Preserves ABI compatibility across glibc releases.
- **Risks/study notes:** Version node mistakes cause runtime link failures or wrong ABI symbol binding.

### `sources/base-system/glibc/sysdeps/alpha/__longjmp.S`
- **Purpose:** Alpha implementation of `__longjmp`.
- **Key symbols/config:** Restores `s0-s5`, `ra/fp/sp`, `f2-f9`; `PTR_DEMANGLE`; `cmoveq v0,1`.
- **Dependencies:** `jmpbuf-offsets.h`, pointer guard macros.
- **Integration role:** Non-local control transfer + stack/callee-saved restoration.
- **Risks/study notes:** Offset or mangling mismatch is catastrophic (control-flow corruption).

### `sources/base-system/glibc/sysdeps/alpha/_mcount.S`
- **Purpose:** Profiling trampoline saving full volatile context before calling `__mcount`.
- **Key symbols/config:** `_mcount` leaf, preserves args/caller-saved regs/FP state expectations, weak alias `mcount`.
- **Dependencies:** gmon profiling path.
- **Integration role:** Supports `-pg`/gprof-compatible function-call accounting.
- **Risks/study notes:** Very ABI-sensitive; incorrect save/restore breaks arbitrary functions.

### `sources/base-system/glibc/sysdeps/alpha/add_n.S`
- **Purpose:** GMP-style `__mpn_add_n` limb-wise addition.
- **Key symbols/config:** 4-limb unrolled loops, carry propagation via `cmpult`, returns final carry in `$0`.
- **Dependencies:** mpn internal calling conventions.
- **Integration role:** Big-int backend primitive used by libc math/multiprecision internals.
- **Risks/study notes:** Carry logic and loop bounds are correctness-critical.

### `sources/base-system/glibc/sysdeps/alpha/addmul_1.S`
- **Purpose:** `__mpn_addmul_1`: multiply limb vector by single limb and add into destination.
- **Key symbols/config:** `mulq`/`umulh`, combined carry chain.
- **Dependencies:** mpn ABI.
- **Integration role:** Core building block for long multiplication.
- **Risks/study notes:** Carry accumulation bugs are subtle and data-dependent.

### `sources/base-system/glibc/sysdeps/alpha/atomic-machine.h`
- **Purpose:** Alpha atomic barrier definition.
- **Key symbols/config:** `atomic_write_barrier()` emits `wmb`.
- **Dependencies:** inline asm; memory model usage by generic atomics.
- **Integration role:** Enforces write ordering where required.
- **Risks/study notes:** Minimal header; assumes other atomic ops come from generic layers.

### `sources/base-system/glibc/sysdeps/alpha/bsd-_setjmp.S`
- **Purpose:** BSD alias note.
- **Key symbols/config:** Comment redirects `_setjmp` to `setjmp.S`.
- **Dependencies:** none beyond build inclusion.
- **Integration role:** Documents source location split.
- **Risks/study notes:** No logic here.

### `sources/base-system/glibc/sysdeps/alpha/bsd-setjmp.S`
- **Purpose:** BSD alias note.
- **Key symbols/config:** Comment redirects `setjmp` to `setjmp.S`.
- **Dependencies:** none.
- **Integration role:** Documentation shim.
- **Risks/study notes:** No code path.

### `sources/base-system/glibc/sysdeps/alpha/configure`
- **Purpose:** Generated configure fragment for Alpha.
- **Key symbols/config:** Defines `PIE_UNSUPPORTED` due to old binutils issue.
- **Dependencies:** autoconf output.
- **Integration role:** Disables PIE in affected Alpha toolchains.
- **Risks/study notes:** Toolchain-dependent behavior gate.

### `sources/base-system/glibc/sysdeps/alpha/configure.ac`
- **Purpose:** Source autoconf fragment (human-edited).
- **Key symbols/config:** `AC_DEFINE(PIE_UNSUPPORTED)`.
- **Dependencies:** top-level autoconf process.
- **Integration role:** Same as generated `configure`.
- **Risks/study notes:** Keep synchronized with bug status/toolchain minimums.

### `sources/base-system/glibc/sysdeps/alpha/crti.S`
- **Purpose:** Prologues for `.init`/`.fini` sections (`_init`, `_fini`).
- **Key symbols/config:** GP save/restore discipline; optional weak `__gmon_start__`.
- **Dependencies:** linker DT_INIT/DT_FINI semantics, `crtn.S` epilogues.
- **Integration role:** Startup/teardown hooks with Alpha GP correctness across merged init/fini fragments.
- **Risks/study notes:** GP handling here is essential for linker relaxation correctness.

### `sources/base-system/glibc/sysdeps/alpha/crtn.S`
- **Purpose:** Epilogues matching `crti.S` prologues.
- **Key symbols/config:** restore `$26/$29`, pop stack, `ret` in `.init`/`.fini`.
- **Dependencies:** paired use with `crti.o`.
- **Integration role:** Closes generated init/fini functions.
- **Risks/study notes:** Small but loader/linker critical.

### `sources/base-system/glibc/sysdeps/alpha/div.S`
- **Purpose:** C ABI `div` (32-bit quotient/remainder struct) via FP-assisted divide.
- **Key symbols/config:** uses `div_libc.h` macros; division by zero trap path `PAL_gentrap`.
- **Dependencies:** FPCR handling, Alpha PAL/asm trap defs.
- **Integration role:** Public libc `div` implementation.
- **Risks/study notes:** FP conversion path and exception restoration must be exact.

### `sources/base-system/glibc/sysdeps/alpha/div_libc.h`
- **Purpose:** Shared macro infrastructure for Alpha software divide/remainder routines.
- **Key symbols/config:** special register ABI (`X=t10`, `Y=t11`, `RV=t12`), `CALL_MCOUNT`, `DO_DIVBYZERO`, `_ITOFT/_FTOIT` portability macros, `FRAME=64`.
- **Dependencies:** `sysdep.h`, PAL trap headers, profiling support.
- **Integration role:** Unifies behavior across `div*`/`rem*` assembly variants.
- **Risks/study notes:** Macro changes ripple across many routines; branch range/linkonce logic for div-by-zero is subtle.

### `sources/base-system/glibc/sysdeps/alpha/divl.S`
- **Purpose:** non-C-ABI helper `__divl` (32-bit signed divide).
- **Key symbols/config:** FP path + `EXTEND` macro for sign/zero extension; `DO_DIVBYZERO`.
- **Dependencies:** `div_libc.h`.
- **Integration role:** low-level helper used by compiler/libgcc-style integer division calls.
- **Risks/study notes:** Assumes FP path exactness for 32-bit inputs except zero divisor.

### `sources/base-system/glibc/sysdeps/alpha/divlu.S`
- **Purpose:** unsigned 32-bit divide variant.
- **Key symbols/config:** `#define UNSIGNED`, `EXTEND` with `zapnot`, include `divl.S`.
- **Dependencies:** templated inclusion.
- **Integration role:** reuses signed implementation body with unsigned preprocessing.
- **Risks/study notes:** Template coupling means upstream `divl.S` edits affect both signed/unsigned.

### `sources/base-system/glibc/sysdeps/alpha/divq.S`
- **Purpose:** non-C-ABI `__divq` (64-bit signed divide) with FP estimate + integer fixup.
- **Key symbols/config:** exact fast path for |X|<2^53; signed normalization/fixup loops (`$q_high/$q_low`).
- **Dependencies:** `div_libc.h`, FPCR quirks.
- **Integration role:** main 64-bit division helper for Alpha runtime/compiler needs.
- **Risks/study notes:** Most complex arithmetic path; sign-fix and correction loops are high-risk for corner cases.

### `sources/base-system/glibc/sysdeps/alpha/divqu.S`
- **Purpose:** non-C-ABI `__divqu` (64-bit unsigned divide) with FP estimate/fixup.
- **Key symbols/config:** special handling when `X`/`Y` have sign bit set due to signed FP conversion artifact.
- **Dependencies:** `div_libc.h`.
- **Integration role:** unsigned companion to `__divq`.
- **Risks/study notes:** Correctness hinges on negative-as-unsigned remediation branches (`$x_is_neg`, `$y_is_neg`).

### `sources/base-system/glibc/sysdeps/alpha/dl-dtprocnum.h`
- **Purpose:** architecture-specific dynamic tag count.
- **Key symbols/config:** `DT_THISPROCNUM DT_ALPHA_NUM`.
- **Dependencies:** ELF Alpha tag definitions.
- **Integration role:** informs dynamic linker data structure sizing/indexing.
- **Risks/study notes:** Incorrect value corrupts `l_info` indexing.

### `sources/base-system/glibc/sysdeps/alpha/dl-machine.h`
- **Purpose:** Alpha dynamic linker machine backend (startup, relocations, PLT setup/fixup).
- **Key symbols/config:** `elf_machine_*` helpers, `RTLD_START` asm, secure/non-secure PLT handling, RELA processors, TLS reloc support.
- **Dependencies:** linker internals (`link_map`, relocation resolver, TLS machinery), Alpha reloc types.
- **Integration role:** Core ld.so architecture port.
- **Risks/study notes:** Extremely high-impact; includes self-relocation constraints, unaligned relocation via `memcpy`, and runtime PLT code patching with ordering barriers.

### `sources/base-system/glibc/sysdeps/alpha/dl-trampoline.S`
- **Purpose:** PLT runtime resolver/profile trampolines for old/new Alpha PLT formats.
- **Key symbols/config:** `_dl_runtime_resolve_{new,old}`, `_dl_runtime_profile_{new,old}`, full register save/restore conventions.
- **Dependencies:** `_dl_fixup`, `_dl_profile_fixup`, `_dl_audit_pltexit`, `memcpy`.
- **Integration role:** Lazy binding and auditing dispatch glue.
- **Risks/study notes:** ABI/save-set correctness is critical; old/new PLT path divergence is easy to regress.

### `sources/base-system/glibc/sysdeps/alpha/e_sqrtl.c`
- **Purpose:** software-emulated `__ieee754_sqrtl` for long double.
- **Key symbols/config:** soft-fp macros `FP_SQRT_Q`; compat symbol `__sqrtl_finite@GLIBC_2.18`.
- **Dependencies:** `soft-fp.h`, `quad.h`, shlib compat.
- **Integration role:** libm long double sqrt on Alpha/soft-fp path.
- **Risks/study notes:** Symbol compatibility note indicates historical versioning pitfall.

### `sources/base-system/glibc/sysdeps/alpha/elf-initfini.h`
- **Purpose:** enables DT_INIT/DT_FINI support flag.
- **Key symbols/config:** `#define ELF_INITFINI 1`.
- **Dependencies:** dynamic loader generic logic.
- **Integration role:** confirms classic init/fini model active for Alpha.
- **Risks/study notes:** Small config but affects startup sequencing paths.

### `sources/base-system/glibc/sysdeps/alpha/fix-fp-int-convert-overflow.h`
- **Purpose:** declares Alpha needs for FP->integer overflow fixups.
- **Key symbols/config:** `FIX_*_CONVERT_OVERFLOW` macros all set to 1.
- **Dependencies:** generic conversion code gating by these macros.
- **Integration role:** enforces corrected behavior for `long`/`long long` conversions.
- **Risks/study notes:** Newer (2025+) compatibility hardening; should be tracked with tests.

### `sources/base-system/glibc/sysdeps/alpha/gccframe.h`
- **Purpose:** unwind/frame metadata tuning for Alpha.
- **Key symbols/config:** `FIRST_PSEUDO_REGISTER 64`.
- **Dependencies:** generic `gccframe.h`.
- **Integration role:** aligns unwinder expectations with Alpha register file.
- **Risks/study notes:** Wrong register count breaks stack unwinding/debugging.

### `sources/base-system/glibc/sysdeps/alpha/gmp-arch.h`
- **Purpose:** Alpha GMP/mpn integration overrides.
- **Key symbols/config:** `__udiv_qrnnd` binding; `udiv_qrnnd_alpha`; `UDIV_NEEDS_NORMALIZATION 0`.
- **Dependencies:** mpn headers/generic `gmp-arch.h`.
- **Integration role:** plugs Alpha fast divide primitive into generic multiprecision code.
- **Risks/study notes:** Assumes denominator normalization unnecessary for this helper.

### `sources/base-system/glibc/sysdeps/alpha/hp-timing.h`
- **Purpose:** high-precision timing for Alpha rtld profiling.
- **Key symbols/config:** uses `rpcc` (32-bit virtual cycle count), only inline in `rtld`.
- **Dependencies:** `hp-timing-common.h` / generic fallback.
- **Integration role:** low-overhead timing instrumentation in loader.
- **Risks/study notes:** 4-second counter range limits applicability; intentionally scoped.

### `sources/base-system/glibc/sysdeps/alpha/jmpbuf-offsets.h`
- **Purpose:** layout constants for `__jmp_buf`.
- **Key symbols/config:** `JB_S0..JB_F9` indices.
- **Dependencies:** setjmp/longjmp asm and unwind helpers.
- **Integration role:** single source of truth for saved register ordering.
- **Risks/study notes:** Any drift vs actual buffer layout corrupts control transfer.

### `sources/base-system/glibc/sysdeps/alpha/jmpbuf-unwind.h`
- **Purpose:** unwind helpers/macros for longjmp frame tests.
- **Key symbols/config:** `_JMPBUF_UNWINDS*`, `_jmpbuf_sp` with `PTR_DEMANGLE`, `__libc_unwind_longjmp`.
- **Dependencies:** setjmp headers, `_Unwind_GetCFA`, pointer guard.
- **Integration role:** exception/unwind logic integration with longjmp semantics.
- **Risks/study notes:** pointer mangling/demangling consistency is security + correctness sensitive.

### `sources/base-system/glibc/sysdeps/alpha/ldiv.S`
- **Purpose:** C ABI `ldiv`/`lldiv`/`imaxdiv` implementation via FP estimate + fixup.
- **Key symbols/config:** aliasing to `lldiv`,`imaxdiv`; signed correction logic.
- **Dependencies:** `div_libc.h`, PAL trap path.
- **Integration role:** public 64-bit quotient/remainder struct function.
- **Risks/study notes:** Shares complexity profile with `divq/remq`; overflow/div-by-zero behavior must match ISO C/ABI.

### `sources/base-system/glibc/sysdeps/alpha/ldsodefs.h`
- **Purpose:** Alpha additions to dynamic linker auditing callback signatures.
- **Key symbols/config:** `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS` for `alpha_gnu_*`.
- **Dependencies:** `elf.h`, `La_alpha_regs/retval`.
- **Integration role:** wires architecture-specific audit hooks into generic `ldsodefs`.
- **Risks/study notes:** Signature mismatch would break rtld auditing ABI.

### `sources/base-system/glibc/sysdeps/alpha/libc-tls.c`
- **Purpose:** Alpha-specific `__tls_get_addr` for static-link-capable path.
- **Key symbols/config:** returns `THREAD_DTV()[1].pointer.val + ti_offset`.
- **Dependencies:** `csu/libc-tls.c`, `dl-tls.h`.
- **Integration role:** TLS model simplification on Alpha (module fixed to 1 in static case).
- **Risks/study notes:** Assumes linker/module layout invariant; wrong assumptions break TLS access.

### `sources/base-system/glibc/sysdeps/alpha/lldiv.S`
- **Purpose:** stub doc that `lldiv` equals `ldiv`.
- **Key symbols/config:** comment only.
- **Dependencies:** alias actually in `ldiv.S`.
- **Integration role:** source-map clarity.
- **Risks/study notes:** none.

### `sources/base-system/glibc/sysdeps/alpha/local-soft-fp.h`
- **Purpose:** helper macros for Alpha Ots calling convention with quad values split in regs.
- **Key symbols/config:** `AXP_UNPACK_*`, `AXP_PACK_*`, `AXP_RETURN_Q`.
- **Dependencies:** `soft-fp.h`, `quad.h`.
- **Integration role:** shared bridge for `_Ots*` software FP functions.
- **Risks/study notes:** `AXP_RETURN_Q` uses volatile asm liveness hack; compiler interaction is fragile.

### `sources/base-system/glibc/sysdeps/alpha/lshift.S`
- **Purpose:** `__mpn_lshift` limb left-shift.
- **Key symbols/config:** reverse-end traversal, 4-limb unrolling, returns carry-out bits.
- **Dependencies:** mpn ABI.
- **Integration role:** core big-int shift primitive.
- **Risks/study notes:** End-pointer arithmetic is subtle; off-by-one errors likely if modified.

### `sources/base-system/glibc/sysdeps/alpha/machine-gmon.h`
- **Purpose:** gmon machine macros/declarations.
- **Key symbols/config:** `_MCOUNT_DECL`; `MCOUNT` empty (assembly stub used).
- **Dependencies:** `_mcount.S`.
- **Integration role:** tells generic profiling code how Alpha invokes `__mcount`.
- **Risks/study notes:** comments clarify unusual PC sourcing.

### `sources/base-system/glibc/sysdeps/alpha/math-use-builtins-ffs.h`
- **Purpose:** config toggling use of compiler `ffs` builtins.
- **Key symbols/config:** enabled only under `__alpha_cix__`.
- **Dependencies:** compiler target feature macros.
- **Integration role:** feature-conditional optimization hooks.
- **Risks/study notes:** fallback paths must remain tested for non-CIX CPUs.

### `sources/base-system/glibc/sysdeps/alpha/memchr.c`
- **Purpose:** optimized Alpha `memchr`.
- **Key symbols/config:** `cmpbge`-based byte match masks, prefetch/cacheline loops, optional CIX cttz path.
- **Dependencies:** Alpha builtins (`__builtin_alpha_cmpbge`, optional `cttz`), string ABI.
- **Integration role:** high-performance bounded byte search.
- **Risks/study notes:** Complex masking/alignment logic; performance-oriented prefetch loops need careful boundary safety (page-crossing concerns handled explicitly).

### `sources/base-system/glibc/sysdeps/alpha/memset.S`
- **Purpose:** optimized Alpha `memset`.
- **Key symbols/config:** aligned quadword writes, masked head/tail, EV4/EV5 scheduling.
- **Dependencies:** Alpha unaligned load/store instructions and masks.
- **Integration role:** core libc memory fill routine.
- **Risks/study notes:** Head/tail merge logic must preserve surrounding bytes exactly.

### `sources/base-system/glibc/sysdeps/alpha/mul_1.S`
- **Purpose:** `__mpn_mul_1` single-limb multiplication over vector.
- **Key symbols/config:** `mulq`/`umulh` carry chain.
- **Dependencies:** mpn internals.
- **Integration role:** big-int multiplication primitive.
- **Risks/study notes:** Tight carry sequencing; easy to break with rescheduling.

### `sources/base-system/glibc/sysdeps/alpha/nscd-types.h`
- **Purpose:** NSCD type specialization.
- **Key symbols/config:** `typedef int64_t nscd_ssize_t`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** ABI-consistent size type for nscd protocol/data.
- **Risks/study notes:** Must match daemon/client expectations.

### `sources/base-system/glibc/sysdeps/alpha/ots_add.c`
- **Purpose:** `_OtsAddX` software quad add.
- **Key symbols/config:** semiraw unpack/pack; dynamic rounding init; exception propagation.
- **Dependencies:** `local-soft-fp.h`.
- **Integration role:** emulates Alpha OTS FP helper symbol.
- **Risks/study notes:** calling convention and exception handling are key compatibility points.

### `sources/base-system/glibc/sysdeps/alpha/ots_cmp.c`
- **Purpose:** `_OtsEqlX`/`_OtsNeqX` software quad equality operations.
- **Key symbols/config:** custom NaN/signaling behavior; returns `-1` on unordered.
- **Dependencies:** soft-fp raw field macros.
- **Integration role:** OTS compare semantics for equality ops.
- **Risks/study notes:** NaN/SNaN behavior is spec-sensitive and easy to regress.

### `sources/base-system/glibc/sysdeps/alpha/ots_cmpe.c`
- **Purpose:** ordered compare variants (`Lss/Leq/Gtr/Geq`) for OTS.
- **Key symbols/config:** `FP_CMP_Q`; unordered mapped to `-1`.
- **Dependencies:** `local-soft-fp.h`.
- **Integration role:** supports legacy Alpha FP comparison ABI.
- **Risks/study notes:** return convention (`-1` unordered) must match callers.

### `sources/base-system/glibc/sysdeps/alpha/ots_cvtqux.c`
- **Purpose:** unsigned int -> quad conversion helper.
- **Key symbols/config:** `_OtsCvtQUX`, forced round-toward-zero macro.
- **Dependencies:** soft-fp conversion macros.
- **Integration role:** linkage-required OTS conversion symbol.
- **Risks/study notes:** comment says “should never be used” operationally; still ABI-visible.

### `sources/base-system/glibc/sysdeps/alpha/ots_cvtqx.c`
- **Purpose:** signed int -> quad conversion helper.
- **Key symbols/config:** `_OtsCvtQX`, raw pack.
- **Dependencies:** soft-fp.
- **Integration role:** OTS conversion ABI completion.
- **Risks/study notes:** Same “linkage-required” caveat as above.

### `sources/base-system/glibc/sysdeps/alpha/ots_cvttx.c`
- **Purpose:** double -> quad extension conversion.
- **Key symbols/config:** `_OtsConvertFloatTX`, `FP_EXTEND` width conditional.
- **Dependencies:** `double.h`, soft-fp word-size config.
- **Integration role:** OTS FP format widening helper.
- **Risks/study notes:** conditional path on `_FP_W_TYPE_SIZE` is portability-sensitive.

### `sources/base-system/glibc/sysdeps/alpha/ots_cvtxq.c`
- **Purpose:** quad -> integer conversion helper.
- **Key symbols/config:** `_OtsCvtXQ`; `_round` bit3 toggles overflow detection mode via `s`.
- **Dependencies:** soft-fp `FP_TO_INT_Q`.
- **Integration role:** OTS conversion with dynamic rounding semantics.
- **Risks/study notes:** encoding of `_round` flags is implicit contract with callers.

### `sources/base-system/glibc/sysdeps/alpha/ots_cvtxt.c`
- **Purpose:** quad -> double truncation conversion.
- **Key symbols/config:** `_OtsConvertFloatXT`; semiraw unpack/pack; width-conditional `FP_TRUNC`.
- **Dependencies:** `double.h`, soft-fp.
- **Integration role:** OTS narrowing conversion helper.
- **Risks/study notes:** rounding/exception behavior must match hardware expectations.

### `sources/base-system/glibc/sysdeps/alpha/ots_div.c`
- **Purpose:** `_OtsDivX` software quad division.
- **Key symbols/config:** canonical unpack/pack, dynamic rounding, exception raise.
- **Dependencies:** soft-fp macros.
- **Integration role:** fallback/ABI compatibility for software-emulated division.
- **Risks/study notes:** divide-by-zero/NaN behavior inherited from soft-fp; needs conformance tests.

### `sources/base-system/glibc/sysdeps/alpha/ots_mul.c`
- **Purpose:** `_OtsMulX` software quad multiply.
- **Key symbols/config:** canonical path with `FP_MUL_Q`.
- **Dependencies:** `local-soft-fp.h`.
- **Integration role:** OTS arithmetic symbol.
- **Risks/study notes:** same calling-convention return hack considerations.

### `sources/base-system/glibc/sysdeps/alpha/ots_nintxq.c`
- **Purpose:** nearest-integer conversion (`_OtsNintXQ`) with Fortran-like semantics.
- **Key symbols/config:** builds signed `0.5`, adds then truncates; optional invalid exception handling.
- **Dependencies:** soft-fp internals/fracs.
- **Integration role:** language-runtime compatibility helper.
- **Risks/study notes:** hand-rolled rounding logic is subtle; exceptions intentionally filtered.

### `sources/base-system/glibc/sysdeps/alpha/ots_sub.c`
- **Purpose:** `_OtsSubX` software quad subtraction.
- **Key symbols/config:** semiraw unpack/pack, dynamic rounding.
- **Dependencies:** `local-soft-fp.h`.
- **Integration role:** OTS arithmetic symbol.
- **Risks/study notes:** semiraw path differs from add/div/mul canonical choices; likely ABI-driven.

### `sources/base-system/glibc/sysdeps/alpha/preconfigure`
- **Purpose:** sysdeps machine normalization before configure.
- **Key symbols/config:** maps `alpha*` to `base_machine=alpha`, `machine=alpha/$machine`.
- **Dependencies:** glibc configure framework.
- **Integration role:** selects proper sysdeps hierarchy.
- **Risks/study notes:** essential for selecting this directory on Alpha variants.

### `sources/base-system/glibc/sysdeps/alpha/rawmemchr.S`
- **Purpose:** `__rawmemchr` (unbounded search for byte).
- **Key symbols/config:** replicated-byte compare + loop + bitmask-to-index decode.
- **Dependencies:** Alpha compare-byte instruction behavior (`cmpbge`).
- **Integration role:** performance primitive used by higher string routines.
- **Risks/study notes:** unbounded semantics assume terminator exists; caller contract critical.

### `sources/base-system/glibc/sysdeps/alpha/reml.S`
- **Purpose:** non-C-ABI `__reml` (32-bit signed remainder).
- **Key symbols/config:** divide via FP then `X - q*Y`; `DO_DIVBYZERO`.
- **Dependencies:** `div_libc.h`.
- **Integration role:** compiler/runtime integer remainder helper.
- **Risks/study notes:** relies on exactness of 32-bit quotient conversion.

### `sources/base-system/glibc/sysdeps/alpha/remlu.S`
- **Purpose:** unsigned 32-bit remainder specialization.
- **Key symbols/config:** template include from `reml.S` with `EXTEND`.
- **Dependencies:** preprocessing templating.
- **Integration role:** unsigned companion symbol.
- **Risks/study notes:** shared-body coupling with signed variant.

### `sources/base-system/glibc/sysdeps/alpha/remq.S`
- **Purpose:** non-C-ABI `__remq` (64-bit signed remainder) with FP estimate/fixup.
- **Key symbols/config:** same correction loops/sign handling pattern as `divq`, but returns remainder.
- **Dependencies:** `div_libc.h`.
- **Integration role:** 64-bit remainder runtime helper.
- **Risks/study notes:** sign semantics for remainder are tricky; fix-sign sections are high-risk.

### `sources/base-system/glibc/sysdeps/alpha/remqu.S`
- **Purpose:** non-C-ABI `__remqu` (64-bit unsigned remainder) with fast-path for power-of-two divisors.
- **Key symbols/config:** `$powerof2` optimization, FP estimate branches for large/sign-bit operands.
- **Dependencies:** `div_libc.h`.
- **Integration role:** unsigned remainder helper.
- **Risks/study notes:** multiple special paths (`powerof2`, `x_is_neg`, `y_is_neg`) make maintenance error-prone.

### `sources/base-system/glibc/sysdeps/alpha/rshift.S`
- **Purpose:** `__mpn_rshift` limb right-shift.
- **Key symbols/config:** 4-limb unrolling, returns shifted-out bits.
- **Dependencies:** mpn ABI.
- **Integration role:** big-int shift primitive.
- **Risks/study notes:** pointer progression and final store location are easy places for off-by-one bugs.

### `sources/base-system/glibc/sysdeps/alpha/setjmp.S`
- **Purpose:** `__sigsetjmp`, `_setjmp`, `setjmp` implementation.
- **Key symbols/config:** stores callee-saved GPR/FPRs + mangled `ra/sp/fp`; conditional mask save via `__sigjmp_save`.
- **Dependencies:** pointer guard macros, `jmpbuf-offsets.h`.
- **Integration role:** core non-local-jump state capture for libc and rtld.
- **Risks/study notes:** PIC/non-PIC and rtld special cases must stay aligned with longjmp/unwind.

### `sources/base-system/glibc/sysdeps/alpha/sfp-machine.h`
- **Purpose:** Alpha soft-fp machine definitions (word sizes, NaN policy, rounding/exceptions).
- **Key symbols/config:** `_FP_W_TYPE_SIZE=64`; NaN choice prefers second operand; `FP_INIT_ROUNDMODE` from FPCR when `_round==4`; exception mapping to `fenv`.
- **Dependencies:** `fenv_libc.h`, soft-fp core macros.
- **Integration role:** defines arithmetic semantics for all Alpha software FP paths.
- **Risks/study notes:** semantic-defining header; tiny changes alter IEEE behavior globally.

### `sources/base-system/glibc/sysdeps/alpha/sotruss-lib.c`
- **Purpose:** Alpha implementations of sotruss/audit callbacks.
- **Key symbols/config:** `la_alpha_gnu_pltenter/pltexit`; `print_enter/print_exit`; `framesizep=0`.
- **Dependencies:** `elf/sotruss-lib.c`, audit ABI structs.
- **Integration role:** enables function-call tracing for dynamic linking on Alpha.
- **Risks/study notes:** primarily tooling; callback ABI must match rtld expectations.

### `sources/base-system/glibc/sysdeps/alpha/stackinfo.h`
- **Purpose:** stack architecture metadata.
- **Key symbols/config:** `_STACK_GROWS_DOWN 1`; default stack perms include `PROT_EXEC`.
- **Dependencies:** ELF/protection macros.
- **Integration role:** influences pthread/startup/guard logic defaults.
- **Risks/study notes:** executable-stack default is security-relevant unless overridden by `PT_GNU_STACK`.

### `sources/base-system/glibc/sysdeps/alpha/start.S`
- **Purpose:** program entry `_start` for Alpha ELF executables.
- **Key symbols/config:** sets GP, loads `main`, `argc/argv`, passes rtld fini hook, calls `__libc_start_main`.
- **Dependencies:** C runtime startup contract.
- **Integration role:** first userspace instruction path for static/non-rtld startup.
- **Risks/study notes:** register/stack argument layout must exactly match ABI.

### `sources/base-system/glibc/sysdeps/alpha/stpcpy.S`
- **Purpose:** `__stpcpy` wrapper over internal `__stxcpy`.
- **Key symbols/config:** decodes `t8` bitmask from `__stxcpy` to compute end-pointer return.
- **Dependencies:** `__stxcpy` internal calling convention.
- **Integration role:** public `stpcpy` API built on shared optimized copier.
- **Risks/study notes:** tightly coupled to private outputs (`t8`, adjusted `a0`) of helper.

### `sources/base-system/glibc/sysdeps/alpha/stpncpy.S`
- **Purpose:** `__stpncpy` wrapper + tail zero-fill logic.
- **Key symbols/config:** calls `__stxncpy`; computes terminator pointer; handles remaining full/partial words.
- **Dependencies:** `__stxncpy` private outputs (`t0/t8/t10/a2` etc.).
- **Integration role:** public bounded copy returning end pointer.
- **Risks/study notes:** complex post-copy zeroing and pointer return rules are easy to mismatch with spec.

### `sources/base-system/glibc/sysdeps/alpha/strcat.S`
- **Purpose:** `strcat` optimized as `strlen(dst)` + `__stxcpy(src)`.
- **Key symbols/config:** manual null-byte search via `cmpbge`; jumps to `__stxcpy`.
- **Dependencies:** internal copier helper.
- **Integration role:** append string primitive.
- **Risks/study notes:** reads destination until null; relies on valid C string input contract.

### `sources/base-system/glibc/sysdeps/alpha/strchr.S`
- **Purpose:** optimized `strchr`.
- **Key symbols/config:** combined zero-byte and target-byte detection masks.
- **Dependencies:** Alpha byte-compare idioms.
- **Integration role:** key string-search primitive.
- **Risks/study notes:** correctness depends on masking garbage bytes in first unaligned word.

### `sources/base-system/glibc/sysdeps/alpha/strcmp.S`
- **Purpose:** optimized `strcmp` handling aligned and unaligned strings.
- **Key symbols/config:** path split for co-alignment; word-wise compare; EOS masking then byte-order compare result `{-1,1,0}`.
- **Dependencies:** bitmask operations and unaligned extraction helpers.
- **Integration role:** core lexical compare primitive.
- **Risks/study notes:** unaligned path is intricate, specifically around avoiding over-read/SEGV.

### `sources/base-system/glibc/sysdeps/alpha/strcpy.S`
- **Purpose:** `strcpy` thin wrapper around `__stxcpy`.
- **Key symbols/config:** preserves return value in `v0`, tail-jumps helper.
- **Dependencies:** `__stxcpy`.
- **Integration role:** public API reuse of tuned internal core.
- **Risks/study notes:** helper ABI coupling.

### `sources/base-system/glibc/sysdeps/alpha/string-fza.h`
- **Purpose:** Alpha-specific “find zero/equal bytes” exact-mask helpers for generic string framework.
- **Key symbols/config:** `find_zero_all/find_eq_all/...` using `__builtin_alpha_cmpbge`; `find_t=op_t`.
- **Dependencies:** new string framework headers (`string-optype.h`, etc.).
- **Integration role:** backend primitives for modern generic string algorithms.
- **Risks/study notes:** comment notes mask-shape mismatch vs byte masks; impacts portability assumptions.

### `sources/base-system/glibc/sysdeps/alpha/string-fzb.h`
- **Purpose:** boolean “has zero/equal” helpers.
- **Key symbols/config:** `has_zero`, `has_eq`, `has_zero_eq`.
- **Dependencies:** `__builtin_alpha_cmpbge`.
- **Integration role:** low-level predicates in string routines.
- **Risks/study notes:** intentionally boolean-only due to Alpha mask encoding quirks.

### `sources/base-system/glibc/sysdeps/alpha/string-fzi.h`
- **Purpose:** index extraction helpers from Alpha compare masks.
- **Key symbols/config:** `index_first`, `index_last`; CIX builtin fast paths else bit-search fallback.
- **Dependencies:** `string-fza.h`.
- **Integration role:** converts mask results to byte indices for string functions.
- **Risks/study notes:** only low 8 bits assumed meaningful; callers must uphold this.

### `sources/base-system/glibc/sysdeps/alpha/string-shift.h`
- **Purpose:** helpers to shift/mask find-bitmasks for unaligned loads.
- **Key symbols/config:** `shift_find`, `shift_find_last`.
- **Dependencies:** `string-fza.h`.
- **Integration role:** adaptation layer for alignment in generic string algorithms.
- **Risks/study notes:** arithmetic uses `% sizeof(op_t)`; must stay consistent with find-mask layout.

### `sources/base-system/glibc/sysdeps/alpha/strlen.S`
- **Purpose:** optimized `strlen`.
- **Key symbols/config:** aligned quadword scan with `cmpbge`, then bitmask binary-search index.
- **Dependencies:** Alpha compare-byte idiom.
- **Integration role:** foundational string length routine.
- **Risks/study notes:** assumes readable memory until terminator; performance-sensitive assembly scheduling.

### `sources/base-system/glibc/sysdeps/alpha/strncat.S`
- **Purpose:** `strncat` implementation (`find end` + `__stxncpy` + forced NUL).
- **Key symbols/config:** handles zero count early; post-copy NUL insertion depending remaining bytes.
- **Dependencies:** `__stxncpy`.
- **Integration role:** bounded append API.
- **Risks/study notes:** null-termination post-processing is subtle and must follow C semantics exactly.

### `sources/base-system/glibc/sysdeps/alpha/strncpy.S`
- **Purpose:** `strncpy` wrapper + zero-fill.
- **Key symbols/config:** uses `__stxncpy`, then clears trailing range in word chunks.
- **Dependencies:** internal helper outputs.
- **Integration role:** bounded copy API.
- **Risks/study notes:** semantics differ from `stpncpy`; zero-fill branch logic is dense.

### `sources/base-system/glibc/sysdeps/alpha/strrchr.S`
- **Purpose:** optimized `strrchr`.
- **Key symbols/config:** tracks last match mask/address while scanning to terminator.
- **Dependencies:** Alpha byte-mask compare idiom.
- **Integration role:** reverse character search primitive.
- **Risks/study notes:** must correctly ignore bytes after EOS in final word.

### `sources/base-system/glibc/sysdeps/alpha/stxcpy.S`
- **Purpose:** internal high-performance unbounded string copy core for `strcpy/stpcpy/strcat`.
- **Key symbols/config:** custom calling convention (`t9` return addr), outputs `t8`+`a0`; aligned/unaligned code with careful no-overread strategy.
- **Dependencies:** wrappers expecting private ABI.
- **Integration role:** shared engine reducing duplication in public APIs.
- **Risks/study notes:** most fragile string internals due to bespoke ABI and SEGV-avoidance logic.

### `sources/base-system/glibc/sysdeps/alpha/stxncpy.S`
- **Purpose:** internal bounded string copy core for `strncpy/stpncpy/strncat`.
- **Key symbols/config:** private outputs (`t0,t8,t10,a0,a2`), end-of-count mask integration with EOS detection.
- **Dependencies:** wrapper functions relying on these internals.
- **Integration role:** shared bounded copy engine.
- **Risks/study notes:** very complex control flow for count+EOS interactions; regression risk is high.

### `sources/base-system/glibc/sysdeps/alpha/sub_n.S`
- **Purpose:** `__mpn_sub_n` limb-wise subtraction with borrow.
- **Key symbols/config:** 4-limb unrolled loops; borrow via `cmpult`.
- **Dependencies:** mpn ABI.
- **Integration role:** core big-int subtraction primitive.
- **Risks/study notes:** borrow propagation and end-condition handling are critical.

### `sources/base-system/glibc/sysdeps/alpha/submul_1.S`
- **Purpose:** `__mpn_submul_1` multiply limb vector and subtract from destination.
- **Key symbols/config:** `mulq/umulh` with combined borrow/carry bookkeeping.
- **Dependencies:** mpn conventions.
- **Integration role:** long-division/multiplication support primitive.
- **Risks/study notes:** subtle combined carry/borrow logic under high values.

### `sources/base-system/glibc/sysdeps/alpha/tininess.h`
- **Purpose:** floating-point tininess policy config.
- **Key symbols/config:** `TININESS_AFTER_ROUNDING 1`.
- **Dependencies:** soft-fp/fenv decision points.
- **Integration role:** sets underflow detection timing semantics.
- **Risks/study notes:** must match IEEE/target expectations and `sfp-machine.h`.

### `sources/base-system/glibc/sysdeps/alpha/tst-audit.h`
- **Purpose:** test macro mappings for Alpha PLT audit tests.
- **Key symbols/config:** maps generic names to `la_alpha_gnu_*`, register/retval structs/fields.
- **Dependencies:** rtld audit ABI headers.
- **Integration role:** architecture adaptation layer for common tests.
- **Risks/study notes:** incorrect mapping causes false test failures.

### `sources/base-system/glibc/sysdeps/alpha/tst-file-align.h`
- **Purpose:** test-time expected file alignment constant.
- **Key symbols/config:** `ALIGN 0x10000`.
- **Dependencies:** file alignment tests.
- **Integration role:** sets Alpha-specific acceptance threshold.
- **Risks/study notes:** needs sync with linker/ABI realities.

### `sources/base-system/glibc/sysdeps/alpha/udiv_qrnnd.S`
- **Purpose:** `__udiv_qrnnd` 128/64-like division primitive (n1:n0 by d) returning quotient+remainder.
- **Key symbols/config:** two algorithm branches (`$largedivisor`), bit-serial loops unrolled in blocks, remainder stored via pointer.
- **Dependencies:** mpn/gmp arch hook (`gmp-arch.h`).
- **Integration role:** foundational unsigned division primitive for multiprecision operations.
- **Risks/study notes:** algorithmic complexity + special odd-divisor fixup path warrant targeted edge-case tests.

### `sources/base-system/glibc/sysdeps/alpha/unwind-arch.h`
- **Purpose:** config for dynamic loading interface to libgcc unwinder.
- **Key symbols/config:** enables `UNWIND_LINK_GETIP` and `UNWIND_LINK_FRAME_STATE_FOR`; frame adjustment disabled.
- **Dependencies:** unwind-link framework.
- **Integration role:** tells glibc which unwinder entrypoints are available/needed on Alpha.
- **Risks/study notes:** mismatch with actual unwinder ABI causes exception handling failures.

