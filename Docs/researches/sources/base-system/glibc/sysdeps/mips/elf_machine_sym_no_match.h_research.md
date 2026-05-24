# Research: sources/base-system/glibc/sysdeps/mips/elf_machine_sym_no_match.h

Source group: `group-002819-ec026a9e789a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mips/Implies`
- **Purpose:** Declares MIPS sysdeps inherit IEEE-754 32-bit float and 64-bit double behavior.
- **Key config:** `ieee754/flt-32`, `ieee754/dbl-64`.
- **Dependencies/role:** Pulls in shared floating-point sysdep trees during glibc sysdeps resolution.
- **Risks/study notes:** Small but foundational; wrong implication would miswire math/ABI assumptions globally.

### `sources/base-system/glibc/sysdeps/mips/Makefile`
- **Purpose:** MIPS-specific build/test wiring across glibc subdirs.
- **Key config:** Adds headers/routines, PIC/PIE asm flags, `strcmp` unroll flag, FP-ABI test module matrix, known XFAIL audit tests, mode-switch tests, undefined-weak test module.
- **Dependencies/role:** Consumes configure vars like `o32-fpabi`, `has-mpf64`, `has-modd-spreg`, `mips-mode-switch`; drives test compilation and module linkage.
- **Risks/study notes:** Dense conditional logic can silently drop coverage if toolchain feature vars are wrong.

### `sources/base-system/glibc/sysdeps/mips/__longjmp.c`
- **Purpose:** Restores saved execution context for MIPS `longjmp`.
- **Key symbols:** `____longjmp`, alias `__longjmp`, `nomips16`; restores FPRs, GP, callee-saved GPRs, PC/SP/FP, returns `1` when `val==0`.
- **Dependencies/role:** Paired with `setjmp`/`setjmp_aux` layout (`__jmp_buf_internal_tag` fields).
- **Risks/study notes:** Inline asm/register constraints are ABI-fragile; SP/FP restore ordering is critical.

### `sources/base-system/glibc/sysdeps/mips/abort-instr.h`
- **Purpose:** Defines architecture abort trap instruction.
- **Key config:** `ABORT_INSTRUCTION` -> `break 63` for MIPS16, else `break 255`.
- **Dependencies/role:** Used by generic abort/assert paths needing immediate trap.
- **Risks/study notes:** Trap code choice is debugger/kernel-behavior sensitive.

### `sources/base-system/glibc/sysdeps/mips/add_n.S`
- **Purpose:** GMP-style limb-vector addition (`__mpn_add_n`) for equal-length arrays.
- **Key symbols:** Carry propagation using `sltu`; unrolled 4-limb loop; returns final carry in `$2`.
- **Dependencies/role:** Low-level big-integer primitive used by multi-precision math in libc/GMP-derived code.
- **Risks/study notes:** Assumes non-zero size and correct limb alignment/endianness handling by caller.

### `sources/base-system/glibc/sysdeps/mips/addmul_1.S`
- **Purpose:** `__mpn_addmul_1`: multiply source limbs by one limb and add into destination.
- **Key symbols:** ISA split (`multu/mflo/mfhi` vs `mulu/muhu` for r6), warm-up/cool-down pipeline.
- **Dependencies/role:** Core primitive for big-number multiplication loops.
- **Risks/study notes:** Tight scheduling depends on ISA latency details; comments note non-ideal branch form.

### `sources/base-system/glibc/sysdeps/mips/bsd-_setjmp.S`
- **Purpose:** BSD `_setjmp` entry as strict tail-call to `__sigsetjmp(env,0)`.
- **Key config:** `nomips16`, PIC path via `t9`, sets `a1=0`.
- **Dependencies/role:** Guarantees unwinding safety by preserving tail-call semantics.
- **Risks/study notes:** Any non-tail-call change risks frame clobbering with `longjmp`.

