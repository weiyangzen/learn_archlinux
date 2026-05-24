# Research: sources/base-system/glibc/sysdeps/i386/math-use-builtins-ffs.h

Source group: `group-002711-14f7ad7b60b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/i386/Implies`
- **Purpose:** Declares inherited sysdeps for i386.
- **Key symbols/config:** `x86`, `wordsize-32`, IEEE754 format selectors (`flt-32`, `dbl-64`, `ldbl-96`, `float128`).
- **Dependencies:** glibc sysdeps resolution machinery.
- **Integration role:** Picks ABI/FP layout defaults for all i386 builds.
- **Risks / study notes:** Wrong implication order would silently select wrong ABI math/long-double behavior.

## `sources/base-system/glibc/sysdeps/i386/Makefile`
- **Purpose:** i386-specific build/test flags and per-subdir rules.
- **Key symbols/config:** `-DGAS_SYNTAX`, `long-double-fcts=yes`, math `-fexcess-precision=standard`, rtld `-mno-sse -mno-mmx -mfpmath=387`, `-mfentry` gating, audit/tls/sse tests.
- **Dependencies:** top-level glibc make variables (`subdir`, `build-pie-default`, compiler feature probes).
- **Integration role:** Enforces ABI-safe codegen (notably ld.so register constraints) and wires i386-only tests.
- **Risks / study notes:** Critical safety knob is rtld SIMD ban; accidental flag drift can break ABI-preserved vector args.

## `sources/base-system/glibc/sysdeps/i386/Versions`
- **Purpose:** Symbol version map for i386 `ld`, `libc`, `libm`.
- **Key symbols/config:** `___tls_get_addr` in `GLIBC_2.3`; legacy string inline symbols in `GLIBC_2.1.1`; `__fentry__` in `GLIBC_2.13`; `GLIBC_ABI_GNU_TLS` marker.
- **Dependencies:** version scripts processing (`scripts/versions.awk`).
- **Integration role:** Preserves ABI compatibility across historical symbol sets.
- **Risks / study notes:** Version edits are high-risk ABI breaks; many entries are compatibility-only shims.

## `sources/base-system/glibc/sysdeps/i386/____longjmp_chk.S`
- **Purpose:** Stub forcing OS-specific checked-longjmp implementation.
- **Key symbols/config:** `#error "OS-specific version needed"`.
- **Dependencies:** OS sysdeps override.
- **Integration role:** Prevents generic i386 build from using incomplete checked longjmp.
- **Risks / study notes:** Missing override is hard build failure (intentional guardrail).

## `sources/base-system/glibc/sysdeps/i386/__longjmp.S`
- **Purpose:** i386 assembly implementation of `__longjmp`.
- **Key symbols/config:** `JB_*` offsets, optional `PTR_DEMANGLE`, `LIBC_PROBE(longjmp/longjmp_target)`, CFI directives.
- **Dependencies:** `pointer_guard.h`, `jmpbuf-offsets.h`, unwind metadata conventions.
- **Integration role:** Restores callee-saved state, stack, and jumps to saved PC.
- **Risks / study notes:** Pointer mangling mismatch or bad CFI causes security/unwind breakage.

## `sources/base-system/glibc/sysdeps/i386/abort-instr.h`
- **Purpose:** Defines architecture abort instruction.
- **Key symbols/config:** `ABORT_INSTRUCTION asm ("hlt")`.
- **Dependencies:** Included by abort paths needing trap primitive.
- **Integration role:** Provides guaranteed crash instruction on i386.
- **Risks / study notes:** `hlt` behavior depends on privilege/handler context but is conventional fatal trap here.

## `sources/base-system/glibc/sysdeps/i386/add_n.S`
- **Purpose:** GMP `__mpn_add_n` limb-vector addition.
- **Key symbols/config:** 8-limb unrolled loop; PIC/non-PIC computed jump into loop body.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`.
- **Integration role:** Big-int core primitive used by libc’s imported mpn routines.
- **Risks / study notes:** Carry/entry-point arithmetic is fragile; computed-jump logic is maintenance-heavy.

## `sources/base-system/glibc/sysdeps/i386/addmul_1.S`
- **Purpose:** GMP `__mpn_addmul_1` (multiply-add one limb across vector).
- **Key symbols/config:** `mull`, carry propagation in `%ebp`, reverse-index loop.
- **Dependencies:** i386 calling convention + `asm-syntax.h`.
- **Integration role:** Used by multi-precision arithmetic internals.
- **Risks / study notes:** Register allocation is tight; wrong carry handling corrupts high limbs silently.

## `sources/base-system/glibc/sysdeps/i386/asm-syntax.h`
- **Purpose:** Normalizes assembler syntax macros.
- **Key symbols/config:** `ALIGN(log) .align 1<<log`, `L(body) .L##body`.
- **Dependencies:** Included by many i386 asm sources.
- **Integration role:** Keeps labels/alignment portable across imported GMP-style asm.
- **Risks / study notes:** Macro changes ripple to nearly all i386 assembly.

## `sources/base-system/glibc/sysdeps/i386/backtrace.c`
- **Purpose:** i386 `backtrace` implementation with unwind-first, frame-pointer fallback.
- **Key symbols/config:** `trace_arg`, `backtrace_helper`, `__libc_stack_end`, `%ebp` as DWARF reg 5.
- **Dependencies:** `unwind-link.h`, libgcc unwinder hooks.
- **Integration role:** Runtime stack tracing for execinfo.
- **Risks / study notes:** Fallback assumes frame pointers and valid stack bounds; corrupted frames can truncate output.

