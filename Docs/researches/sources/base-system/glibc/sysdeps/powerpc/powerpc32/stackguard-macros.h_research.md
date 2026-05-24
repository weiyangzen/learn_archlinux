# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/stackguard-macros.h

Source group: `group-002856-551cc4c0efa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/Implies`
- **Purpose/role:** Declares this sysdeps layer as 32-bit PowerPC (`wordsize-32`).
- **Key config/deps:** Pulls in shared `sysdeps/wordsize-32` behavior.
- **Risks/study:** Wrong placement in sysdeps order would silently select incorrect ABI helpers.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/Implies-after`
- **Purpose/role:** Forces PPC32 floating-point ABI selection after base implies resolution.
- **Key config/deps:** IBM 128-bit long double (`ieee754/ldbl-128ibm`), plus `ldbl-opt`, `dbl-64`, `flt-32`.
- **Risks/study:** ABI mismatches here are high impact (long double layout, symbol selection).

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/Makefile`
- **Purpose/role:** PPC32-specific build knobs and per-subdir routine inclusion.
- **Key symbols/config:** `-mhard-float` when `with-fp=yes`; `pic-ccflag=-fpic`; adds `ppc-mcount`, `gprsave/rest*`, `dl-start`, `libgcc-compat`.
- **Deps/integration:** Couples architecture objects into `gmon`, `misc`, `csu`, `elf` subdirs and shared/static splits.
- **Risks/study:** Flag combinations (`soft-fp` vs `hard-float`) and PIC/GOT size assumptions can cause subtle runtime breakage.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/Versions`
- **Purpose/role:** Symbol version map for PPC32-specific exports in `libc`/`libm`.
- **Key symbols/config:** GLIBC_2.0 libgcc helper exports; `__mcount_internal` in GLIBC_2.16 and GLIBC_PRIVATE; `_savegpr*`/`_restgpr*` symbol sets in `libm`.
- **Deps/integration:** Maintains backward ABI for old binaries and profiling/unwind helpers.
- **Risks/study:** Version-script mistakes are ABI regressions; duplicated entries (e.g., `_restgpr0_22`) are worth verifying against upstream intent.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/__longjmp-common.S`
- **Purpose/role:** Core PPC32 `longjmp` state restore path.
- **Key symbols/config:** `__longjmp_symbol`, `JB_*` offsets, optional `PTR_DEMANGLE`/`CHECK_SP`, SystemTap probes (`longjmp`, `longjmp_target`).
- **Deps/integration:** Shared by VMX/non-VMX wrappers; depends on `pointer_guard.h`, `jmpbuf-offsets.h`/`novmxsetjmp.h`.
- **Risks/study:** Pointer mangling and stack-pointer checks are security-critical; offset drift breaks control transfer.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/__longjmp.S`
- **Purpose/role:** Selects/versions VMX and compatibility non-VMX `__longjmp` entry points.
- **Key symbols/config:** `strong_alias(__vmx__longjmp,__longjmp)`, conditional `__novmx__longjmp` via `SHLIB_COMPAT`.
- **Deps/integration:** Includes `__longjmp-common.S` multiple times with different macro contexts.
- **Risks/study:** Multi-include macro plumbing is fragile; wrong symbol versioning breaks old binaries.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/add_n.S`
- **Purpose/role:** `__mpn_add_n` limb-vector addition with carry return.
- **Key symbols/config:** Uses `addc/adde/addze`, unrolled loop tuned for PPC601 alignment behavior.
- **Deps/integration:** Low-level big integer primitive used by GMP-derived internal routines.
- **Risks/study:** Highly micro-architecture-tuned assembly; portability/perf tradeoffs and carry-chain correctness are key.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/addmul_1.S`
- **Purpose/role:** `__mpn_addmul_1` computes `res += s1 * limb`, returns carry.
- **Key symbols/config:** `mullw/mulhwu`, `adde/addze`, CTR loop.
- **Deps/integration:** Multi-precision arithmetic backend.
- **Risks/study:** Carry propagation across multiply-add path must be exact; off-by-one in pointer updates would corrupt limbs.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/bsd-_setjmp.S`
- **Purpose/role:** BSD `_setjmp` wrapper to `sigsetjmp(...,0)` with versioned VMX/non-VMX exports.
- **Key symbols/config:** `__GI__setjmp`, `__vmx_setjmp`, optional `__novmx_setjmp` compat symbol.
- **Deps/integration:** Bridges API contract to architecture-specific `__sigsetjmp` implementations.
- **Risks/study:** Symbol-version matrix must match historical ABI exactly.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/bsd-setjmp.S`
- **Purpose/role:** BSD `setjmp` wrapper to `sigsetjmp(...,1)` with VMX/compat split.
- **Key symbols/config:** `__vmxsetjmp`, `__novmxsetjmp`, aliases to `__setjmp`, `versioned_symbol` for `setjmp`.
- **Deps/integration:** Works with matching `__sigsetjmp` backends.
- **Risks/study:** Incorrect aliasing can alter signal-mask semantics seen by callers.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/compat-ppc-mcount.S`
- **Purpose/role:** Builds GLIBC_2.0 compatibility `_mcount` wrapper from `ppc-mcount.S`.
- **Key symbols/config:** Defines `_mcount` as `__compat_mcount`, exports via `compat_symbol`.
- **Deps/integration:** Tied to `SHLIB_COMPAT(libc, GLIBC_2_0, GLIBC_2_15)`.
- **Risks/study:** Profiling ABI compatibility; wrong section/version tags can break gprof tooling for old binaries.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/configure`
- **Purpose/role:** Generated configure fragment for PPC32.
- **Key symbols/config:** Emits `#define HIDDEN_VAR_NEEDS_DYNAMIC_RELOC 1`.
- **Deps/integration:** Consumed by glibc build to adjust hidden-variable relocation behavior.
- **Risks/study:** Generated file; edits belong in `configure.ac`, not here.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/configure.ac`
- **Purpose/role:** Source configure fragment defining PPC32 relocation quirk macro.
- **Key symbols/config:** `AC_DEFINE(HIDDEN_VAR_NEEDS_DYNAMIC_RELOC)`.
- **Deps/integration:** Feeds autoconf generation used by above `configure`.
- **Risks/study:** Misdefining this can break hidden symbol access in shared builds.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/crti.S`
- **Purpose/role:** Prologue stubs for `.init` and `.fini` (`_init`, `_fini`) on PPC.
- **Key symbols/config:** Optional weak `PREINIT_FUNCTION` call (`__gmon_start__`), GOT setup via `SETUP_GOT_ACCESS`.
- **Deps/integration:** Paired with `crtn.S`; used in CRT startup/finalization sequence and DT_INIT/DT_FINI emission.
- **Risks/study:** Stack/LR prologue must match `crtn.S` epilogue exactly.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/crtn.S`
- **Purpose/role:** Epilogues for `.init`/`.fini` started by `crti.S`.
- **Key symbols/config:** Restores `lr`, `r30`, stack frame, returns.
- **Deps/integration:** Linked into CRT objects to close init/fini functions.
- **Risks/study:** Any mismatch with `crti.S` frame layout causes startup/teardown crashes.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/dl-dtprocnum.h`
- **Purpose/role:** Defines count of processor-specific dynamic tags for PPC.
- **Key symbols/config:** `DT_THISPROCNUM DT_PPC_NUM`.
- **Deps/integration:** Used by dynamic linker tag table sizing/indexing.
- **Risks/study:** Incorrect tag count can misparse `.dynamic`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/dl-irel.h`
- **Purpose/role:** Static IFUNC relocation helpers for PPC32.
- **Key symbols/config:** `ELF_MACHINE_IRELA=1`, `elf_ifunc_invoke`, `elf_irela` handling `R_PPC_IRELATIVE`.
- **Deps/integration:** Called in static binary relocation path; uses `GLRO(dl_hwcap)`.
- **Risks/study:** Any unexpected reloc type is fatal; IFUNC resolver call ABI must remain exact.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/dl-machine.c`
- **Purpose/role:** Core PPC32 dynamic-linker machine logic: preferred mapping, PLT setup/fixup, relocation execution.
- **Key symbols/config:** PLT opcode builders, cache coherency macros (`dcbst/icbi/isync`), `__elf_machine_runtime_setup`, `__elf_machine_fixup_plt`, `__process_machine_rela`.
- **Deps/integration:** Works with `link_map`, `DT_*`, relocation enums, TLS macros; updates executable PLT code at runtime.
- **Risks/study:** High-risk self-modifying code + cache sync ordering; relocation overflow handling and TLS fast-path correctness are critical.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/dl-machine.h`
- **Purpose/role:** PPC32 dynamic-loader inline policy/entry points.
- **Key symbols/config:** host match (`EM_PPC`), GOT/load-address discovery, relocation classing, runtime/fixup wrappers, TLS relocation handling, audit hook names.
- **Deps/integration:** Central header glued into rtld relocation engine with `RESOLVE_MAP` paths.
- **Risks/study:** Complex conditional paths (old/new PLT, bootstrap/shared/static TLS) are easy regression points.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/dl-start.S`
- **Purpose/role:** ld.so entry `_start` for PPC32 and handoff to program entry.
- **Key symbols/config:** Calls `_dl_start`, `_dl_init`, builds argc/argv/envp/auxv arguments, sets `_dl_fini`.
- **Deps/integration:** Part of rtld bootstrap before user `_start`; uses GOT and `_rtld_local` globals.
- **Risks/study:** Early-stack protocol and register ABI are unforgiving; mistakes break all dynamic executables.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/dl-trampoline.S`
- **Purpose/role:** PLT resolution trampolines (`_dl_runtime_resolve`, optional `_dl_prof_resolve`).
- **Key symbols/config:** Saves/restores caller GPR/CR/LR (and FPRs for profiling), calls `_dl_fixup`/`_dl_profile_fixup`.
- **Deps/integration:** Invoked by lazy PLT entries synthesized in `dl-machine.c`.
- **Risks/study:** Register-save completeness and unwind metadata are critical; VMX save TODO note indicates known profiling limitation area.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/gprrest0.S`
- **Purpose/role:** Helper restore stubs `_restgpr0_13.._31` (no FPR-save frame model).
- **Key symbols/config:** Uses `r1`-relative frame offsets; restores LR near tail.
- **Deps/integration:** Exported via version script; used by runtime libs/unwind-related helpers.
- **Risks/study:** Offset contract with compiler-generated prologues must stay aligned.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/gprrest1.S`
- **Purpose/role:** Helper restore stubs `_restgpr1_13.._31` for FPR-save frame convention.
- **Key symbols/config:** Uses `r12` as frame base.
- **Deps/integration:** Companion to save stubs and libm exports.
- **Risks/study:** Calling with wrong frame model (`r1` vs `r12`) corrupts state.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/gprsave0.S`
- **Purpose/role:** Helper save stubs `_savegpr0_13.._31` (no FPR-save frame model).
- **Key symbols/config:** `r1`-relative stores, CFI offsets, saves LR copy via `r0` into caller frame.
- **Deps/integration:** Used by generated prologues/runtime code; symbols versioned in `libm`.
- **Risks/study:** CFI and frame offsets must track ABI exactly for unwind/debugger correctness.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/gprsave1.S`
- **Purpose/role:** Helper save stubs `_savegpr1_13.._31` for FPR-save frame convention.
- **Key symbols/config:** Stores via `r12` base.
- **Deps/integration:** Paired with `gprrest1.S`.
- **Risks/study:** No CFI here; consumers must rely on known ABI patterns.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/libgcc-compat.S`
- **Purpose/role:** Provides old-version trampoline symbols for libgcc helper routines.
- **Key symbols/config:** `.symver` aliases to `@GLIBC_2.0`, hidden modern targets, conditional FP helpers.
- **Deps/integration:** Included for shared `csu` compatibility path (`libgcc-compat` routine).
- **Risks/study:** ABI shims are sensitive; branch-to-local target names must remain stable.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/lshift.S`
- **Purpose/role:** `__mpn_lshift` limb-array left shift with carry-out return.
- **Key symbols/config:** Small/large path split; jump-table-like macro expansion `DO_LSHIFT(1..31)`.
- **Deps/integration:** Multi-precision arithmetic hot path.
- **Risks/study:** Computed-branch table mechanics and shift-count indexing are error-prone but performance-critical.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/mcount.c`
- **Purpose/role:** Wraps generic `gmon/mcount.c` and fixes symbol versioning for `__mcount_internal`.
- **Key symbols/config:** Exports `GLIBC_2_16` version; keeps `GLIBC_PRIVATE` compat alias for 2.15/2.16 window.
- **Deps/integration:** Works with PPC `_mcount` assembly caller and profiling ABI.
- **Risks/study:** Symbol version correction is subtle; regressions affect profiling tooling compatibility.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/memset.S`
- **Purpose/role:** Highly optimized PPC32 `memset` with byte/word/32-byte/cache-line strategies.
- **Key symbols/config:** Optional `dcbz` zeroing fast path, dynamic cache line size via `rtld_global_ro`, PIC GOT access helpers.
- **Deps/integration:** Core libc string routine; rtld variant may bypass architecture-specific path.
- **Risks/study:** Cache-line assumptions and `dcbz` semantics are architecture-sensitive; fallback paths must remain correct for all CPUs.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/mul_1.S`
- **Purpose/role:** `__mpn_mul_1` limb-array multiply by single limb with carry return.
- **Key symbols/config:** `mullw/mulhwu`, carry chain with `adde/addze`.
- **Deps/integration:** Big-int backend primitive.
- **Risks/study:** Carry and pointer sequencing correctness under loop boundary conditions.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/ppc-mcount.S`
- **Purpose/role:** PPC assembly implementation of `_mcount`.
- **Key symbols/config:** Saves call-clobbered regs + CR/LR, calls `__mcount_internal` (local/PLT depending on build), returns via saved target.
- **Deps/integration:** Activated by `CALL_MCOUNT` macro in `sysdep.h`; compat wrapper in `compat-ppc-mcount.S`.
- **Risks/study:** Must preserve caller-visible state perfectly; PIC/static frame-size differences are a common audit point.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/rshift.S`
- **Purpose/role:** `__mpn_rshift` limb-array right shift with shifted-out bits return.
- **Key symbols/config:** `srw/slw` combine neighboring limbs, unrolled two-limb loop.
- **Deps/integration:** Multi-precision arithmetic primitive.
- **Risks/study:** Edge cases at size==1 and shift==0/31 should be validated.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/rtld-memset.c`
- **Purpose/role:** Forces rtld to use generic C `memset` instead of PPC32 asm.
- **Key symbols/config:** Includes `string/memset.c` directly.
- **Deps/integration:** Avoids dcbz/cache-line assumptions in loader context (notably PPCA2 note).
- **Risks/study:** Performance tradeoff accepted for safety/portability in rtld.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/setjmp-common.S`
- **Purpose/role:** Core PPC32 `__sigsetjmp` save logic shared by wrappers.
- **Key symbols/config:** Saves SP/LR/CR/r14-r31, optional pointer mangling, SystemTap `setjmp` probe, tail-call to `__sigjmp_save_symbol` (except rtld).
- **Deps/integration:** Included by `setjmp.S` with VMX/non-VMX symbol macro binding.
- **Risks/study:** Jmpbuf layout and pointer-guard handling are ABI/security-sensitive.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/setjmp.S`
- **Purpose/role:** Binds/versions `__sigsetjmp` symbols for libc vs rtld and VMX/non-VMX compatibility.
- **Key symbols/config:** `versioned_symbol` to `GLIBC_2_3_4`, optional `compat_symbol` for GLIBC_2.0.
- **Deps/integration:** Macro-includes `setjmp-common.S` with per-variant symbol names.
- **Risks/study:** Multi-version symbol stitching is easy to misconfigure.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/stackguard-macros.h`
- **Purpose/role:** Arch-specific inline accessors for stack and pointer canaries.
- **Key symbols/config:** `STACK_CHK_GUARD` from fixed TLS offset via `r2`; `POINTER_CHK_GUARD` via `tcbhead_t.pointer_guard`.
- **Deps/integration:** Used by SSP/pointer-guard machinery on PPC32.
- **Risks/study:** Hard-coded offseting is brittle across TLS layout changes.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/stackinfo.h`
- **Purpose/role:** Declares stack growth/protection defaults for PPC.
- **Key symbols/config:** `_STACK_GROWS_DOWN=1`, default perms include `PROT_EXEC` absent PT_GNU_STACK.
- **Deps/integration:** Used by threading/stack allocation logic.
- **Risks/study:** Security posture depends on PT_GNU_STACK handling elsewhere.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/start.S`
- **Purpose/role:** Program entry `_start` for libc-linked PPC32 binaries.
- **Key symbols/config:** Sets initial frame, establishes SDA/GOT, jumps to `__libc_start_main`; defines `__data_start`.
- **Deps/integration:** CRT entry object (`crt1.o`-style) before C runtime init.
- **Risks/study:** Early register contract (r13/SDA, LR zeroing) must match ABI and linker expectations.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/stpcpy.S`
- **Purpose/role:** Optimized `__stpcpy` returning pointer to trailing NUL.
- **Key symbols/config:** Word-at-a-time zero-byte detection (`0xfefefeff/0x7f7f7f7f`), aligned and byte fallback paths, endian-specific tail stores.
- **Deps/integration:** Exposes weak alias `stpcpy`, hidden defs for internal calls.
- **Risks/study:** Endian-tail logic and alignment branching are prime correctness hotspots.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/strchr.S`
- **Purpose/role:** Optimized `strchr`/`index` byte search.
- **Key symbols/config:** Broadcast target byte, word-at-a-time zero/match detection, endian-specific match-byte index resolution.
- **Deps/integration:** Core libc string API with weak alias `index`.
- **Risks/study:** Correct ordering between found-char vs found-NUL cases is subtle.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/strcmp.S`
- **Purpose/role:** Optimized `strcmp`.
- **Key symbols/config:** Aligned word compare with zero-byte detection; separate big/little-endian difference resolution; byte fallback for unaligned case.
- **Deps/integration:** Core libc comparator.
- **Risks/study:** Masking “gunk beyond NUL” and sign-of-result behavior are delicate.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/strcpy.S`
- **Purpose/role:** Optimized `strcpy`.
- **Key symbols/config:** Same word-at-a-time NUL detection strategy as `stpcpy`, with aligned/unaligned loops and endian-specific byte tail.
- **Deps/integration:** Core libc copy routine.
- **Risks/study:** Shared bit-hack assumptions across architectures; verify unaligned termination path.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/strlen.S`
- **Purpose/role:** Optimized `strlen` with documented bit-hack methods.
- **Key symbols/config:** Method (1)/(2) zero-byte detection, alignment handling, endian-specific tail index computation.
- **Deps/integration:** Foundational primitive used widely by string/memory APIs.
- **Risks/study:** Heavily tuned control flow; endian-specific math is easy to regress.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/sub_n.S`
- **Purpose/role:** `__mpn_sub_n` limb-vector subtraction with borrow return.
- **Key symbols/config:** `subfc/subfe` borrow chain, 2x unrolling tuned for PPC601 alignment.
- **Deps/integration:** Multi-precision arithmetic primitive.
- **Risks/study:** Borrow inversion/normalization at return path should be regression-tested.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/submul_1.S`
- **Purpose/role:** `__mpn_submul_1` computes `res -= s1 * limb`, returns carry/borrow info.
- **Key symbols/config:** Multiply high/low and inverted-carry trick (`addc` on subtraction result).
- **Deps/integration:** Big-int backend primitive.
- **Risks/study:** Non-obvious carry inversion pattern deserves close audit comments/tests.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/symbol-hacks.h`
- **Purpose/role:** Injects PPC32 symbol-workaround headers before generic symbol hacks.
- **Key symbols/config:** Includes `divdi3-symbol-hacks.h`, then `#include_next "symbol-hacks.h"`.
- **Deps/integration:** Affects symbol naming/linkage for 32-bit division helper paths.
- **Risks/study:** Include-order dependence; accidental reorder changes link semantics.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/sysdep.h`
- **Purpose/role:** PPC32 assembly macro foundation for glibc syscalls/entries/GOT access.
- **Key symbols/config:** `ENTRY/EALIGN/END`, `CALL_MCOUNT`, syscall pseudo macros, `SETUP_GOT_ACCESS`, `JUMPTARGET`, `__GLRO`.
- **Deps/integration:** Included by nearly all PPC32 asm files; defines ABI-conformant prologue/epilogue and PIC behavior.
- **Risks/study:** Central contract file; small macro changes have repo-wide assembly impact.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/tst-audit.h`
- **Purpose/role:** Test mapping for PPC32 PLT audit callbacks.
- **Key symbols/config:** Maps generic test names to `la_ppc32_gnu_pltenter/pltexit`, register structs, return register field.
- **Deps/integration:** Used by audit test suite portability layer.
- **Risks/study:** Primarily test glue; mismatch causes false test failures rather than runtime ABI changes.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/unwind-arch.h`
- **Purpose/role:** PPC customization flags for dynamic libgcc unwinder linkage.
- **Key symbols/config:** Enables `UNWIND_LINK_GETIP` and `UNWIND_LINK_FRAME_STATE_FOR`; no frame adjustment extras.
- **Deps/integration:** Consumed by generic unwind-link mechanism.
- **Risks/study:** Feature-flag mismatch can break exception unwinding in edge cases.