### `sources/base-system/glibc/sysdeps/mips/bsd-setjmp.S`
- **Purpose:** BSD `setjmp` entry as tail-call to `__sigsetjmp(env,1)`.
- **Key config:** `a1=1`, PIC/non-PIC jump variants.
- **Dependencies/role:** Public API front-end for signal-mask-saving variant.
- **Risks/study notes:** Same tail-call correctness constraint as `_setjmp`.

### `sources/base-system/glibc/sysdeps/mips/configure`
- **Purpose:** Generated configure fragment implementing MIPS checks.
- **Key config:** Defines `HIDDEN_VAR_NEEDS_DYNAMIC_RELOC`; probes `__mips_nan2008` and defines `HAVE_MIPS_NAN2008`.
- **Dependencies/role:** Feeds compile-time ABI/NaN behavior macros used in loader/math code.
- **Risks/study notes:** Generated file; manual edits lost. Toolchain-preprocessor mismatch can desync NaN mode.

### `sources/base-system/glibc/sysdeps/mips/configure.ac`
- **Purpose:** Source autoconf logic for MIPS-specific configure.
- **Key config:** `AC_DEFINE(HIDDEN_VAR_NEEDS_DYNAMIC_RELOC)`, cached `__mips_nan2008` check.
- **Dependencies/role:** Upstream source for the generated `configure`.
- **Risks/study notes:** Must regenerate configure after edits; policy encoded here impacts many headers.

### `sources/base-system/glibc/sysdeps/mips/dl-debug.h`
- **Purpose:** Writes runtime `r_debug` pointer into MIPS dynamic tags.
- **Key symbols:** `elf_setup_debug_entry`, handles `DT_MIPS_RLD_MAP_REL` and `DT_MIPS_RLD_MAP`.
- **Dependencies/role:** Dynamic loader debugger integration (e.g., debugger rendezvous).
- **Risks/study notes:** Writes into in-memory dynamic section; malformed tags/addresses are high impact.

### `sources/base-system/glibc/sysdeps/mips/dl-dtprocnum.h`
- **Purpose:** Declares number of processor-specific dynamic tags.
- **Key config:** `DT_THISPROCNUM DT_MIPS_NUM`.
- **Dependencies/role:** Loader table sizing/indexing.
- **Risks/study notes:** Tiny but essential for correct tag bounds handling.

### `sources/base-system/glibc/sysdeps/mips/dl-machine-reject-phdr.h`
- **Purpose:** MIPS loader compatibility gate for FP ABI/mode during object load.
- **Key symbols:** `dl_machine_phdr_info`, `cached_fpabi_reject_phdr_p`, `elf_machine_reject_phdr_p`, FP ABI requirement tables, PRCTL mode-switch logic.
- **Dependencies/role:** Uses PT_MIPS_ABIFLAGS, `link_map.l_mach`, namespace scans, `prctl(PR_GET/SET_FP_MODE)`.
- **Risks/study notes:** Very stateful and subtle (dlopen/dlclose, FR0/FR1/FRE, FPXX odd-spreg immutability). Prime regression hotspot.

### `sources/base-system/glibc/sysdeps/mips/dl-machine-rel.h`
- **Purpose:** Declares MIPS relocation format choices for loader.
- **Key config:** `ELF_MACHINE_PLT_REL=1`, `ELF_MACHINE_NO_REL/RELA=0`, `PLTREL ElfW(Rel)`.
- **Dependencies/role:** Informs generic loader relocation paths.
- **Risks/study notes:** Header comment says “ARM version” (stale copy text), but macro values are MIPS-targeted.

### `sources/base-system/glibc/sysdeps/mips/dl-machine.h`
- **Purpose:** Core MIPS dynamic loader machine backend (startup, host checks, GOT/PLT relocation, runtime fixups).
- **Key symbols:** `elf_machine_matches_host`, `ELF_MACHINE_BEFORE_RTLD_RELOC`, `RTLD_START` asm, `elf_machine_reloc/rel/rela`, `elf_machine_got_rel`, `elf_machine_runtime_setup`.
- **Dependencies/role:** Central integration point with `link_map`, MIPS dynamic tags, TLS macros, relocation resolver, lazy binding.
- **Risks/study notes:** Highest-complexity file; ABI variants (o32/n32/n64 + mips16) and legacy compatibility branches make changes risky.