## `sources/base-system/glibc/sysdeps/i386/bsd-_setjmp.S`
- **Purpose:** `_setjmp` variant (no signal mask save) on i386.
- **Key symbols/config:** saves `BX/SI/DI/BP/SP/PC`, `JB_SIZE` mask marker zero, pointer mangling.
- **Dependencies:** `jmpbuf-offsets.h`, `pointer_guard.h`.
- **Integration role:** Fast non-signal-preserving checkpoint for BSD API.
- **Risks / study notes:** Must remain tail-call-safe semantics for longjmp correctness.

## `sources/base-system/glibc/sysdeps/i386/bsd-setjmp.S`
- **Purpose:** BSD `setjmp` variant that saves signal mask (`sigsetjmp(...,1)` path).
- **Key symbols/config:** same jmpbuf save set plus call to `__sigjmp_save`.
- **Dependencies:** probe macros, pointer guard, `__sigjmp_save`.
- **Integration role:** Compatibility entrypoint with signal-mask semantics.
- **Risks / study notes:** PLT-avoidance comment is crucial; call style must not break unwinding assumptions.

## `sources/base-system/glibc/sysdeps/i386/configure`
- **Purpose:** Generated i386 configure fragment (policy + feature checks).
- **Key symbols/config:** CET forbidden; plain `i386` host rejected; CAS inlining check; static PIE linker check; `-mfentry` probes; `NO_HIDDEN_EXTERN_FUNC_IN_PIE`.
- **Dependencies:** compiler/linker behavior, readelf, autoconf cache vars.
- **Integration role:** Blocks unsupported/unsafe toolchain/CPU configurations.
- **Risks / study notes:** Reject logic encodes hard deprecation policy; build failures here are expected guardrails.

## `sources/base-system/glibc/sysdeps/i386/configure.ac`
- **Purpose:** Source autoconf logic behind i386 configure checks.
- **Key symbols/config:** `LIBC_COMPILER_BUILTIN_INLINED`, static PIE GOT test, `LIBC_TRY_CC_AND_TEST_CC_OPTION([-mfentry])`.
- **Dependencies:** glibc autoconf macros.
- **Integration role:** Declarative policy and generated-config variable export.
- **Risks / study notes:** Must stay in sync with generated `configure`; policy drift can break ports unexpectedly.

## `sources/base-system/glibc/sysdeps/i386/crti.S`
- **Purpose:** Prologue portions for `.init` and `.fini` sections (`_init`, `_fini`).
- **Key symbols/config:** optional `PREINIT_FUNCTION` (`__gmon_start__`), PIC `LOAD_PIC_REG`.
- **Dependencies:** linker init/fini semantics, crtn epilogues.
- **Integration role:** Startup/teardown glue for constructors/destructors.
- **Risks / study notes:** Stack alignment and PIC register setup are ABI-critical.

## `sources/base-system/glibc/sysdeps/i386/crtn.S`
- **Purpose:** Epilogues matching `crti.S` init/fini prologues.
- **Key symbols/config:** restore stack (`addl $8`), pop `%ebx`, `ret`.
- **Dependencies:** paired with `crti.S`.
- **Integration role:** Completes init/fini function bodies emitted by linker concatenation.
- **Risks / study notes:** Must match prologue exactly; mismatch corrupts startup/teardown flow.

## `sources/base-system/glibc/sysdeps/i386/dl-fixup-attribute.h`
- **Purpose:** Calling-convention attribute for dynamic linker lazy fixup callbacks.
- **Key symbols/config:** `DL_ARCH_FIXUP_ATTRIBUTE` as `regparm(3), stdcall, unused` when not `PROF`.
- **Dependencies:** rtld fixup prototypes.
- **Integration role:** Ensures resolver ABI matches trampoline register passing.
- **Risks / study notes:** Profiling path disables attribute due to `_mcount` clobber concerns.

## `sources/base-system/glibc/sysdeps/i386/dl-irel.h`
- **Purpose:** Static i386 IFUNC relocation helpers.
- **Key symbols/config:** `ELF_MACHINE_IREL=1`, `elf_ifunc_invoke`, `elf_irel` handling `R_386_IRELATIVE`.
- **Dependencies:** ELF relocation types, `__libc_fatal`.
- **Integration role:** Resolves indirect relocations in static binaries.
- **Risks / study notes:** Unexpected relocation type is fatal by design.

## `sources/base-system/glibc/sysdeps/i386/dl-machine-rel.h`
- **Purpose:** Declares i386 relocation format traits.
- **Key symbols/config:** `ELF_MACHINE_NO_RELA=1`, `ELF_MACHINE_PLT_REL=1`, `PLTREL ElfW(Rel)`.
- **Dependencies:** dynamic linker relocation core.
- **Integration role:** Selects REL (not RELA) relocation pipeline.
- **Risks / study notes:** File header comment says “ARM version” (stale typo), but macros are i386-specific.

## `sources/base-system/glibc/sysdeps/i386/dl-machine.h`
- **Purpose:** Main i386 dynamic loader machine backend (startup + relocation logic).
- **Key symbols/config:** `ELF_MACHINE_NAME`, `RTLD_START`, PLT/GOT runtime setup, full `elf_machine_rel` switch incl TLS/IFUNC/COPY, lazy relocation path, audit hook names.
- **Dependencies:** `tls.h`, `dl-tlsdesc.h`, `dl-static-tls.h`, link_map internals, relocation constants.
- **Integration role:** Core architecture glue for ld.so behavior on i386.
- **Risks / study notes:** Highest-risk file; small ABI/reloc mistakes cause loader crashes or subtle symbol resolution bugs.

