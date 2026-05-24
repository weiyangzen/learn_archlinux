# Research: sources/base-system/glibc/sysdeps/riscv/math-tests-snan-payload.h

Source group: `group-002984-a221898c45de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/riscv/Implies`
- **Purpose:** Declares RISC-V sysdeps imply IEEE-754 format subdirs for `long double` (128-bit), `double` (64-bit), and `float` (32-bit).
- **Key config:** `ieee754/ldbl-128`, `ieee754/dbl-64`, `ieee754/flt-32`.
- **Dependencies/integration:** Drives sysdeps resolution order in glibc build selection.
- **Risks/study notes:** ABI/format assumptions are explicit here; mismatched toolchain ABI would conflict with this baseline.

### FILE: `sources/base-system/glibc/sysdeps/riscv/Makefile`
- **Purpose:** RISC-V-specific build knobs for misc/elf subdirs and assembler/compiler flags.
- **Key symbols/config:** Adds `sys/asm.h`; generates `dl-link.sym`; always adds PIC flag to assembler; conditionally disables relaxation with `-mno-relax` when `riscv-r-align=no`.
- **Dependencies/integration:** Consumes configure var `riscv-r-align`; affects C and asm objects.
- **Risks/study notes:** Relaxation toggle is critical for correctness with older linkers; ensure configure probe and Makefile stay in sync.

### FILE: `sources/base-system/glibc/sysdeps/riscv/__longjmp.S`
- **Purpose:** Restores saved execution context for `longjmp`.
- **Key symbols/config:** Loads `ra`, `s0-s11`, `sp`; conditionally restores `fs0-fs11` for hard-float; returns `a0 = (a1==0)?1:a1`.
- **Dependencies/integration:** Must match `setjmp.S` save layout exactly (`SZREG`, `SZFREG` offsets).
- **Risks/study notes:** Any offset drift breaks nonlocal jump semantics; float-ABI conditional paths must match build ABI.

### FILE: `sources/base-system/glibc/sysdeps/riscv/atomic-machine.h`
- **Purpose:** Provides low-level atomic AMO helpers for RISC-V.
- **Key symbols/config:** Requires `__riscv_atomic`; `asm_amo` supports 32/64-bit operands; defines `atomic_max`/`atomic_min`; `atomic_spin_nop` emits PAUSE hint instruction encoding.
- **Dependencies/integration:** Used by glibc atomic abstractions; depends on compiler inline asm constraints and A-extension.
- **Risks/study notes:** Hard compile-time failure without A-extension; only 4/8-byte atomics supported in this helper.

### FILE: `sources/base-system/glibc/sysdeps/riscv/bsd-_setjmp.c`
- **Purpose:** Stub marker that `_setjmp` implementation is in assembly.
- **Key symbols/config:** Comment-only file.
- **Dependencies/integration:** Keeps BSD interface mapping to `setjmp.S`.
- **Risks/study notes:** No logic here; linkage correctness depends on asm symbols.

### FILE: `sources/base-system/glibc/sysdeps/riscv/bsd-setjmp.c`
- **Purpose:** Stub marker that `setjmp` implementation is in assembly.
- **Key symbols/config:** Comment-only file.
- **Dependencies/integration:** BSD `setjmp` entry resolves to `setjmp.S`.
- **Risks/study notes:** No code risk locally.

### FILE: `sources/base-system/glibc/sysdeps/riscv/configure`
- **Purpose:** Generated configure fragment probing linker/toolchain capabilities.
- **Key symbols/config:** Caches `libc_cv_riscv_r_align`; sets `riscv-r-align`; tests static PIE support via `-static-pie`, relocation check for `R_RISCV_RELATIVE`, and no `INTERP`; defines `SUPPORT_STATIC_PIE` when yes.
- **Dependencies/integration:** Feeds Makefile conditionals and feature macros in build.
- **Risks/study notes:** Probe command typo/fragility directly changes emitted flags/features; generated from `configure.ac`.

### FILE: `sources/base-system/glibc/sysdeps/riscv/configure.ac`
- **Purpose:** Source Autoconf logic for RISC-V linker/static-PIE feature tests.
- **Key symbols/config:** `AC_CACHE_CHECK`, `LIBC_CONFIG_VAR([riscv-r-align], ...)`, optional `AC_DEFINE(SUPPORT_STATIC_PIE)`.
- **Dependencies/integration:** Upstream source for generated `configure`; outputs config vars/macros consumed later.
- **Risks/study notes:** Keep this authoritative; edits should not be made in generated `configure`.