### `sources/base-system/glibc/sysdeps/mips/dl-r_debug.h`
- **Purpose:** Resolves `r_debug` pointer/offset from MIPS-specific dynamic tags.
- **Key symbols:** `r_debug_offset` (pre-reloc, `pread`), `r_debug_address` (post-reloc).
- **Dependencies/role:** Used by tooling/loader diagnostics paths.
- **Risks/study notes:** Depends on dynamic-section integrity and file descriptor reads.

### `sources/base-system/glibc/sysdeps/mips/dl-relocate-ld.h`
- **Purpose:** Declares dynamic section as read-only for MIPS loader logic.
- **Key config:** `DL_RO_DYN_SECTION 1`.
- **Dependencies/role:** Affects relocation behavior/protections around `_DYNAMIC`.
- **Risks/study notes:** Security/correctness-sensitive if architecture assumptions change.

### `sources/base-system/glibc/sysdeps/mips/dl-tls.h`
- **Purpose:** MIPS TLS relocation model definitions for loader/runtime.
- **Key symbols:** `tls_index`, `TLS_TP_OFFSET=0x7000`, `TLS_DTV_OFFSET=0x8000`, `TLS_TPREL_VALUE`, `TLS_DTPREL_VALUE`, `__TLS_GET_ADDR`.
- **Dependencies/role:** Shared by relocation code and `__tls_get_addr` implementation.
- **Risks/study notes:** Offsets are ABI contract; any mismatch breaks TLS addressing.

### `sources/base-system/glibc/sysdeps/mips/dl-trampoline.c`
- **Purpose:** Implements MIPS lazy-binding runtime resolvers and trampoline assembly veneers.
- **Key symbols:** `_dl_mips_gnu_objects`, `elf_machine_runtime_link_map`, `__dl_runtime_resolve`, `_dl_runtime_resolve`, `_dl_runtime_pltresolve`.
- **Dependencies/role:** Couples PLT/GOT call stubs to symbol lookup (`_dl_lookup_symbol_x`, `_dl_fixup`) across ABIs/mips16.
- **Risks/study notes:** Register-save ABI correctness is critical; failure yields hard-to-debug crashes/corruption.

### `sources/base-system/glibc/sysdeps/mips/elf-initfini.h`
- **Purpose:** Enables legacy `DT_INIT`/`DT_FINI` handling.
- **Key config:** `ELF_INITFINI 1`.
- **Dependencies/role:** Loader init/fini execution policy.
- **Risks/study notes:** Small toggle with process-lifecycle effects.

### `sources/base-system/glibc/sysdeps/mips/elf_machine_sym_no_match.h`
- **Purpose:** MIPS-specific undefined-symbol matching semantics helper.
- **Key symbols:** `elf_machine_sym_no_match` checks `SHN_UNDEF` and `STO_MIPS_PLT`.
- **Dependencies/role:** Used by relocation/symbol resolution paths to distinguish canonical-address rules.
- **Risks/study notes:** Subtle ABI semantic distinction (non-PIC vs psABI behavior).

### `sources/base-system/glibc/sysdeps/mips/fpregdef.h`
- **Purpose:** Compatibility wrapper exporting FP register definitions.
- **Key config:** Includes `<sys/fpregdef.h>`.
- **Dependencies/role:** Assembly/C headers expecting legacy include path.
- **Risks/study notes:** Minimal, but include-path consistency matters.