## `sources/base-system/glibc/sysdeps/i386/dl-procinfo.c`
- **Purpose:** i386 processor capability data inclusion layer.
- **Key symbols/config:** delegates to `sysdeps/x86/dl-procinfo.c`; macro-controlled declaration/definition modes.
- **Dependencies:** shared x86 procinfo source.
- **Integration role:** Reuses x86 feature-name tables for i386 runtime diagnostics/selection.
- **Risks / study notes:** Macro mode misuse can break declarations vs initializers.

## `sources/base-system/glibc/sysdeps/i386/dl-tls-get-addr.c`
- **Purpose:** IFUNC selector for `___tls_get_addr` variant by CPU state-save support.
- **Key symbols/config:** selects `fnsave/fxsave/xsave/xsavec`; exposes GNU vs Sun TLS ABI bridge (`__tls_get_addr` wrapper).
- **Dependencies:** CPU feature discovery (`__get_cpu_features`), IFUNC macros.
- **Integration role:** Routes TLS resolver to safe/optimal register-preservation implementation.
- **Risks / study notes:** Wrong selector can clobber caller vector/FPU state.

## `sources/base-system/glibc/sysdeps/i386/dl-tls.h`
- **Purpose:** i386 TLS ABI definitions for dynamic linker.
- **Key symbols/config:** `tls_index`, `TLS_DTV_OFFSET`, `TLS_TP_OFFSET`, regparm(1) declaration for `___tls_get_addr`.
- **Dependencies:** TLS runtime internals, shared/rtld build conditionals.
- **Integration role:** Defines calling convention and data layout used by TLS reloc paths.
- **Risks / study notes:** Calling convention mismatch is catastrophic at runtime.

## `sources/base-system/glibc/sysdeps/i386/dl-tlsdesc-dynamic.h`
- **Purpose:** Assembly body template for dynamic TLS descriptor resolver.
- **Key symbols/config:** fast path checks generation/module DTV, fallback includes `tls-get-addr-wrapper.h`.
- **Dependencies:** `tlsdesc` offset macros from generated symbols, `%gs` thread pointer layout.
- **Integration role:** Provides per-variant `_dl_tlsdesc_dynamic_*` implementations.
- **Risks / study notes:** Must preserve call-clobbered registers and stack alignment exactly.

## `sources/base-system/glibc/sysdeps/i386/dl-tlsdesc.S`
- **Purpose:** TLS descriptor entry implementations and variant instantiations.
- **Key symbols/config:** `_dl_tlsdesc_return`, `_dl_tlsdesc_undefweak`, and shared builds of dynamic resolvers via template includes.
- **Dependencies:** `tlsdesc.h`, `dl-tlsdesc-dynamic.h`.
- **Integration role:** Runtime execution endpoints for `R_386_TLS_DESC`.
- **Risks / study notes:** Incorrect TP arithmetic breaks all TLS descriptor accesses.

## `sources/base-system/glibc/sysdeps/i386/dl-tlsdesc.h`
- **Purpose:** Types/prototypes for i386 TLS descriptors.
- **Key symbols/config:** `struct tlsdesc { entry(regparm1), arg; }`, `tlsdesc_dynamic_arg`, resolver prototypes.
- **Dependencies:** `ptrdiff_t`, `link_map`, shared-mode declarations.
- **Integration role:** Shared contract between relocation code and descriptor trampolines.
- **Risks / study notes:** Binary layout is ABI; do not reorder fields.

## `sources/base-system/glibc/sysdeps/i386/dl-trampoline.S`
- **Purpose:** PLT runtime resolver trampolines (`_dl_runtime_resolve`, `_dl_runtime_profile`).
- **Key symbols/config:** register save/restore discipline, profile/audit stack-frame reshaping, `La_i86_retval` handling with x87 `fstpt/fldt`.
- **Dependencies:** `_dl_fixup`, `_dl_profile_fixup`, audit hooks, generated offsets (`link-defines.sym`).
- **Integration role:** Transition from unresolved PLT entries to resolved function calls.
- **Risks / study notes:** Extremely ABI-sensitive; mistakes affect every first-call PLT resolution and auditing.

## `sources/base-system/glibc/sysdeps/i386/gccframe.h`
- **Purpose:** i386 unwind frame constants and RFIB helper.
- **Key symbols/config:** `DWARF_FRAME_REGISTERS 17`, `CRT_GET_RFIB_DATA` via `%ebx`.
- **Dependencies:** generic `gccframe.h`.
- **Integration role:** Supports correct unwind info interpretation.
- **Risks / study notes:** Register-count mismatch can break unwinding/tooling.

## `sources/base-system/glibc/sysdeps/i386/i386-mcount.S`
- **Purpose:** Non-clobbering profiling entrypoints `_mcount` and `__fentry__`.
- **Key symbols/config:** saves `%eax/%ecx/%edx`, calls `__mcount_internal`, weak alias `mcount`.
- **Dependencies:** profiling builds, gmon internals.
- **Integration role:** Enables `-pg`/`-mfentry` instrumentation while preserving regparm-sensitive ABI.
- **Risks / study notes:** Register preservation is the core contract; any drift breaks profiled binaries.