### FILE: `sources/base-system/glibc/sysdeps/riscv/dl-irel.h`
- **Purpose:** Handles IFUNC indirect relocations (`IRELATIVE`) for static context.
- **Key symbols/config:** `ELF_MACHINE_IRELA=1`; `elf_ifunc_invoke(addr)` calls resolver with `(dl_hwcap, __riscv_hwprobe, NULL)`; `elf_irela` accepts only `R_RISCV_IRELATIVE`.
- **Dependencies/integration:** Used by dynamic loader relocation path; depends on `ldsodefs`, `sys/hwprobe.h`.
- **Risks/study notes:** Unexpected relocation types are fatal; resolver call ABI must stay consistent.

### FILE: `sources/base-system/glibc/sysdeps/riscv/dl-link.sym`
- **Purpose:** Generates assembly constants for audit struct sizes/offsets.
- **Key symbols/config:** `DL_SIZEOF_RG/RV`, offsets for arg regs/FP regs/`ra`/`sp` and return-value slots; FP fields gated by soft-float.
- **Dependencies/integration:** Consumed by `dl-trampoline.S` profiling path.
- **Risks/study notes:** Must track `link.h` struct layout exactly; soft-float condition must match runtime ABI.

### FILE: `sources/base-system/glibc/sysdeps/riscv/dl-machine.h`
- **Purpose:** Core RISC-V dynamic loader machine layer (entry, relocation, lazy binding, runtime PLT setup).
- **Key symbols/config:** `ELF_MACHINE_JMP_SLOT`, `ELF_MACHINE_IRELATIVE`; `elf_machine_matches_host` validates `EM_RISCV` and float ABI flags; `RTLD_START` assembly bootstrap; relocation handlers for RELATIVE/JUMP_SLOT/32|64/TLS/COPY/IRELATIVE; lazy resolver path; runtime GOT/PLT setup; optional profiling hooks and `gp` init.
- **Dependencies/integration:** Centrally used by `ld.so`; integrates with TLS machinery, IFUNC invocation, audit/profile trampolines, symbol lookup.
- **Risks/study notes:** High-risk maintenance surface: relocation correctness, IFUNC skip logic, TLS reloc semantics, alignment-safe RELATIVE handling, and `gp` handling for executables.

### FILE: `sources/base-system/glibc/sysdeps/riscv/dl-relocate-ld.h`
- **Purpose:** Declares relocation policy for dynamic section.
- **Key symbols/config:** `DL_RO_DYN_SECTION 1` (dynamic section treated read-only for ABI compatibility).
- **Dependencies/integration:** Influences loader relocation behavior for ld.so internals.
- **Risks/study notes:** ABI-compatibility knob; changing it can break legacy assumptions.

### FILE: `sources/base-system/glibc/sysdeps/riscv/dl-tls.h`
- **Purpose:** RISC-V TLS representation and relocation-value formulas.
- **Key symbols/config:** `tls_index`; `TLS_TP_OFFSET=0`, `TLS_DTV_OFFSET=0x800`; `TLS_TPREL_VALUE`, `TLS_DTPREL_VALUE`; `__TLS_GET_ADDR` adjusts `__tls_get_addr`; `TLS_DTV_UNALLOCATED`.
- **Dependencies/integration:** Used by dynamic linker TLS reloc code and libc TLS access.
- **Risks/study notes:** Offsets are ABI-critical; wrong constants break TLS addressing globally.

### FILE: `sources/base-system/glibc/sysdeps/riscv/dl-trampoline.S`
- **Purpose:** PLT resolver trampoline for lazy binding and profiling (`_dl_runtime_resolve`, `_dl_runtime_profile`).
- **Key symbols/config:** Saves/restores argument and FP regs; computes relocation index from PLT-provided `t1`; calls `_dl_fixup` / `_dl_profile_fixup`; audit path marshals `La_riscv_regs`/`La_riscv_retval`.
- **Dependencies/integration:** Works with `dl-link.sym`, `dl-machine` GOT/PLT setup, audit callbacks.
- **Risks/study notes:** Very sensitive to ABI/register/save-frame layout; profiling path is complex and easy to regress.

### FILE: `sources/base-system/glibc/sysdeps/riscv/e_sqrtl.c`
- **Purpose:** Software-emulated IEEE `sqrtl` for long double.
- **Key symbols/config:** Uses soft-fp macros `FP_UNPACK_Q`, `FP_SQRT_Q`, `FP_PACK_Q`, exception handling; exports alias `__sqrtl`.
- **Dependencies/integration:** Depends on `soft-fp/quad.h` and machine soft-fp definitions.
- **Risks/study notes:** Correctness depends on soft-fp backend macros and rounding/exception plumbing.