### `sources/base-system/glibc/sysdeps/mips/fpu_control.h`
- **Purpose:** Exposes MIPS FPU control-word constants and access macros.
- **Key symbols:** exception masks, `_FPU_ABS2008`, `_FPU_NAN2008`, `_FPU_DEFAULT/_FPU_IEEE`, `_FPU_GETCW/_FPU_SETCW`; soft-float stubs.
- **Dependencies/role:** Used by libc/fenv/math runtime initialization and control APIs.
- **Risks/study notes:** Must track ISA/NaN mode; wrong reserved/default bits can silently alter FP behavior.

### `sources/base-system/glibc/sysdeps/mips/gccframe.h`
- **Purpose:** Sets unwind register count for MIPS.
- **Key config:** `FIRST_PSEUDO_REGISTER 76`, then includes generic gccframe definitions.
- **Dependencies/role:** Frame unwinding metadata interpretation.
- **Risks/study notes:** Wrong register count can break exception/unwind reliability.

### `sources/base-system/glibc/sysdeps/mips/isarev.h`
- **Purpose:** Normalizes `__mips_isa_rev` availability.
- **Key config:** Defaults to `0` if undefined.
- **Dependencies/role:** Feature gating in other headers/asm (`math-use-builtins`, mpn ISA splits).
- **Risks/study notes:** Conservative default may disable optimizations.

### `sources/base-system/glibc/sysdeps/mips/jmpbuf-unwind.h`
- **Purpose:** Defines jmp_buf unwind comparison helpers.
- **Key symbols:** `_JMPBUF_UNWINDS*`, `_jmpbuf_sp` with `PTR_DEMANGLE`, `__libc_unwind_longjmp`.
- **Dependencies/role:** Used by exception cancellation/unwind logic interacting with `setjmp`.
- **Risks/study notes:** Pointer mangling/demangling must align with pointer guard implementation.

### `sources/base-system/glibc/sysdeps/mips/ldbl-classify-compat.h`
- **Purpose:** Enables long-double classification compat symbols when true long double support differs.
- **Key config:** `LDBL_CLASSIFY_COMPAT 1`.
- **Dependencies/role:** ABI compatibility for `__finitel`, `__isinfl`, `__isnanl`.
- **Risks/study notes:** Compatibility shim; helps avoid symbol breakage across builds.

### `sources/base-system/glibc/sysdeps/mips/ldsodefs.h`
- **Purpose:** MIPS loader extensions: dynamic-tag mapping, audit callbacks, xhash support, ELF64 MIPS relocation encoding.
- **Key symbols:** `DT_MIPS(x)`, `ELF_MACHINE_XHASH_SETUP`, `ARCH_PLTENTER_MEMBERS`, custom `Elf64_Mips_Rel/Rela`, `ELF64_MIPS_R_*` macros overriding generic ones.
- **Dependencies/role:** Core type/macro substrate for MIPS rtld internals.
- **Risks/study notes:** Nonstandard ELF64 relocation packing is fragile and easy to mishandle.

### `sources/base-system/glibc/sysdeps/mips/libc-tls.c`
- **Purpose:** MIPS `__tls_get_addr` for static/dynamic contexts.
- **Key symbols:** Returns `THREAD_DTV()[1].pointer.val + ti_offset + TLS_DTV_OFFSET`.
- **Dependencies/role:** Includes generic `csu/libc-tls.c` plus MIPS TLS constants.
- **Risks/study notes:** Assumes module-1 static case properties noted in comments.

### `sources/base-system/glibc/sysdeps/mips/linkmap.h`
- **Purpose:** MIPS machine-specific fields inside `link_map`.
- **Key fields:** `plt`, `fpabi`, `odd_spreg`, `mips_xlat_zero`.
- **Dependencies/role:** Consumed by loader relocation, FP ABI compatibility, xhash lookup.
- **Risks/study notes:** Shared mutable loader state; incorrect initialization causes broad failures.

### `sources/base-system/glibc/sysdeps/mips/localplt.data`
- **Purpose:** Documents why localplt checks are effectively not applicable on MIPS shared libs.
- **Key point:** Shared libs avoid PLTs; implicit GOT relocation prevents alternative test.
- **Dependencies/role:** Test-suite expectation control.
- **Risks/study notes:** Easy to misread if assuming x86-like PLT behavior.