## `sources/base-system/glibc/sysdeps/i386/isa.h`
- **Purpose:** Sets minimum ISA level for this subport.
- **Key symbols/config:** `MINIMUM_ISA 486`.
- **Dependencies:** x86 ISA selection logic.
- **Integration role:** Enforces baseline beyond deprecated 386.
- **Risks / study notes:** Must align with configure deprecation checks.

## `sources/base-system/glibc/sysdeps/i386/jmpbuf-offsets.h`
- **Purpose:** Canonical i386 `__jmp_buf` slot indices.
- **Key symbols/config:** `JB_BX..JB_PC`, `JB_SIZE 24`.
- **Dependencies:** setjmp/longjmp asm and unwind helpers.
- **Integration role:** Shared ABI map for saved context.
- **Risks / study notes:** Offset changes require coordinated ABI transition (normally impossible).

## `sources/base-system/glibc/sysdeps/i386/jmpbuf-unwind.h`
- **Purpose:** Helpers to test whether a jmp target unwinds past a frame.
- **Key symbols/config:** `_JMPBUF_UNWINDS*` macros, `_jmpbuf_sp` with `PTR_DEMANGLE`, `__libc_unwind_longjmp`.
- **Dependencies:** unwind API, pointer guard.
- **Integration role:** Integrates setjmp state with exception/unwind logic.
- **Risks / study notes:** Incorrect demangling/comparisons can mis-handle cleanup unwinding.

## `sources/base-system/glibc/sysdeps/i386/link-defines.sym`
- **Purpose:** Generates assembler constants for audit register/retval layouts.
- **Key symbols/config:** `LONG_DOUBLE_SIZE`, `LR_*`, `LRV_*` offsets/sizes.
- **Dependencies:** `link.h`, `offsetof`, build-time gen-as-const process.
- **Integration role:** Keeps asm trampolines synchronized with C structs.
- **Risks / study notes:** Prevents hardcoded offset drift; regenerate when struct layouts change.

## `sources/base-system/glibc/sysdeps/i386/lshift.S`
- **Purpose:** GMP `__mpn_lshift` limb left-shift.
- **Key symbols/config:** `shldl` carry propagation, odd/even loop split, returns carry limb in `%eax`.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`.
- **Integration role:** Multi-precision shift primitive.
- **Risks / study notes:** Shift-count and boundary cases are easy bug points.

## `sources/base-system/glibc/sysdeps/i386/machine-gmon.h`
- **Purpose:** i386 profiling declarations/macros for gmon C code.
- **Key symbols/config:** `mcount_internal` as hidden regparm(2), `_MCOUNT_DECL`, `MCOUNT` empty.
- **Dependencies:** `sysdep.h`, gmon internals.
- **Integration role:** Ensures C-side profiling hooks match asm entry ABI.
- **Risks / study notes:** Namespace remapping avoids symbol pollution.

## `sources/base-system/glibc/sysdeps/i386/malloc-alignment.h`
- **Purpose:** Defines malloc alignment on i386.
- **Key symbols/config:** `MALLOC_ALIGNMENT 16`.
- **Dependencies:** malloc internals.
- **Integration role:** Guarantees ABI-friendly returned pointer alignment (incl SSE-friendly).
- **Risks / study notes:** Alignment regressions can break code assuming 16-byte alignment.

## `sources/base-system/glibc/sysdeps/i386/math-use-builtins-ffs.h`
- **Purpose:** Builtin preference toggles for ffs variants.
- **Key symbols/config:** `USE_FFS_BUILTIN 1`, `USE_FFSLL_BUILTIN 0`.
- **Dependencies:** math/bitops build-time selection.
- **Integration role:** Chooses compiler builtin use by type width.
- **Risks / study notes:** Reflects 32-bit target optimization tradeoff.

## `sources/base-system/glibc/sysdeps/i386/memchr.S`
- **Purpose:** Optimized `memchr` for i386.
- **Key symbols/config:** alignment peel + magic-constant zero-byte detection (`0xfefefeff`), 16-byte unrolled scanning.
- **Dependencies:** asm helper macros.
- **Integration role:** Core libc byte-search primitive.
- **Risks / study notes:** Bit-hack logic is dense; correctness depends on exact carry semantics.

## `sources/base-system/glibc/sysdeps/i386/memcmp.S`
- **Purpose:** `memcmp` via `repe cmpsb`.
- **Key symbols/config:** carry-to-`{-1,0,1}` conversion, aliases `bcmp` and `__memcmpeq`.
- **Dependencies:** string ABI, direction flag convention.
- **Integration role:** Fundamental memory comparison path.
- **Risks / study notes:** Returns only sign, not numeric difference; intentional but easy to misread.

## `sources/base-system/glibc/sysdeps/i386/memcopy.h`
- **Purpose:** i386 inline asm macros for forward/backward byte/word copy.
- **Key symbols/config:** `BYTE_COPY_*`, `WORD_COPY_*`, explicit `cld/std` handling.
- **Dependencies:** generic `memcopy.h`.
- **Integration role:** Shared lower-level copy operations used by generic implementations.
- **Risks / study notes:** DF must always be restored (`cld`) to preserve ABI expectations.

## `sources/base-system/glibc/sysdeps/i386/memcpy.S`
- **Purpose:** REP-based implementation template for `memcpy`/`memmove`/`mempcpy`.
- **Key symbols/config:** optional overlap backward path (`USE_AS_MEMMOVE`), checked entry in shared libc.
- **Dependencies:** `sysdep.h`, macro wrappers.
- **Integration role:** Single source reused by multiple APIs for consistency.
- **Risks / study notes:** Correct overlap branch is memmove-critical; template macros must be consistent.

## `sources/base-system/glibc/sysdeps/i386/memcpy_chk.S`
- **Purpose:** Static-lib (`!SHARED`) checked wrapper for `__memcpy_chk`.
- **Key symbols/config:** bounds compare then `__chk_fail` or jump to `memcpy`.
- **Dependencies:** fortify runtime path.
- **Integration role:** Avoids pulling `__chk_fail` into static `memcpy` object unnecessarily.
- **Risks / study notes:** Intentional split reduces linkage bloat.

## `sources/base-system/glibc/sysdeps/i386/memmove.S`
- **Purpose:** Instantiates `memcpy.S` as `memmove`.
- **Key symbols/config:** `#define USE_AS_MEMMOVE`, symbol renames.
- **Dependencies:** `memcpy.S` template.
- **Integration role:** Reuse with overlap-safe behavior enabled.
- **Risks / study notes:** Behavior entirely inherits template correctness.