### FILE: `sources/base-system/glibc/sysdeps/riscv/fpu_control.h`
- **Purpose:** FPU control/status abstraction for RISC-V with soft/hard-float splits.
- **Key symbols/config:** Soft-float stubs `_FPU_GETCW/_SETCW`; hard-float uses `frsr`/`fssr`; `_FCLASS(x)` macro plus classification bit masks.
- **Dependencies/integration:** Used by math/fenv code and tests.
- **Risks/study notes:** Old CSR mnemonics/assembler support can be compatibility-sensitive; behavior diverges strongly by `__riscv_flen`.

### FILE: `sources/base-system/glibc/sysdeps/riscv/gccframe.h`
- **Purpose:** Defines unwind register count for GCC frame info integration.
- **Key symbols/config:** `FIRST_PSEUDO_REGISTER 66`.
- **Dependencies/integration:** Includes generic `gccframe.h`; feeds unwinder/frame metadata expectations.
- **Risks/study notes:** Must match toolchain register model for correct unwinding/debug behavior.

### FILE: `sources/base-system/glibc/sysdeps/riscv/jmpbuf-offsets.h`
- **Purpose:** Exposes frame-address helper for checked longjmp.
- **Key symbols/config:** `JB_FRAME_ADDRESS(buf)` maps to `_jmpbuf_sp(buf)`.
- **Dependencies/integration:** Used by generic `____longjmp_chk` logic.
- **Risks/study notes:** Relies on accurate SP extraction/demangling from jmpbuf.

### FILE: `sources/base-system/glibc/sysdeps/riscv/jmpbuf-unwind.h`
- **Purpose:** Defines unwind comparisons against saved jmpbuf state.
- **Key symbols/config:** `_JMPBUF_UNWINDS*` macros; `_jmpbuf_sp` demangles protected pointer via `PTR_DEMANGLE`; `__libc_unwind_longjmp` alias.
- **Dependencies/integration:** Ties setjmp/longjmp state to unwinder and pointer-guard hardening.
- **Risks/study notes:** Pointer mangling contract must match save/restore code; comparison math is security/correctness-sensitive.

### FILE: `sources/base-system/glibc/sysdeps/riscv/ldsodefs.h`
- **Purpose:** Adds RISC-V-specific audit callback members to loader defs.
- **Key symbols/config:** `ARCH_PLTENTER_MEMBERS` / `ARCH_PLTEXIT_MEMBERS` prototypes using `La_riscv_regs` and `La_riscv_retval`.
- **Dependencies/integration:** Included before generic `ldsodefs.h` via `#include_next`.
- **Risks/study notes:** Signature mismatch would break audit ABI and trampoline interop.

### FILE: `sources/base-system/glibc/sysdeps/riscv/libc-tls.c`
- **Purpose:** RISC-V `__tls_get_addr` implementation usable even in static links.
- **Key symbols/config:** Returns `dtv[1].pointer.val + ti_offset + TLS_DTV_OFFSET`.
- **Dependencies/integration:** Includes common TLS startup logic and RISC-V TLS constants.
- **Risks/study notes:** Assumes module-1/static PT_TLS model noted in comment; offset consistency with `dl-tls.h` is mandatory.

### FILE: `sources/base-system/glibc/sysdeps/riscv/linkmap.h`
- **Purpose:** Machine-specific extension fields for `link_map`.
- **Key symbols/config:** `struct link_map_machine { ElfW(Addr) plt; }`.
- **Dependencies/integration:** Used by lazy relocation/runtime setup to store `.plt` base.
- **Risks/study notes:** Minimal but essential state for prelinked/PLT handling.

### FILE: `sources/base-system/glibc/sysdeps/riscv/machine-gmon.h`
- **Purpose:** RISC-V profiling hook plumbing for `_mcount`.
- **Key symbols/config:** `_MCOUNT_DECL`, `MCOUNT` macro calling `mcount_internal(frompc, RETURN_ADDRESS(0))`.
- **Dependencies/integration:** Integrates with gmon profiling runtime.
- **Risks/study notes:** Correct `frompc` calling convention is architecture-specific and easy to mis-handle.

### FILE: `sources/base-system/glibc/sysdeps/riscv/math-tests-snan-payload.h`
- **Purpose:** Configures math tests for signaling-NaN payload behavior.
- **Key symbols/config:** `SNAN_TESTS_PRESERVE_PAYLOAD 0`.
- **Dependencies/integration:** Test harness condition for architecture behavior.
- **Risks/study notes:** Explicitly encodes non-preservation of payload in hardware instructions.