### `sources/base-system/glibc/sysdeps/mips/lshift.S`
- **Purpose:** `__mpn_lshift` limb-vector left shift with carry-out return.
- **Key symbols:** Reverse-direction processing from high limbs; unrolled loops.
- **Dependencies/role:** Big-integer arithmetic primitive.
- **Risks/study notes:** Caller must pass valid size/count; overlap assumptions are implicit.

### `sources/base-system/glibc/sysdeps/mips/machine-gmon.h`
- **Purpose:** Defines `_mcount` trampoline ABI for gprof-style profiling.
- **Key symbols:** `_MCOUNT_DECL`, `MCOUNT` asm for o32 and n32/n64, PIC GP setup macros.
- **Dependencies/role:** Compiler-inserted profiling hooks call into `__mcount`.
- **Risks/study notes:** Prologue/epilogue register-save correctness is critical; architecture-specific latency details embedded.

### `sources/base-system/glibc/sysdeps/mips/math-tests-snan-payload.h`
- **Purpose:** Configures math tests for sNaN payload preservation expectations.
- **Key config:** `SNAN_TESTS_PRESERVE_PAYLOAD` set only with `__mips_nan2008`.
- **Dependencies/role:** Test harness behavior toggle.
- **Risks/study notes:** Directly tied to NaN encoding mode.

### `sources/base-system/glibc/sysdeps/mips/math-use-builtins-ffs.h`
- **Purpose:** Controls use of compiler builtins for `ffs`/`ffsll`.
- **Key config:** Enable when `__mips_isa_rev >= 1`.
- **Dependencies/role:** Performance/implementation selection in math/bit ops.
- **Risks/study notes:** Depends on correct `isarev.h` normalization.

### `sources/base-system/glibc/sysdeps/mips/memcpy.S`
- **Purpose:** High-performance MIPS `memcpy` with ABI/ISA variants, prefetching, aligned/unaligned fast paths.
- **Key symbols:** `USE_PREFETCH`, `USE_DOUBLE`, R6 paths, overlap fallback option (`USE_MEMMOVE_FOR_OVERLAP`), extensive macroized load/store strategy.
- **Dependencies/role:** Core libc string/memory hot path.
- **Risks/study notes:** Very complex; correctness depends on cache-line assumptions when using `PREPAREFORSTORE`. Overlap behavior is configuration-specific.

### `sources/base-system/glibc/sysdeps/mips/memset.S`
- **Purpose:** Optimized MIPS `memset` with prefetch and alignment strategies.
- **Key symbols:** value smearing (ins/dins or shifts), chunked stores, optional double-alignment, R6 branches.
- **Dependencies/role:** Core libc primitive.
- **Risks/study notes:** Same prefetch cache-line assumptions as memcpy; any alignment bug causes memory corruption.

### `sources/base-system/glibc/sysdeps/mips/mul_1.S`
- **Purpose:** `__mpn_mul_1` limb-vector multiply by single limb.
- **Key symbols:** ISA-dependent multiply extraction, pipeline warm/cool phases, carry in `$2`.
- **Dependencies/role:** Multi-precision multiplication building block.
- **Risks/study notes:** Loop scheduling and carry propagation correctness are key.

### `sources/base-system/glibc/sysdeps/mips/nan-high-order-bit.h`
- **Purpose:** Declares signaling/quiet NaN high-bit convention.
- **Key config:** `HIGH_ORDER_BIT_IS_SET_FOR_SNAN` is `0` in NAN2008 mode, else `1`.
- **Dependencies/role:** Shared by math classification/conversion tests and logic.
- **Risks/study notes:** Essential for consistent NaN semantics across headers/tests.