## `sources/base-system/glibc/sysdeps/i386/memmove_chk.S`
- **Purpose:** Static checked wrapper for `__memmove_chk`.
- **Key symbols/config:** same bounds guard pattern then jump to `memmove`.
- **Dependencies:** fortify + `asm-syntax.h`.
- **Integration role:** static-lib checked entry separation.
- **Risks / study notes:** Contains `libc_hidden_builtin_def (MEMMOVE_CHK)` macro usage; verify macro expansion in context.

## `sources/base-system/glibc/sysdeps/i386/mempcpy.S`
- **Purpose:** Instantiates `memcpy.S` as `__mempcpy` returning end pointer.
- **Key symbols/config:** `USE_AS_MEMPCPY`, weak alias `mempcpy`.
- **Dependencies:** template logic in `memcpy.S`.
- **Integration role:** Efficient copy-with-end-pointer primitive.
- **Risks / study notes:** Return semantics rely on template adding `n` to destination.

## `sources/base-system/glibc/sysdeps/i386/mempcpy_chk.S`
- **Purpose:** Static checked wrapper for `__mempcpy_chk`.
- **Key symbols/config:** bounds check then hidden jump to `__mempcpy`.
- **Dependencies:** fortify runtime.
- **Integration role:** static checked API split.
- **Risks / study notes:** Hidden jump avoids PLT overhead inside libc.

## `sources/base-system/glibc/sysdeps/i386/memset.S`
- **Purpose:** REP STOSB `memset` (+ shared `__memset_chk` front).
- **Key symbols/config:** preserves `%edi`, zero-extends fill byte, returns original dest.
- **Dependencies:** sysdep macros.
- **Integration role:** Core memory set primitive.
- **Risks / study notes:** Byte-wise REP implementation favors simplicity; performance depends on CPU microcode.

## `sources/base-system/glibc/sysdeps/i386/memset_chk.S`
- **Purpose:** Static checked wrapper for `__memset_chk`.
- **Key symbols/config:** size compare and branch to `__chk_fail` or `memset`.
- **Dependencies:** fortify checks.
- **Integration role:** separate static-object checked entry.
- **Risks / study notes:** Standard wrapper, low logic risk.

## `sources/base-system/glibc/sysdeps/i386/mul_1.S`
- **Purpose:** GMP `__mpn_mul_1` limb-vector multiply by single limb.
- **Key symbols/config:** reverse loop, `%ebp` carry, returns high carry in `%eax`.
- **Dependencies:** mpn ABI conventions.
- **Integration role:** building block for big-integer multiplication.
- **Risks / study notes:** Carry propagation and indexing are critical.

## `sources/base-system/glibc/sysdeps/i386/preconfigure`
- **Purpose:** Preconfigure machine canonicalization.
- **Key symbols/config:** maps `i[4567]86` to `base_machine=i386`, `machine=i386/$machine`.
- **Dependencies:** glibc configure framework.
- **Integration role:** routes CPU variants into shared i386 sysdeps subtree.
- **Risks / study notes:** Affects sysdeps resolution path early.

## `sources/base-system/glibc/sysdeps/i386/rawmemchr.S`
- **Purpose:** Optimized `rawmemchr` (unbounded search) implementation.
- **Key symbols/config:** same magic-byte scanning family as `memchr` but no length checks.
- **Dependencies:** alignment-safe scanning assumptions.
- **Integration role:** fast primitive used by higher-level string ops.
- **Risks / study notes:** Requires guaranteed terminator/presence by contract; otherwise UB as expected.

## `sources/base-system/glibc/sysdeps/i386/rshift.S`
- **Purpose:** GMP `__mpn_rshift` limb right-shift.
- **Key symbols/config:** `shrdl` propagation, reverse-direction writes, carry return.
- **Dependencies:** asm macros and mpn conventions.
- **Integration role:** multiprecision normalization primitive.
- **Risks / study notes:** End-limb handling and carry extraction are subtle.

## `sources/base-system/glibc/sysdeps/i386/setfpucw.c`
- **Purpose:** Sets x87 control word and mirrors relevant state to SSE `MXCSR`.
- **Key symbols/config:** preserves reserved bits, maps rounding/exception masks, `CPU_FEATURE_USABLE(SSE)`.
- **Dependencies:** `fpu_control.h`, `fenv.h`, cpu feature infra.
- **Integration role:** process/thread FP environment initialization and updates.
- **Risks / study notes:** Incorrect bit mapping causes inconsistent x87 vs SSE FP behavior.