### FILE: `sources/base-system/glibc/sysdeps/riscv/math-tests-trap.h`
- **Purpose:** Configures trap-enablement expectations in math tests.
- **Key symbols/config:** `EXCEPTION_ENABLE_SUPPORTED(EXCEPT) ((EXCEPT) == 0)`.
- **Dependencies/integration:** Tells tests trapping exceptions are unsupported.
- **Risks/study notes:** Prevents false failures from unsupported trap control model.

### FILE: `sources/base-system/glibc/sysdeps/riscv/math-use-builtins-ffs.h`
- **Purpose:** Chooses whether to use compiler builtins for `ffs`/`ffsll`.
- **Key symbols/config:** Enables based on GCC version and `__riscv_zbb`/`__riscv_xtheadbb`.
- **Dependencies/integration:** Affects math/string bit-scan implementations through compile-time tuning.
- **Risks/study notes:** Toolchain-feature gating can change generated code quality/behavior across compilers.

### FILE: `sources/base-system/glibc/sysdeps/riscv/preconfigure`
- **Purpose:** Generated preconfigure probe for RISC-V ABI/extension/toolchain prerequisites.
- **Key symbols/config:** Detects `__riscv_xlen`, `__riscv_flen`, float ABI, `__riscv_atomic`, `__riscv_v`; rejects unsupported combos; enforces compiler minimums for RVV (`Clang>=21` or `GCC>=15`); sets `machine=riscv/rv$xlen/$float_machine`; defines `RISCV_ABI_XLEN/FLEN`.
- **Dependencies/integration:** Determines sysdeps subdir selection and compile-time ABI macros.
- **Risks/study notes:** Early hard-fail gatekeeper; any macro-detection break halts configuration.

### FILE: `sources/base-system/glibc/sysdeps/riscv/preconfigure.ac`
- **Purpose:** Autoconf source for the above preconfigure logic.
- **Key symbols/config:** `AC_MSG_ERROR` checks for XLEN/FLEN/float ABI/A-extension/RVV+compiler versions; `AC_DEFINE_UNQUOTED` for ABI macros.
- **Dependencies/integration:** Authoritative source regenerated into `preconfigure`.
- **Risks/study notes:** Update here, not generated script, to preserve reproducibility.

### FILE: `sources/base-system/glibc/sysdeps/riscv/riscv-ifunc.h`
- **Purpose:** Common IFUNC resolver macro shape for Linux/RISC-V.
- **Key symbols/config:** `riscv_libc_ifunc(name, expr)` passes `uint64_t hwcap` and `__riscv_hwprobe_t hwprobe`; `INIT_ARCH()` no-op.
- **Dependencies/integration:** Used by optimized libc routines selecting implementations at runtime.
- **Risks/study notes:** Resolver signature contract is critical for all RISC-V IFUNC users.

### FILE: `sources/base-system/glibc/sysdeps/riscv/setjmp.S`
- **Purpose:** Implements `_setjmp`, `setjmp`, and `__sigsetjmp`.
- **Key symbols/config:** `_setjmp` passes `savemask=0`; `setjmp` passes `savemask=1`; `__sigsetjmp` saves callee-saved GPRs/SP and optionally FPRs; in `rtld` returns 0 directly, otherwise tail-calls `__sigjmp_save`.
- **Dependencies/integration:** Paired with `__longjmp.S`; interacts with signal-mask save path and loader special-case.
- **Risks/study notes:** Save layout/ordering must remain identical to restore side and jmpbuf unwind helpers.

### FILE: `sources/base-system/glibc/sysdeps/riscv/sfp-machine.h`
- **Purpose:** RISC-V soft-fp machine backend configuration (word sizes, mul/div kernels, NaN policy, rounding/exceptions).
- **Key symbols/config:** Separate 32/64 XLEN macro sets; `_FP_CHOOSENAN` fixed sign/payload policy; maps FP rounding/exceptions to `fenv.h`; `FP_INIT_ROUNDMODE` reads `frm` when hardware FP exists; sets `_FP_TININESS_AFTER_ROUNDING`.
- **Dependencies/integration:** Core backend for soft-fp math functions like `e_sqrtl.c`.
- **Risks/study notes:** Dense macro layer; subtle regressions possible in NaN propagation, rounding, or exception-flag behavior.