### `sources/base-system/glibc/sysdeps/mips/preconfigure`
- **Purpose:** Generated preconfigure fragment selecting MIPS sysdep sub-architecture from compiler macros.
- **Key config:** Parses `_MIPS_SIM` and `__mips16`, sets `machine` path, rejects non-o32 MIPS16.
- **Dependencies/role:** Early sysdeps directory selection before full configure.
- **Risks/study notes:** Compiler macro probing failures abort configuration.

### `sources/base-system/glibc/sysdeps/mips/preconfigure.ac`
- **Purpose:** Source autoconf for MIPS preconfigure logic.
- **Key config:** Same ABI/mips16 selection and validation as generated `preconfigure`.
- **Dependencies/role:** Authoritative source for regeneration.
- **Risks/study notes:** Keep in sync with expected sysdeps directory layout.

### `sources/base-system/glibc/sysdeps/mips/regdef.h`
- **Purpose:** Wrapper include for integer + FP register name definitions.
- **Key config:** Includes `<sys/regdef.h>` and `<sys/fpregdef.h>`.
- **Dependencies/role:** Used heavily by assembly sources.
- **Risks/study notes:** Include-order compatibility shim.

### `sources/base-system/glibc/sysdeps/mips/rshift.S`
- **Purpose:** `__mpn_rshift` limb-vector right shift with carry-out return.
- **Key symbols:** Forward iteration, unrolled loops, combines adjacent limbs via shifts/OR.
- **Dependencies/role:** Big-number arithmetic primitive.
- **Risks/study notes:** Count/size assumptions and off-by-one errors are common review targets.

### `sources/base-system/glibc/sysdeps/mips/setjmp.S`
- **Purpose:** MIPS `__sigsetjmp` assembly wrapper capturing SP/FP and tail-jumping to C helper.
- **Key symbols:** passes `a2=sp`, `a3=fp`, calls `__sigsetjmp_aux`, `hidden_def`.
- **Dependencies/role:** Front-end half of setjmp implementation.
- **Risks/study notes:** Correct register forwarding to helper is critical for `longjmp` restore integrity.