## `sources/base-system/glibc/sysdeps/i386/setjmp.S`
- **Purpose:** `__sigsetjmp` implementation on i386.
- **Key symbols/config:** saves callee state + mangled SP/PC; rtld short path returns 0; otherwise tail-jumps to `__sigjmp_save`.
- **Dependencies:** jmpbuf offsets, pointer guard, probes.
- **Integration role:** base nonlocal-jump checkpoint used by setjmp family.
- **Risks / study notes:** Tail-jump semantics are required to avoid extra frame contamination.

## `sources/base-system/glibc/sysdeps/i386/stackguard-macros.h`
- **Purpose:** Accessors for stack and pointer canaries in TCB via `%gs`.
- **Key symbols/config:** `STACK_CHK_GUARD`, `POINTER_CHK_GUARD`.
- **Dependencies:** `tcbhead_t` layout and segment-based TLS.
- **Integration role:** hardening primitives for SSP and pointer guard.
- **Risks / study notes:** Tight coupling to thread descriptor layout.

## `sources/base-system/glibc/sysdeps/i386/stackinfo.h`
- **Purpose:** i386 stack characteristics and SP helper macros.
- **Key symbols/config:** `_STACK_GROWS_DOWN`, default exec stack perms, inline asm `stackinfo_get_sp/sub_sp`.
- **Dependencies:** ELF/VM permission macros.
- **Integration role:** used by alloca/accounting and stack policy defaults.
- **Risks / study notes:** `DEFAULT_STACK_PROT_PERMS` executable default is legacy-sensitive.

## `sources/base-system/glibc/sysdeps/i386/start.S`
- **Purpose:** ELF i386 process entry `_start`.
- **Key symbols/config:** stack argument extraction, 16-byte align before `__libc_start_main`, PIC/non-PIC main pointer setup, `_fp_hw`, `__data_start`.
- **Dependencies:** ABI startup contract, libc start internals.
- **Integration role:** first user-space libc code before `main`.
- **Risks / study notes:** Any calling-sequence drift here bricks program startup.

## `sources/base-system/glibc/sysdeps/i386/stpcpy.S`
- **Purpose:** Optimized `__stpcpy`.
- **Key symbols/config:** 4-byte unrolled copy with addressing trick (`src-dest` delta), returns pointer to written NUL.
- **Dependencies:** i386 asm calling convention.
- **Integration role:** string copy primitive used by many higher layers.
- **Risks / study notes:** Loop arithmetic is compact but non-obvious; hard to modify safely.

## `sources/base-system/glibc/sysdeps/i386/stpncpy.S`
- **Purpose:** Optimized `__stpncpy` with bounded copy and NUL fill.
- **Key symbols/config:** unrolled loop + tail handling; post-NUL zero-fill path.
- **Dependencies:** string ABI semantics for `stpncpy`.
- **Integration role:** bounded string copy primitive.
- **Risks / study notes:** Correct counter adjustments around early NUL are easy to break.

## `sources/base-system/glibc/sysdeps/i386/strcat.S`
- **Purpose:** Optimized `strcat`.
- **Key symbols/config:** destination end scan via magic-bit NUL detection, then aligned/unrolled source copy.
- **Dependencies:** shared magic-constant scanning idiom.
- **Integration role:** append primitive in libc string set.
- **Risks / study notes:** Complex two-phase scan/copy; correctness relies on exact NUL detection and pointer math.

## `sources/base-system/glibc/sysdeps/i386/strchr.S`
- **Purpose:** Optimized `strchr`.
- **Key symbols/config:** alignment peel, dual detection for target byte and NUL using XOR+magic strategy.
- **Dependencies:** asm-syntax macros and i386 alignment assumptions.
- **Integration role:** central char-search primitive.
- **Risks / study notes:** Dual-condition logic is subtle; can regress on edge bytes if edited carelessly.

## `sources/base-system/glibc/sysdeps/i386/strchrnul.S`
- **Purpose:** Optimized `__strchrnul` (find char or terminal NUL).
- **Key symbols/config:** similar to `strchr` but return-on-NUL path instead of NULL.
- **Dependencies:** same magic scanning family.
- **Integration role:** internal helper for parsing/tokenization routines.
- **Risks / study notes:** Must preserve exact return semantics differences from `strchr`.

## `sources/base-system/glibc/sysdeps/i386/strcspn.S`
- **Purpose:** `strcspn` via stack-allocated 256-byte lookup table.
- **Key symbols/config:** huge unrolled table zero-init and stopset marking; 4-byte scan loop.
- **Dependencies:** stack availability and byte-index table logic.
- **Integration role:** fast reject-set span computation.
- **Risks / study notes:** Very large manual unroll hurts maintainability; stack frame size fixed at +256 bytes.

## `sources/base-system/glibc/sysdeps/i386/string-inlines.c`
- **Purpose:** Compatibility shims for old i386 `bits/string.h` inline helper symbols.
- **Key symbols/config:** many `__old_*` wrappers + `compat_symbol` exports for `GLIBC_2.1.1`.
- **Dependencies:** shlib compatibility framework, modern libc functions.
- **Integration role:** keeps old binaries linking/running with historical symbol names/signatures.
- **Risks / study notes:** Compatibility-only; accidental removal breaks legacy ABI.