### FILE: `sources/base-system/glibc/sysdeps/riscv/sotruss-lib.c`
- **Purpose:** RISC-V concrete `sotruss` PLT audit hooks.
- **Key symbols/config:** Defines `la_riscv_gnu_pltenter`/`pltexit`; calls `print_enter/print_exit`; sets `*framesizep=0`; returns `sym->st_value`.
- **Dependencies/integration:** Works with audit ABI structs and dynamic-linker audit callback path.
- **Risks/study notes:** Assumes no argument-copy needs for tracing; return/value fields must align with ABI.

### FILE: `sources/base-system/glibc/sysdeps/riscv/start.S`
- **Purpose:** Process entry `_start` for ELF RISC-V, invoking `__libc_start_main`.
- **Key symbols/config:** Initializes `gp` via `load_gp`; maps ABI args (`rtld_fini` in `a5`, `main`, `argc`, `argv`, `stack_end`); static-PIE path uses `__wrap_main`; preinit-array also calls `load_gp`; defines `__data_start`.
- **Dependencies/integration:** Early runtime bridge from kernel/rtld state into libc init; interacts with relocation timing and global-pointer model.
- **Risks/study notes:** Startup ordering is fragile (gp init vs reloc/init calls); stack alignment and PIC/static PIE branches are critical.

### FILE: `sources/base-system/glibc/sysdeps/riscv/string-fza.h`
- **Purpose:** RISC-V zero-byte/equality byte-mask primitives for string routines.
- **Key symbols/config:** For `zbb`/`xtheadbb`, uses `orc.b` or `th.tstnbz`; defines `find_zero_all`, `find_eq_all`, `find_zero_eq_all`, `find_zero_ne_all`; aliases low-precision variants.
- **Dependencies/integration:** Feeds optimized generic string framework via `find_t`/`op_t`.
- **Risks/study notes:** Extension-specific asm paths must match semantics; fallback is generic implementation.

### FILE: `sources/base-system/glibc/sysdeps/riscv/string-fzi.h`
- **Purpose:** Byte-index extraction helpers for zero/equality masks.
- **Key symbols/config:** Uses generic path when `zbb/xtheadbb` available; otherwise manual bit tests implement `index_first`/`index_last` for 32/64-bit `op_t`.
- **Dependencies/integration:** Used by higher-level string scanning primitives.
- **Risks/study notes:** Manual masks are branchy and architecture-width dependent; correctness relies on mask encoding convention (`0x80` per byte).

### FILE: `sources/base-system/glibc/sysdeps/riscv/string-misc.h`
- **Purpose:** Misc string helper intrinsics for RISC-V, especially with `zbkb`.
- **Key symbols/config:** `extractbyte` with endian handling; `repeat_bytes` uses `packh/packw/pack` sequences for 32/64 XLEN.
- **Dependencies/integration:** Supports optimized string routines; falls back to generic helpers if `zbkb` absent.
- **Risks/study notes:** Inline asm requires assembler support for bitmanip instructions; endian branch must stay correct.

### FILE: `sources/base-system/glibc/sysdeps/riscv/thread_pointer.h`
- **Purpose:** Defines portable access to thread pointer register.
- **Key symbols/config:** Uses `__builtin_thread_pointer()` for newer GCC/Clang; fallback inline asm `mv %0, tp`.
- **Dependencies/integration:** Used by TLS/runtime internals needing current TP.
- **Risks/study notes:** Compiler-version gating avoids missing builtin on older toolchains.

### FILE: `sources/base-system/glibc/sysdeps/riscv/tininess.h`
- **Purpose:** Declares floating tininess-detection mode.
- **Key symbols/config:** `TININESS_AFTER_ROUNDING 1`.
- **Dependencies/integration:** Consistent with soft-fp exception semantics.
- **Risks/study notes:** Must align with math/fenv expectations and test baselines.

### FILE: `sources/base-system/glibc/sysdeps/riscv/tst-audit.h`
- **Purpose:** Maps generic audit test names to RISC-V ABI names/fields.
- **Key symbols/config:** `pltenter/pltexit` aliases; `La_regs`, `La_retval`, `int_retval=lrv_a0`.
- **Dependencies/integration:** Enables shared audit tests to compile against RISC-V audit ABI.
- **Risks/study notes:** Simple but ABI-field name changes would break tests quickly.

### FILE: `sources/base-system/glibc/sysdeps/riscv/utmp-size.h`
- **Purpose:** Architecture-specific record-size constants for utmp/lastlog compatibility.
- **Key symbols/config:** `UTMP_SIZE 384`, `LASTLOG_SIZE 292`.
- **Dependencies/integration:** Used for ABI/layout compatibility in user accounting data handling.
- **Risks/study notes:** Size constants are compatibility-sensitive; changing them risks on-disk format breakage.