### `sources/base-system/glibc/sysdeps/mips/setjmp_aux.c`
- **Purpose:** Stores jump buffer machine state and optionally signal mask.
- **Key symbols:** `__sigsetjmp_aux`, `inhibit_stack_protector`, saves FPRs/PC/SP/FP/GP/s0-s7, ends with `__sigjmp_save`.
- **Dependencies/role:** Paired with `__longjmp.c`.
- **Risks/study notes:** Explicitly avoids stack protector register clobber (BZ #22624), indicating prior real-world corruption risk.

### `sources/base-system/glibc/sysdeps/mips/sgidefs.h`
- **Purpose:** Local canonical MIPS ISA/ABI macro definitions, overriding kernel-header variants.
- **Key config:** Undef/redefine `_MIPS_ISA_*`, `_MIPS_SIM_*`, `_ABIO32/_ABIN32/_ABI64`.
- **Dependencies/role:** Stabilizes compile-time ABI constants across glibc sources.
- **Risks/study notes:** Intentional “hack” to neutralize `<asm/sgidefs.h>` side effects.

### `sources/base-system/glibc/sysdeps/mips/sotruss-lib.c`
- **Purpose:** MIPS implementations of audit PLT enter/exit hooks used by `sotruss`.
- **Key symbols:** `la_mips_o32/n32/n64_*_pltenter/pltexit`, `HAVE_ARCH_PLTENTER/EXIT`.
- **Dependencies/role:** Hooks into generic `elf/sotruss-lib.c` printing functions.
- **Risks/study notes:** Mostly glue; returns symbol value directly and does minimal frame manipulation.

### `sources/base-system/glibc/sysdeps/mips/stackinfo.h`
- **Purpose:** Declares MIPS stack growth/protection defaults.
- **Key config:** `_STACK_GROWS_DOWN=1`, default stack perms include `PROT_EXEC`.
- **Dependencies/role:** Used by threading/stack setup code when PT_GNU_STACK absent.
- **Risks/study notes:** Executable-stack default is security-relevant legacy behavior.

### `sources/base-system/glibc/sysdeps/mips/start.S`
- **Purpose:** Process entry `_start`/`ENTRY_POINT` for MIPS ELF.
- **Key symbols:** initializes GP, prepares args for `__libc_start_main`, handles o32/n32/n64 and mips16-o32 variant, defines `__data_start`.
- **Dependencies/role:** First userland code before libc runtime init.
- **Risks/study notes:** ABI stack layout and register conventions must be exact; includes infinite-loop fallback if `__libc_start_main` returns.

### `sources/base-system/glibc/sysdeps/mips/sub_n.S`
- **Purpose:** `__mpn_sub_n` limb-vector subtraction with borrow return.
- **Key symbols:** `sltu/sgtu`-style borrow tracking, 4-limb unrolled loop.
- **Dependencies/role:** Big-integer subtraction primitive.
- **Risks/study notes:** Borrow propagation correctness is critical for upper-layer arithmetic.

### `sources/base-system/glibc/sysdeps/mips/submul_1.S`
- **Purpose:** `__mpn_submul_1`: multiply source by one limb and subtract from destination.
- **Key symbols:** ISA split for multiply ops; carry/borrow combined accounting.
- **Dependencies/role:** Multi-precision division/multiplication routines.
- **Risks/study notes:** Mixed add/sub carry logic is easy to break during optimization.

### `sources/base-system/glibc/sysdeps/mips/tininess.h`
- **Purpose:** Sets floating-point underflow tininess-detection policy.
- **Key config:** `TININESS_AFTER_ROUNDING 1`.
- **Dependencies/role:** Influences math/fenv underflow behavior expectations.
- **Risks/study notes:** Policy affects edge-case IEEE conformance tests.

### `sources/base-system/glibc/sysdeps/mips/tst-abi-fp32mod.c`
- **Purpose:** Minimal shared object for FP32 ABI interlink tests.
- **Key symbol:** `fp32()` returns marker `1`.
- **Dependencies/role:** Loaded by `tst-abi-interlink` permutations.
- **Risks/study notes:** Simple fixture; value used to identify module wiring.

### `sources/base-system/glibc/sysdeps/mips/tst-abi-fp64amod.c`
- **Purpose:** Fixture module for FP64A ABI.
- **Key symbol:** `fp64a()` returns `7`.
- **Dependencies/role:** Interlink state-machine coverage.
- **Risks/study notes:** Test-only stub.

### `sources/base-system/glibc/sysdeps/mips/tst-abi-fp64mod.c`
- **Purpose:** Fixture module for FP64 ABI.
- **Key symbol:** `fp64()` returns `6`.
- **Dependencies/role:** Used in ABI compatibility permutations.
- **Risks/study notes:** Test-only stub.

### `sources/base-system/glibc/sysdeps/mips/tst-abi-fpxxmod.c`
- **Purpose:** Fixture module for FPXX ABI.
- **Key symbol:** `fpxx()` returns `5`.
- **Dependencies/role:** Interlink permutation matrix.
- **Risks/study notes:** Test-only stub.

### `sources/base-system/glibc/sysdeps/mips/tst-abi-fpxxomod.c`
- **Purpose:** Fixture module for FPXX + odd-spreg constraints.
- **Key symbol:** `fpxxo()` returns `105`.
- **Dependencies/role:** Exercises no-mode-switch conditions.
- **Risks/study notes:** Test-only stub; semantic importance comes from compile flags in Makefile.

### `sources/base-system/glibc/sysdeps/mips/tst-abi-interlink.c`
- **Purpose:** Exhaustive state-machine test for dlopen/dlclose FP ABI compatibility and mode transitions.
- **Key symbols:** large `enum fp_state`, transition macros (`NEXT_REQ_FR1`, etc.), `compute_fp_modes`, `set_next_fp_state`, `remove_object`, permutation recursion.
- **Dependencies/role:** Validates loader logic in `dl-machine-reject-phdr.h` against hardware mode via `prctl`.
- **Risks/study notes:** Complex and brittle but high-value regression guard for FP ABI loader correctness.

### `sources/base-system/glibc/sysdeps/mips/tst-audit.h`
- **Purpose:** Maps generic audit test names to MIPS ABI-specific audit callback symbols/types.
- **Key config:** `pltenter/pltexit`, `La_regs`, `La_retval`, `int_retval`.
- **Dependencies/role:** Shared header for audit tests.
- **Risks/study notes:** Header comment says ARM (stale), but mappings are MIPS.

### `sources/base-system/glibc/sysdeps/mips/tst-mode-switch-1.c`
- **Purpose:** Ensures repeated FP mode changes do not corrupt other threads’ FP register state.
- **Key symbols:** stress loop of `PR_SET_FP_MODE`, worker thread checks int/float/double coherence.
- **Dependencies/role:** Requires fpxx/no-odd-spreg compile mode; pthread + prctl.
- **Risks/study notes:** Concurrency stress test, may be timing-sensitive on some kernels.

### `sources/base-system/glibc/sysdeps/mips/tst-mode-switch-2.c`
- **Purpose:** Verifies FP mode changes are process-wide visible to all threads.
- **Key symbols:** barrier-synchronized checks of `PR_GET_FP_MODE` vs expected mode.
- **Dependencies/role:** pthread barriers + prctl.
- **Risks/study notes:** Synchronization correctness is central; catches propagation bugs.

### `sources/base-system/glibc/sysdeps/mips/tst-mode-switch-3.c`
- **Purpose:** Verifies setjmp/longjmp preserve callee-saved FP regs across mode changes.
- **Key symbols:** binds vars to `$f20/$f22`, performs `setjmp` then mode switch + `longjmp`.
- **Dependencies/role:** Directly tests integrity of `setjmp_aux`/`__longjmp`.
- **Risks/study notes:** Strong targeted regression test for register-save corruption.

### `sources/base-system/glibc/sysdeps/mips/tst-undefined-weak-lib.S`
- **Purpose:** Shared-object side of undefined hidden weak symbol test.
- **Key symbols:** function `x` reads `%got(a)` where `a` is `.weak .hidden`.
- **Dependencies/role:** Works with executable test to ensure loader handles unresolved weak correctly.
- **Risks/study notes:** ABI/PIC instruction differences between o32 and n32/n64 are explicitly covered.

### `sources/base-system/glibc/sysdeps/mips/tst-undefined-weak.c`
- **Purpose:** Main test driver invoking `x()` from shared module.
- **Key symbols:** `do_test` calls `x`, returns success unless runtime/linker fails.
- **Dependencies/role:** Paired with `tst-undefined-weak-lib.S`.
- **Risks/study notes:** Minimal harness; behavior exercised is in loader/relocation resolution.

### `sources/base-system/glibc/sysdeps/mips/unwind-arch.h`
- **Purpose:** MIPS-specific unwind adjustment for signal-frame fallback behavior in libgcc unwinder interop.
- **Key symbols:** `unwind_arch_adjustment` detects sigreturn/rt_sigreturn vDSO stubs and subtracts `2` from PC-derived address.
- **Dependencies/role:** Bridges glibc/libgcc frame interpretation differences (especially mips16 marker behavior).
- **Risks/study notes:** Kernel syscall encoding assumptions embedded; architecture/ABI-specific magic constants.

### `sources/base-system/glibc/sysdeps/mips/utmp-size.h`
- **Purpose:** Fixes MIPS ABI struct sizes for utmp/lastlog compatibility.
- **Key config:** `UTMP_SIZE 384`, `LASTLOG_SIZE 292`.
- **Dependencies/role:** ABI stability for login/accounting file formats.
- **Risks/study notes:** Any change breaks binary/data compatibility.