## `sources/base-system/glibc/sysdeps/i386/string-opthr.h`
- **Purpose:** Threshold tuning for unrolled word-string loops.
- **Key symbols/config:** `OP_T_THRES 8`.
- **Dependencies:** generic string algorithm heuristics.
- **Integration role:** influences crossover point for optimized word access.
- **Risks / study notes:** Microarchitecture-sensitive; may be suboptimal on modern cores but ABI-neutral.

## `sources/base-system/glibc/sysdeps/i386/strlen.S`
- **Purpose:** Optimized assembly `strlen`.
- **Key symbols/config:** alignment peel + 16-byte unrolled magic-NUL scanning, instruction-size alignment tricks.
- **Dependencies:** i386 carry semantics and alignment behavior.
- **Integration role:** hot-path primitive.
- **Risks / study notes:** Highly tuned layout comments indicate branch/pipeline sensitivity.

## `sources/base-system/glibc/sysdeps/i386/strlen.c`
- **Purpose:** Alternate C+inline-asm `strlen` using `repnz scasb`.
- **Key symbols/config:** returns `-2-cnt` after scan.
- **Dependencies:** x86 string instruction semantics.
- **Integration role:** likely fallback/variant source; still exports hidden builtin def.
- **Risks / study notes:** Multiple `strlen` sources imply build-selection complexity worth tracing.

## `sources/base-system/glibc/sysdeps/i386/strpbrk.S`
- **Purpose:** `strpbrk` via 256-byte membership table (similar skeleton to `strcspn`).
- **Key symbols/config:** table build from stopset, scan until hit or NUL, return pointer/NULL.
- **Dependencies:** stack table logic.
- **Integration role:** fast any-of-set character finder.
- **Risks / study notes:** Same maintainability concerns as `strcspn`/`strspn` giant unrolled prologue.

## `sources/base-system/glibc/sysdeps/i386/strrchr.S`
- **Purpose:** Optimized `strrchr` tracking last match while scanning to NUL.
- **Key symbols/config:** magic-NUL and magic-target detection combined; stores candidate pointer in `%eax`.
- **Dependencies:** complex control-flow labels and alignment tricks.
- **Integration role:** reverse-find primitive in libc.
- **Risks / study notes:** Most complex of char-search asm files; bug risk high if refactored.

## `sources/base-system/glibc/sysdeps/i386/strspn.S`
- **Purpose:** `strspn` via 256-byte accept-set table.
- **Key symbols/config:** unrolled table init, test-by-membership loop.
- **Dependencies:** same pattern as `strcspn`.
- **Integration role:** prefix-accept span primitive.
- **Risks / study notes:** Large stack temp and unrolled boilerplate make auditing tedious.

## `sources/base-system/glibc/sysdeps/i386/sub_n.S`
- **Purpose:** GMP `__mpn_sub_n` limb-vector subtraction.
- **Key symbols/config:** 8-limb unroll with computed jump and borrow propagation via `sbb`.
- **Dependencies:** asm syntax helpers.
- **Integration role:** big-int subtraction primitive.
- **Risks / study notes:** Similar computed-jump fragility as `add_n`.

## `sources/base-system/glibc/sysdeps/i386/submul_1.S`
- **Purpose:** GMP `__mpn_submul_1` (multiply vector by limb and subtract).
- **Key symbols/config:** `mull`, borrow/carry chain via `%ebp`.
- **Dependencies:** i386 mpn ABI.
- **Integration role:** core bignum operation for division/mod algorithms.
- **Risks / study notes:** Arithmetic carry/borrow correctness is critical and hard to test exhaustively.

## `sources/base-system/glibc/sysdeps/i386/symbol-hacks.h`
- **Purpose:** Symbol-manipulation workaround includes for i386.
- **Key symbols/config:** includes `divdi3-symbol-hacks.h` then `#include_next "symbol-hacks.h"`.
- **Dependencies:** wordsize-32 symbol hack layer.
- **Integration role:** ensures 64-bit division helper symbol handling on 32-bit ABI.
- **Risks / study notes:** Include ordering matters.

## `sources/base-system/glibc/sysdeps/i386/sysdep.h`
- **Purpose:** i386 assembler/C sysdep macro layer.
- **Key symbols/config:** `CET_ENABLED 0`, entry/profiling macros, PIC thunk generation (`GET_PC_THUNK`), `JUMPTARGET`/`SYSCALL_PIC_SETUP`.
- **Dependencies:** `sysdeps/x86/sysdep.h`, assembler and C compilation paths.
- **Integration role:** foundational macro contract for almost all i386 asm files.
- **Risks / study notes:** Central coupling point; any macro change can have repository-wide effects.

## `sources/base-system/glibc/sysdeps/i386/tls-get-addr-wrapper.h`
- **Purpose:** Shared assembly wrapper logic to save/restore FP/SIMD state around `___tls_get_addr_internal`.
- **Key symbols/config:** `USE_FNSAVE/FXSAVE/XSAVE/XSAVEC`, `REGISTER_SAVE_AREA`, stack realign handling.
- **Dependencies:** CPU feature offsets, `DL_RUNTIME_RESOLVE_REALIGN_STACK`, thread-local ABI.
- **Integration role:** Included by TLS resolver and TLSDESC dynamic resolver templates.
- **Risks / study notes:** State-save path must match CPU capabilities and alignment exactly; very failure-prone.

## `sources/base-system/glibc/sysdeps/i386/tls_get_addr.S`
- **Purpose:** Instantiates multiple shared-library `___tls_get_addr` wrappers.
- **Key symbols/config:** emits fnsave/fxsave/xsave/xsavec variants by macro inclusion.
- **Dependencies:** `tls_get_addr.h` template and wrapper include.
- **Integration role:** provides concrete implementations selected by IFUNC.
- **Risks / study notes:** Variant generation must stay coherent with selector in `dl-tls-get-addr.c`.

## `sources/base-system/glibc/sysdeps/i386/tls_get_addr.h`
- **Purpose:** Template body for one `___tls_get_addr` wrapper variant.
- **Key symbols/config:** prologue saves `%ecx/%edx`, includes `tls-get-addr-wrapper.h`, epilogue restores registers.
- **Dependencies:** macro-defined function name and save strategy.
- **Integration role:** DRY template for all TLS resolver variants.
- **Risks / study notes:** Small template with high blast radius across variants.

## `sources/base-system/glibc/sysdeps/i386/tlsdesc.c`
- **Purpose:** i386 override of `_dl_unmap` to free TLS descriptor table on unload.
- **Key symbols/config:** calls `_dl_unmap_segments`; `htab_delete(map->l_mach.tlsdesc_table)` in shared builds.
- **Dependencies:** loader internals, tlsdeschtab hash table.
- **Integration role:** resource cleanup for dynamic TLS descriptor machinery.
- **Risks / study notes:** Missing cleanup would leak per-DSO TLS descriptor state.

## `sources/base-system/glibc/sysdeps/i386/tlsdesc.sym`
- **Purpose:** Generates assembly constants for TLS descriptor offsets.
- **Key symbols/config:** `DTV_OFFSET`, `TLSDESC_ARG`, `TLSDESC_GEN_COUNT/MODID/MODOFF`.
- **Dependencies:** `pthread`/TLS struct layouts at build time.
- **Integration role:** Binds C struct layouts to assembly accessors.
- **Risks / study notes:** Essential for preventing hardcoded-offset ABI drift.

## `sources/base-system/glibc/sysdeps/i386/tst-audit.h`
- **Purpose:** i386 mapping macros for audit test callbacks/types.
- **Key symbols/config:** maps generic names to `la_i86_gnu_*`, `La_i86_regs`, `La_i86_retval`.
- **Dependencies:** rtld-audit ABI headers.
- **Integration role:** lets common test code compile against i386-specific audit ABI.
- **Risks / study notes:** Pure test glue.

## `sources/base-system/glibc/sysdeps/i386/tst-audit3.c`
- **Purpose:** Regression test for preserved registers/return values through audit trampolines.
- **Key symbols/config:** calls `audit1_test` (LL return) and `audit2_test` (float return), expects `30`.
- **Dependencies:** test skeleton and audit modules.
- **Integration role:** validates PLT/audit path correctness on regparm ABI.
- **Risks / study notes:** Good sentinel for subtle trampoline regressions.

## `sources/base-system/glibc/sysdeps/i386/tst-audit3.h`
- **Purpose:** Declarations for test functions using `regparm(3)`.
- **Key symbols/config:** `audit1_test`, `audit2_test`.
- **Dependencies:** compiler support for `regparm`.
- **Integration role:** enforces non-default calling convention in tests.
- **Risks / study notes:** Required to exercise i386-specific register argument passing.

## `sources/base-system/glibc/sysdeps/i386/tst-auditmod3a.c`
- **Purpose:** Test module exporting `audit1_test`/`audit2_test`.
- **Key symbols/config:** regparm(3) arguments validated (`1,2,3`) and returns `30`.
- **Dependencies:** loaded by audit test harness.
- **Integration role:** target functions whose call/return ABI is checked through rtld audit hooks.
- **Risks / study notes:** Simple but critical oracle for argument corruption detection.

## `sources/base-system/glibc/sysdeps/i386/tst-auditmod3b.c`
- **Purpose:** LD_AUDIT module implementation for audit test.
- **Key symbols/config:** implements `la_*` callbacks, `pltenter/pltexit` checks registers and retval packing (`eax/edx`, `st0`).
- **Dependencies:** rtld audit ABI, `tst-audit.h`.
- **Integration role:** verifies dynamic linker preserves register state across auditing/trampoline paths.
- **Risks / study notes:** Tight coupling to i386 audit ABI structs and return conventions.

## `sources/base-system/glibc/sysdeps/i386/tst-ld-sse-use.sh`
- **Purpose:** Test script ensuring i386 `ld.so` object closure avoids xmm/ymm/zmm usage.
- **Key symbols/config:** discovers reachable rtld objects, disassembles, flags SIMD register writes except allowed functions.
- **Dependencies:** `READELF`, `NM`, `OBJDUMP`, `awk`, `ar`.
- **Integration role:** enforces rtld ABI rule from Makefile (`no SSE/MMX in ld.so` paths).
- **Risks / study notes:** Heuristic symbol/object reachability scan may miss unusual linkage patterns; still strong regression guard.

## `sources/base-system/glibc/sysdeps/i386/unwind-arch.h`
- **Purpose:** i386 extras for dynamic loading of libgcc unwinder symbols.
- **Key symbols/config:** enables `UNWIND_LINK_GETIP`, adds `_Unwind_GetGR` pointer in link struct, init/mangle hooks.
- **Dependencies:** unwind-link framework, pointer mangling.
- **Integration role:** provides architecture-specific unwind API wiring used by backtrace/unwind consumers.
- **Risks / study notes:** Missing symbol resolution would break runtime unwinder integration.

