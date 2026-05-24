# Research: sources/base-system/glibc/sysdeps/s390/fix-fp-int-convert-overflow.h

Source group: `group-003002-0247a7e7ff4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/s390/Implies`
- **Purpose:** Declares inherited sysdeps layers for s390: 64-bit wordsize and IEEE-754 float ABI variants.
- **Important config:** `wordsize-64`, `ieee754/ldbl-128`, `ieee754/dbl-64`, `ieee754/flt-32`.
- **Integration/risk/study:** Controls which generic code gets selected; wrong ordering would silently bind incorrect ABI/math implementations.

## FILE: `sources/base-system/glibc/sysdeps/s390/Makefile`
- **Purpose:** s390 subdir build wiring for profiling, iconv modules, hwcaps tests, runtime-resolve tests, and string/wcs routine lists.
- **Important symbols/config:** `sysdep_routines`, `s390x-iconv-modules`, `tests += tst-dl-runtime-*`, `routines_no_fortify`, `glibc-hwcaps/z13..z17` marker module rules.
- **Dependencies/integration/risk:** Pulls `extra-module.mk`, `libof-iterator.mk`, installs `gconv-modules-s390.conf`; risk is high coupling to subdir names and test infra, so edits can drop modules/tests unintentionally.

## FILE: `sources/base-system/glibc/sysdeps/s390/Versions`
- **Purpose:** Symbol version map for s390-specific exports in `libc` and `ld`.
- **Important symbols:** Versioned `setjmp/longjmp` symbols in `GLIBC_2.19`, `__fentry__` in `GLIBC_2.29`, TLS runtime symbols `__tls_get_offset`, `__tls_get_addr_internal`.
- **Integration/risk/study:** ABI contract file; mistakes break compatibility or visibility across libc/ld boundaries.

## FILE: `sources/base-system/glibc/sysdeps/s390/__longjmp.c`
- **Purpose:** s390 `__longjmp` implementation restoring saved GPR/FPR state and branching to saved target.
- **Important symbols/config:** `PTR_DEMANGLE`, `THREAD_GET_POINTER_GUARD`, `CHECK_SP`, `LIBC_PROBE_ASM(longjmp, longjmp_target)`, explicit register usage `%r2/%r3/%r1`.
- **Dependencies/integration/risk:** Depends on pointer-guard and jmpbuf layout; any offset or demangling mismatch causes control-flow corruption.

## FILE: `sources/base-system/glibc/sysdeps/s390/abort-instr.h`
- **Purpose:** Defines architecture abort trap instruction.
- **Important symbol:** `ABORT_INSTRUCTION` as `.word 0`.
- **Integration/risk/study:** Used for hard-fail paths; behavior assumes opcode 0 reliably faults on target CPUs.

## FILE: `sources/base-system/glibc/sysdeps/s390/add_n.S`
- **Purpose:** GMP mpn helper `__mpn_add_n` for limb-wise addition with carry.
- **Important symbols:** Carry-path labels `.L0..L4`, return carry in `%r2`, preserves `%r6`.
- **Dependencies/integration/risk:** Low-level arithmetic primitive used by bigint code; carry-flag branch logic is correctness-critical.

## FILE: `sources/base-system/glibc/sysdeps/s390/asm-syntax.h`
- **Purpose:** Normalizes assembler macros for s390 syntax.
- **Important macros:** `ALIGN(log)` and `L(body)`.
- **Integration/risk/study:** Included by many assembly files; macro drift can break label alignment or local label references globally.

## FILE: `sources/base-system/glibc/sysdeps/s390/bsd-_setjmp.S`
- **Purpose:** Stub placeholder; real implementation comes from `setjmp.S`.
- **Integration/risk/study:** Build/name compatibility shim only.

## FILE: `sources/base-system/glibc/sysdeps/s390/bsd-setjmp.S`
- **Purpose:** Same as above for `setjmp` variant.
- **Integration/risk/study:** Prevents duplicate code while satisfying expected source layout.

## FILE: `sources/base-system/glibc/sysdeps/s390/configure`
- **Purpose:** Generated Autoconf checks for s390 assembler/compiler/linker feature support.
- **Important config outputs:** `HAVE_S390_VX_ASM_SUPPORT`, `HAVE_S390_*_ASM_SUPPORT`, `SUPPORT_STATIC_PIE`.
- **Dependencies/integration/risk:** Probes binutils/gcc/ld behavior (including static PIE TLS/IFUNC reloc patterns); wrong probe results miscompile or misconfigure multiarch paths.

## FILE: `sources/base-system/glibc/sysdeps/s390/configure.ac`
- **Purpose:** Source Autoconf fragment corresponding to `configure`.
- **Important symbols/checks:** `AC_CACHE_CHECK` probes for z10/z196/z13/arch13, vector clobbers, static PIE requirements.
- **Integration/risk/study:** Authoritative editable logic; changes regenerate `configure` and directly alter compile-time feature matrix.

## FILE: `sources/base-system/glibc/sysdeps/s390/cpu-features.c`
- **Purpose:** Initializes and filters s390 CPU capabilities (HWCAP + STFLE) and applies tunable overrides.
- **Important symbols:** `init_cpu_features_no_tunables`, `init_cpu_features`, `TUNABLE_CALLBACK(set_hwcaps)`, `GLRO(dl_s390_cpu_features)`.
- **Dependencies/integration/risk:** Central for IFUNC/hwcaps selection and loader diagnostics; incorrect masking or tunable parsing can select unsupported routines.

## FILE: `sources/base-system/glibc/sysdeps/s390/cpu-features.h`
- **Purpose:** Defines internal STFLE feature-bit abstraction and `struct cpu_features`.
- **Important symbols:** `S390_STFLE_BIT*`, predicates `S390_IS_ARCH15`, `S390_IS_ARCH13_MIE3`, etc.
- **Integration/risk/study:** Shared contract across IFUNC resolvers and loader; struct layout/bit semantics must remain stable.

## FILE: `sources/base-system/glibc/sysdeps/s390/crti.S`
- **Purpose:** Prologues for `.init` and `.fini` sections (`_init`, `_fini`) on s390x.
- **Important symbols:** weak/hidden `PREINIT_FUNCTION` (`__gmon_start__`), stack frame setup, GOT setup.
- **Dependencies/integration/risk:** Linked with `crtn.S`; prologue/epilogue mismatch breaks constructor/destructor control flow.

## FILE: `sources/base-system/glibc/sysdeps/s390/crtn.S`
- **Purpose:** Epilogues for `.init`/`.fini` matching `crti.S`.
- **Important symbols:** restore registers/backchain and `br %r4`.
- **Integration/risk/study:** Must exactly mirror frame conventions established in `crti.S`.

## FILE: `sources/base-system/glibc/sysdeps/s390/dl-diagnostics-cpu.c`
- **Purpose:** Emits dynamic-loader CPU diagnostics for s390.
- **Important symbols:** `_dl_diagnostics_cpu`, outputs `hwcap`, `stfle_orig`, `stfle_filtered`.
- **Integration/risk/study:** Debug/observability path; useful when validating tunables and IFUNC decisions.

## FILE: `sources/base-system/glibc/sysdeps/s390/dl-hwcap-check.h`
- **Purpose:** Runtime fatal checks that CPU satisfies minimum ISA targeted by toolchain macros.
- **Important symbols:** `dl_hwcap_check`, `GCCMACRO__ARCH__` gated checks, `_dl_fatal_printf`.
- **Dependencies/integration/risk:** Guards startup on too-old hardware; mismatch between compile target and checks can cause false fatals or unsafe execution.

## FILE: `sources/base-system/glibc/sysdeps/s390/dl-hwcaps-subdirs.c`
- **Purpose:** Declares and activates glibc-hwcaps subdirs (`z13..z17`) based on runtime features.
- **Important symbols:** `_dl_hwcaps_subdirs`, `_dl_hwcaps_subdirs_active`.
- **Dependencies/integration/risk:** Drives loader directory preference; conservative gating avoids loading too-new DSOs.

## FILE: `sources/base-system/glibc/sysdeps/s390/dl-irel.h`
- **Purpose:** Static IFUNC relocation support for s390 (`R_390_IRELATIVE`).
- **Important symbols:** `ELF_MACHINE_IRELA`, `elf_ifunc_invoke(hwcap)`, `elf_irela`.
- **Integration/risk/study:** Critical in static binaries; unexpected relocation types trigger fatal.

## FILE: `sources/base-system/glibc/sysdeps/s390/dl-machine.h`
- **Purpose:** Core s390x dynamic linker machine layer: host match, rtld entry, PLT/GOT setup, reloc handlers.
- **Important symbols:** `elf_machine_runtime_setup`, `RTLD_START`, `elf_machine_rela`, `elf_machine_lazy_rel`, `DL_PLATFORM_INIT`.
- **Dependencies/integration/risk:** Includes `cpu-features.c`; high-risk file touching lazy binding, IFUNC, TLS, COPY reloc, auditing hooks.

## FILE: `sources/base-system/glibc/sysdeps/s390/dl-procinfo.c`
- **Purpose:** Declares/defines `_dl_s390_cpu_features` in loader procinfo plumbing.
- **Important symbols:** conditional `PROCINFO_DECL/SHARED` initialization patterns.
- **Integration/risk/study:** Macro-mode-sensitive include behavior; small file but easy to break with preprocessing changes.

## FILE: `sources/base-system/glibc/sysdeps/s390/dl-tls.h`
- **Purpose:** s390 TLS ABI glue in ld.so/libc, including `__tls_get_offset` special ABI and private export of `__tls_get_addr_internal`.
- **Important symbols:** `tls_index`, `TLS_DTV_OFFSET`, `__TLS_GET_ADDR`, inline asm wrapper for `__tls_get_offset`.
- **Dependencies/integration/risk:** Delicate ABI/interposition behavior; relies on `%r12` GOT semantics and symbol versioning.

## FILE: `sources/base-system/glibc/sysdeps/s390/dl-trampoline.S`
- **Purpose:** Instantiates PLT resolver/profile trampolines for non-VX and VX-capable CPUs.
- **Important symbols:** includes `dl-trampoline.h` twice with/without `RESTORE_VRS`.
- **Integration/risk/study:** Keeps resolver variants aligned with runtime selection in `dl-machine.h`.

## FILE: `sources/base-system/glibc/sysdeps/s390/dl-trampoline.h`
- **Purpose:** Full assembly implementations of `_dl_runtime_resolve` and `_dl_runtime_profile`.
- **Important symbols/config:** CFA/frame offsets, optional vector save/restore, calls `_dl_fixup`, `_dl_profile_fixup`, `_dl_audit_pltexit`.
- **Dependencies/integration/risk:** ABI-critical register save set and stack layout; profiling/audit paths are especially fragile.

## FILE: `sources/base-system/glibc/sysdeps/s390/dl-tunables.list`
- **Purpose:** Declares s390 tunable namespace entry for CPU hwcaps string override.
- **Important symbols:** `glibc.cpu.hwcaps` type `STRING`.
- **Integration/risk/study:** Parsed by tunables framework; ties directly to `set_hwcaps` callback semantics.

## FILE: `sources/base-system/glibc/sysdeps/s390/elf-initfini.h`
- **Purpose:** Enables `DT_INIT/DT_FINI` handling.
- **Important symbol:** `#define ELF_INITFINI 1`.
- **Integration/risk/study:** Loader behavior flag; straightforward but architecture policy-defining.

## FILE: `sources/base-system/glibc/sysdeps/s390/fix-fp-int-convert-overflow.h`
- **Purpose:** Marks that compiler-emitted fp->int conversions need overflow-fix handling on s390.
- **Important symbols:** `FIX_*_CONVERT_OVERFLOW` macros for float/double/ldouble to long/long long.
- **Integration/risk/study:** Affects math/stdlib conversion correctness and exception behavior.

## FILE: `sources/base-system/glibc/sysdeps/s390/gccframe.h`
- **Purpose:** Sets register count for unwinder frame metadata.
- **Important symbol:** `FIRST_PSEUDO_REGISTER 34`.
- **Integration/risk/study:** Included before generic `gccframe.h`; wrong value breaks unwind parsing.

## FILE: `sources/base-system/glibc/sysdeps/s390/gconv-modules-s390.conf`
- **Purpose:** Iconv module mapping for s390-accelerated converters.
- **Important config:** module lines for `ISO-8859-1<->IBM037`, `UTF8/UTF16/UTF32` via `_Z9/_Z900` modules.
- **Dependencies/integration/risk:** Installed by Makefile; mapping errors cause wrong conversion path or missing converter resolution.

## FILE: `sources/base-system/glibc/sysdeps/s390/hp-timing.h`
- **Purpose:** s390 high-precision timer implementation using `stckf` when supported.
- **Important symbols:** `HP_TIMING_NOW`, `hp_timing_t`, gated by `HAVE_S390_MIN_Z10_ZARCH_ASM_SUPPORT`.
- **Integration/risk/study:** Falls back to generic header if unavailable; timing unit assumptions matter for benchmarks/profiling.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-memccpy.h`
- **Purpose:** Compile-time matrix for `memccpy` variants and default.
- **Important symbols:** `HAVE_MEMCCPY_IFUNC`, `MEMCCPY_DEFAULT`, `MEMCCPY_C`, `MEMCCPY_Z13`.
- **Integration/risk/study:** Governs resolver and build inclusion; wrong guards can emit unresolved symbols.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-memchr.h`
- **Purpose:** Variant-selection macros for `memchr`.
- **Important symbols:** `MEMCHR_DEFAULT` (`Z900` vs `Z13`), `HAVE_MEMCHR_IFUNC`.
- **Integration/risk/study:** Shared by asm/C resolver files; feature-guard consistency required.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-memcmp.h`
- **Purpose:** Variant matrix for `memcmp` across `Z900/Z10/Z196`.
- **Important symbols:** `HAVE_MEMCMP_IFUNC`, `MEMCMP_DEFAULT`, `MEMCMP_Z*`.
- **Integration/risk/study:** Uses minimum-arch macros to collapse runtime dispatch when possible.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-memcpy.h`
- **Purpose:** Variant policy for `memcpy/mempcpy` and `memmove` (C/Z13/ARCH13).
- **Important symbols:** `HAVE_MEMCPY_IFUNC`, `HAVE_MEMMOVE_IFUNC`, defaults and function-name macros.
- **Integration/risk/study:** Central dependency of multiple source files; macro mistakes ripple widely.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-memmem.h`
- **Purpose:** Variant policy for `memmem` (`C`, `Z13`, `ARCH13` with fallback flag).
- **Important symbols:** `MEMMEM_Z13_ONLY_USED_AS_FALLBACK`, `MEMMEM_DEFAULT`.
- **Integration/risk/study:** Contains nuanced fallback semantics used by `memmem-vx.c`/`memmem-arch13.S`.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-memrchr.h`
- **Purpose:** Variant policy for `memrchr`.
- **Important symbols:** `MEMRCHR_DEFAULT`, `MEMRCHR_C/Z13`, IFUNC gates.
- **Integration/risk/study:** Standard s390 pattern; resolver must align with compiled implementations.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-memset.h`
- **Purpose:** Variant policy for `memset` (`Z900/Z10/Z196`) and `MVCLE` availability.
- **Important symbols:** `HAVE_MEMSET_MVCLE`, `MEMSET_DEFAULT`.
- **Integration/risk/study:** Impacts both asm codepaths and whether fallback helper exists.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-rawmemchr.h`
- **Purpose:** Variant policy for `rawmemchr`.
- **Important symbols:** `RAWMEMCHR_DEFAULT`, `RAWMEMCHR_C/Z13`.
- **Integration/risk/study:** Must match hidden alias behavior in `rawmemchr-c.c`.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-stpcpy.h`
- **Purpose:** Variant policy for `stpcpy`.
- **Important symbols:** `STPCPY_DEFAULT`, `STPCPY_C/Z13`.
- **Integration/risk/study:** Standard vx-ifunc gate pattern.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-stpncpy.h`
- **Purpose:** Variant policy for `stpncpy`.
- **Important symbols:** `STPNCPY_DEFAULT`, `STPNCPY_C/Z13`.
- **Integration/risk/study:** Same IFUNC guard pattern as other string ops.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strcat.h`
- **Purpose:** Variant policy for `strcat`.
- **Important symbols:** `STRCAT_DEFAULT`, `STRCAT_C/Z13`.
- **Integration/risk/study:** Macro-only decision layer consumed by resolver/build units.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strchr.h`
- **Purpose:** Variant policy for `strchr`.
- **Important symbols:** `STRCHR_DEFAULT`, `STRCHR_C/Z13`.
- **Integration/risk/study:** Dispatch depends on VX capability and min-arch build flags.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strchrnul.h`
- **Purpose:** Variant policy for `strchrnul`.
- **Important symbols:** `STRCHRNUL_DEFAULT`, `STRCHRNUL_C/Z13`.
- **Integration/risk/study:** Straightforward IFUNC macro sheet.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strcmp.h`
- **Purpose:** Variant policy for `strcmp`.
- **Important symbols:** `STRCMP_DEFAULT` (`Z900` or `Z13`), IFUNC gates.
- **Integration/risk/study:** Used by resolver to avoid runtime dispatch on fixed-min-arch builds.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strcpy.h`
- **Purpose:** Variant policy for `strcpy`.
- **Important symbols:** `STRCPY_DEFAULT`, `STRCPY_Z900/Z13`.
- **Integration/risk/study:** Same macro contract style.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strcspn.h`
- **Purpose:** Variant policy for `strcspn`.
- **Important symbols:** `STRCSPN_DEFAULT`, `STRCSPN_C/Z13`.
- **Integration/risk/study:** IFUNC gating on VX unless compile-time minimum already z13.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strlen.h`
- **Purpose:** Variant policy for `strlen`.
- **Important symbols:** `STRLEN_DEFAULT`, `STRLEN_C/Z13`.
- **Integration/risk/study:** Common pattern; impacts hot path performance.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strncat.h`
- **Purpose:** Variant policy for `strncat`.
- **Important symbols:** `STRNCAT_DEFAULT`, `STRNCAT_C/Z13`.
- **Integration/risk/study:** Macro-level selector only.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strncmp.h`
- **Purpose:** Variant policy for `strncmp`.
- **Important symbols:** `STRNCMP_DEFAULT`, `STRNCMP_C/Z13`.
- **Integration/risk/study:** Must align with built symbol names.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strncpy.h`
- **Purpose:** Variant policy for `strncpy`.
- **Important symbols:** `STRNCPY_DEFAULT`, `STRNCPY_Z900/Z13`.
- **Integration/risk/study:** Legacy + vector implementation selection.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strnlen.h`
- **Purpose:** Variant policy for `strnlen`.
- **Important symbols:** `STRNLEN_DEFAULT`, `STRNLEN_C/Z13`.
- **Integration/risk/study:** Standard selector header.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strpbrk.h`
- **Purpose:** Variant policy for `strpbrk`.
- **Important symbols:** `STRPBRK_DEFAULT`, `STRPBRK_C/Z13`.
- **Integration/risk/study:** IFUNC-enabled unless min arch already fixed.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strrchr.h`
- **Purpose:** Variant policy for `strrchr`.
- **Important symbols:** `STRRCHR_DEFAULT`, `STRRCHR_C/Z13`.
- **Integration/risk/study:** Macro config consumed by resolver/impl units.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strspn.h`
- **Purpose:** Variant policy for `strspn`.
- **Important symbols:** `STRSPN_DEFAULT`, `STRSPN_C/Z13`.
- **Integration/risk/study:** Similar risk profile as other selector headers.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-strstr.h`
- **Purpose:** Variant policy for `strstr` with `ARCH13` path and optional `Z13` fallback-only mode.
- **Important symbols:** `STRSTR_DEFAULT`, `STRSTR_Z13_ONLY_USED_AS_FALLBACK`, `STRSTR_ARCH13`.
- **Integration/risk/study:** More complex than basic selectors; fallback macro impacts hidden symbol wiring.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcpcpy.h`
- **Purpose:** Variant policy for `wcpcpy`.
- **Important symbols:** `WCPCPY_DEFAULT`, note C variant remains available even with Z13 as fallback backend.
- **Integration/risk/study:** Wide-char family often keeps C fallback for algorithmic fallback inside vx code.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcpncpy.h`
- **Purpose:** Variant policy for `wcpncpy`.
- **Important symbols:** `WCPNCPY_DEFAULT`, `WCPNCPY_C/Z13`.
- **Integration/risk/study:** Same wide-char fallback nuance.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcscat.h`
- **Purpose:** Variant policy for `wcscat`.
- **Important symbols:** `WCSCAT_DEFAULT`, `WCSCAT_C/Z13`.
- **Integration/risk/study:** Standard wide-char selector.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcschr.h`
- **Purpose:** Variant policy for `wcschr`.
- **Important symbols:** `WCSCHR_DEFAULT`, `WCSCHR_C/Z13`.
- **Integration/risk/study:** Macro selector only.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcschrnul.h`
- **Purpose:** Variant policy for `wcschrnul`.
- **Important symbols:** `WCSCHRNUL_DEFAULT`, `WCSCHRNUL_C/Z13`.
- **Integration/risk/study:** Same pattern.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcscmp.h`
- **Purpose:** Variant policy for `wcscmp`.
- **Important symbols:** `WCSCMP_DEFAULT`, `WCSCMP_C/Z13`.
- **Integration/risk/study:** Hot wide-char compare dispatch control.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcscpy.h`
- **Purpose:** Variant policy for `wcscpy`.
- **Important symbols:** `WCSCPY_DEFAULT`, `WCSCPY_C/Z13`.
- **Integration/risk/study:** Keeps C path for fallback contexts.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcscspn.h`
- **Purpose:** Variant policy for `wcscspn`.
- **Important symbols:** `WCSCSPN_DEFAULT`, `WCSCSPN_C/Z13`.
- **Integration/risk/study:** Straight selector header.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcslen.h`
- **Purpose:** Variant policy for `wcslen`.
- **Important symbols:** `WCSLEN_DEFAULT`, `WCSLEN_C/Z13`.
- **Integration/risk/study:** Same as above.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcsncat.h`
- **Purpose:** Variant policy for `wcsncat`.
- **Important symbols:** `WCSNCAT_DEFAULT`, `WCSNCAT_C/Z13`.
- **Integration/risk/study:** Macro-only, consumed by resolver sources.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcsncmp.h`
- **Purpose:** Variant policy for `wcsncmp`.
- **Important symbols:** `WCSNCMP_DEFAULT`, `WCSNCMP_C/Z13`.
- **Integration/risk/study:** Consistency with implementation symbols is key.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcsncpy.h`
- **Purpose:** Variant policy for `wcsncpy`.
- **Important symbols:** `WCSNCPY_DEFAULT`, `WCSNCPY_C/Z13`.
- **Integration/risk/study:** Wide-char selector with fallback behavior.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcsnlen.h`
- **Purpose:** Variant policy for `wcsnlen`.
- **Important symbols:** `WCSNLEN_DEFAULT`, `WCSNLEN_C/Z13`.
- **Integration/risk/study:** Standard pattern.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcspbrk.h`
- **Purpose:** Variant policy for `wcspbrk`.
- **Important symbols:** `WCSPBRK_DEFAULT`, `WCSPBRK_C/Z13`.
- **Integration/risk/study:** Same IFUNC matrix style.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcsrchr.h`
- **Purpose:** Variant policy for `wcsrchr`.
- **Important symbols:** `WCSRCHR_DEFAULT`, `WCSRCHR_C/Z13`.
- **Integration/risk/study:** Selector only.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wcsspn.h`
- **Purpose:** Variant policy for `wcsspn`.
- **Important symbols:** `WCSSPN_DEFAULT`, `WCSSPN_C/Z13`.
- **Integration/risk/study:** Same pattern and risks.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wmemchr.h`
- **Purpose:** Variant policy for `wmemchr`.
- **Important symbols:** `WMEMCHR_DEFAULT`, `WMEMCHR_C/Z13`.
- **Integration/risk/study:** Wide-char memory scan dispatch layer.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wmemcmp.h`
- **Purpose:** Variant policy for `wmemcmp`.
- **Important symbols:** `WMEMCMP_DEFAULT`, `WMEMCMP_C/Z13`.
- **Integration/risk/study:** Resolver/build consistency required.

## FILE: `sources/base-system/glibc/sysdeps/s390/ifunc-wmemset.h`
- **Purpose:** Variant policy for `wmemset`.
- **Important symbols:** `WMEMSET_DEFAULT`, `WMEMSET_C/Z13`.
- **Integration/risk/study:** Standard wide-char IFUNC selector.

## FILE: `sources/base-system/glibc/sysdeps/s390/iso-8859-1_cp037_z900.c`
- **Purpose:** Hardware-accelerated iconv module for ISO-8859-1 <-> IBM037 using s390 `TR` translation instruction.
- **Important symbols/config:** Two 256-byte lookup tables; macroized loops (`TR_LOOP`), integration with `iconv/loop.c` and `iconv/skeleton.c`.
- **Dependencies/integration/risk:** Installed as gconv module; table correctness is critical, and inline asm block copy/translate logic must preserve pointer bounds.

## FILE: `sources/base-system/glibc/sysdeps/s390/jmpbuf-offsets.h`
- **Purpose:** Defines index constants into s390 `__jmp_buf` GPR slots.
- **Important symbols:** `__JB_GPR6..__JB_GPR15`.
- **Integration/risk/study:** Shared by unwind and longjmp helpers; index mismatch causes broken stack unwinding/jumps.

## FILE: `sources/base-system/glibc/sysdeps/s390/jmpbuf-unwind.h`
- **Purpose:** Defines unwind predicates/macros for setjmp/longjmp interactions on s390.
- **Important symbols:** `_JMPBUF_UNWINDS`, `_jmpbuf_sp`, `_JMPBUF_CFA_UNWINDS_ADJ`, `PTR_DEMANGLE`.
- **Dependencies/integration/risk:** Depends on pointer mangling and CFA formula (`r15 + 160`); subtle off-bytes would break exception unwinding safety.

## FILE: `sources/base-system/glibc/sysdeps/s390/ldsodefs.h`
- **Purpose:** s390-specific loader defs extension adding auditing callback signatures and CPU features include.
- **Important symbols:** `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS`, includes `cpu-features.h`.
- **Integration/risk/study:** Merges into generic `ldsodefs.h`; signature mismatch breaks audit ABI.

## FILE: `sources/base-system/glibc/sysdeps/s390/libc-start.c`
- **Purpose:** s390 override to initialize CPU features during static startup.
- **Important symbols:** `ARCH_INIT_CPU_FEATURES()`, inclusion of `cpu-features.c`, hidden visibility for static PIE.
- **Dependencies/integration/risk:** Ensures IFUNC decisions in static binaries have initialized feature state.

## FILE: `sources/base-system/glibc/sysdeps/s390/libc-tls.c`
- **Purpose:** Includes generic libc TLS code and provides aborting `__tls_get_offset` for static-link edge case.
- **Important symbols:** fallback `__tls_get_offset(size_t,size_t){ abort(); }`.
- **Integration/risk/study:** Prevents unresolved symbol in optimized static binaries; usage is intended unreachable.

## FILE: `sources/base-system/glibc/sysdeps/s390/linkmap.h`
- **Purpose:** s390 machine-specific extension fields in `link_map`.
- **Important symbols:** `plt` and `jmprel` in `struct link_map_machine`.
- **Integration/risk/study:** Used by lazy relocation logic in `dl-machine.h`.

## FILE: `sources/base-system/glibc/sysdeps/s390/longjmp.c`
- **Purpose:** Wraps generic `setjmp/longjmp.c` with s390-specific symbol version compatibility for GLIBC_2.19 revert.
- **Important symbols:** `versioned_symbol/compat_symbol` for `longjmp`, `_longjmp`, `siglongjmp`.
- **Integration/risk/study:** ABI-compatibility glue; edits are high risk for legacy binary compatibility.

## FILE: `sources/base-system/glibc/sysdeps/s390/machine-gmon.h`
- **Purpose:** Profiling support declarations for s390 where `mcount` must not clobber registers.
- **Important symbols:** `mcount_internal`, `_MCOUNT_DECL`, empty `MCOUNT`.
- **Integration/risk/study:** Coordinated with `s390x-mcount.*`; profiling correctness depends on strict calling convention.

## FILE: `sources/base-system/glibc/sysdeps/s390/memccpy-c.c`
- **Purpose:** Builds default C `memccpy` variant and suppresses aliasing when IFUNC is used.
- **Important symbols:** `MEMCCPY` remap, include `string/memccpy.c`.
- **Integration/risk/study:** Preprocessor control is delicate; wrong alias macros cause duplicate/incorrect symbol exports.

## FILE: `sources/base-system/glibc/sysdeps/s390/memccpy-vx.S`
- **Purpose:** z13 vector assembly implementation of `memccpy`.
- **Important symbols:** `MEMCCPY_Z13`, vector search/store loop with boundary-safe `vlbb/lcbb/vfeebs`.
- **Dependencies/integration/risk:** Performance-critical and branch-dense; correctness risks include boundary/remaining-length handling.

## FILE: `sources/base-system/glibc/sysdeps/s390/memccpy.c`
- **Purpose:** IFUNC resolver for `__memccpy`.
- **Important symbols:** `s390_libc_ifunc_expr` selecting `MEMCCPY_Z13` when `HWCAP_S390_VX`.
- **Integration/risk/study:** Resolver must match availability macros and compiled objects.

## FILE: `sources/base-system/glibc/sysdeps/s390/memchr-vx.S`
- **Purpose:** z13 vector `memchr`.
- **Important symbols:** `MEMCHR_Z13`, fast 64-byte loop, tail validation logic for partial vector.
- **Integration/risk/study:** Tail-match bounds check is key to avoid false positives beyond `n`.

## FILE: `sources/base-system/glibc/sysdeps/s390/memchr-z900.S`
- **Purpose:** baseline z900 `memchr` using `srst`.
- **Important symbols:** `MEMCHR_Z900`, fallback aliasing and internal alias.
- **Integration/risk/study:** Baseline path for non-VX/min-arch; compact but ABI-visible.

## FILE: `sources/base-system/glibc/sysdeps/s390/memchr.c`
- **Purpose:** IFUNC resolver for `memchr`.
- **Important symbols:** selects `MEMCHR_Z13` on VX else default.
- **Integration/risk/study:** Uses redirected prototype pattern to avoid header inlining conflicts.

## FILE: `sources/base-system/glibc/sysdeps/s390/memcmp-z900.S`
- **Purpose:** asm implementations of `memcmp` for z900/z10/z196.
- **Important symbols:** `MEMCMP_Z900`, `MEMCMP_Z10`, `MEMCMP_Z196`, tail `ipm` to return sign, aliasing for `bcmp`/`__memcmpeq`.
- **Dependencies/integration/risk:** Multiple ISA-specific loops and size thresholds; return-sign handling must remain exact.

## FILE: `sources/base-system/glibc/sysdeps/s390/memcmp.c`
- **Purpose:** IFUNC resolver for `memcmp` based on STFLE-derived z10/z196 capability.
- **Important symbols:** `s390_libc_ifunc_expr_stfle_init`, `S390_IS_Z10/Z196`.
- **Integration/risk/study:** Uses STFLE not only HWCAP; relies on correct feature initialization pipeline.

## FILE: `sources/base-system/glibc/sysdeps/s390/memcopy.h`
- **Purpose:** Overrides generic memcopy policy: s390 memcpy is safe for forward memmove.
- **Important symbol:** `MEMCPY_OK_FOR_FWD_MEMMOVE 1`.
- **Integration/risk/study:** Influences generic optimization assumptions.

## FILE: `sources/base-system/glibc/sysdeps/s390/memcpy-z900.S`
- **Purpose:** asm implementations for `memcpy`, `mempcpy`, and `memmove` variants (z900/z10/z196 plus z13/arch13 memmove).
- **Important symbols:** `MEMCPY_Z*`, `MEMPCPY_Z*`, `MEMMOVE_Z13`, `MEMMOVE_ARCH13`, helpers `__memcpy_mvcle`.
- **Dependencies/integration/risk:** Very high complexity; overlap detection, ISA-specific thresholds, and mvcle fallbacks are correctness-sensitive.

## FILE: `sources/base-system/glibc/sysdeps/s390/memcpy.c`
- **Purpose:** IFUNC resolver for `memcpy`.
- **Important symbols:** dispatch across `MEMCPY_Z196`, `MEMCPY_Z10`, default via STFLE bits.
- **Integration/risk/study:** Must align with implementations in assembly file and selector header.

## FILE: `sources/base-system/glibc/sysdeps/s390/memmem-arch13.S`
- **Purpose:** arch13 optimized `memmem` using vector string search (`vstrs`) for short needles.
- **Important symbols:** `MEMMEM_ARCH13`, fallback to `MEMMEM_Z13` for needle >9.
- **Dependencies/integration/risk:** Boundary handling around partial matches is subtle; correctness depends on cc interpretation and haystack-end logic.

## FILE: `sources/base-system/glibc/sysdeps/s390/memmem-c.c`
- **Purpose:** Builds C `memmem` variant with symbol-hiding adjustments under IFUNC.
- **Important symbols:** remaps `memmem/__memmem` to `MEMMEM_C`, custom hidden alias macros.
- **Integration/risk/study:** Symbol visibility plumbing is intricate; easy to regress internal alias exports.

## FILE: `sources/base-system/glibc/sysdeps/s390/memmem-vx.c`
- **Purpose:** Builds vector-based C `memmem` variant (`__memmem_vx`) with optional fallback-only role.
- **Important symbols:** overrides `memchr` to `__memchr_vx` and `memcmp` to `__memcmp_z196` in multiarch mode.
- **Integration/risk/study:** Cross-function dependency assumptions (chosen helper variants) affect both speed and determinism.

## FILE: `sources/base-system/glibc/sysdeps/s390/memmem.c`
- **Purpose:** IFUNC resolver for `memmem`.
- **Important symbols:** preference `ARCH13` (`HWCAP_S390_VXRS_EXT2`) then `Z13` (VX) then default.
- **Integration/risk/study:** Dispatch policy couples hardware caps to algorithmic variants.

## FILE: `sources/base-system/glibc/sysdeps/s390/memmove-c.c`
- **Purpose:** C fallback `memmove` integration with IFUNC/non-IFUNC builds.
- **Important symbols:** `MEMMOVE` remap to `MEMMOVE_C`, hidden internal symbol definition hook.
- **Integration/risk/study:** Must coexist with asm-defined memmove aliases depending on build matrix.

## FILE: `sources/base-system/glibc/sysdeps/s390/memmove.c`
- **Purpose:** IFUNC resolver for `memmove`.
- **Important symbols:** chooses `MEMMOVE_ARCH13` only with `VXRS_EXT2` and `S390_IS_ARCH13_MIE3`; else `Z13`; else default.
- **Integration/risk/study:** Combines HWCAP and STFLE feature predicates to avoid selecting instruction sets unavailable despite partial capability bits.

## FILE: `sources/base-system/glibc/sysdeps/s390/mempcpy.c`
- **Purpose:** IFUNC resolver for `__mempcpy`/`mempcpy`.
- **Important symbols:** redirected prototypes with `NO_MEMPCPY_STPCPY_REDIRECT`, dispatch parallels `memcpy`.
- **Integration/risk/study:** Must mirror memcpy variant availability to keep semantics consistent.

## FILE: `sources/base-system/glibc/sysdeps/s390/memrchr-c.c`
- **Purpose:** Builds C `memrchr` fallback and hidden internal alias when IFUNC is on.
- **Important symbols:** `MEMRCHR` remap and `__GI___memrchr` hidden version.
- **Integration/risk/study:** Symbol-layer glue around generic `string/memrchr.c`.

## FILE: `sources/base-system/glibc/sysdeps/s390/memrchr-vx.S`
- **Purpose:** z13 vector `memrchr` scanning backward.
- **Important symbols:** `MEMRCHR_Z13`, reverse-search via `vperm` + `vfeeb`.
- **Dependencies/integration/risk:** Reverse-tail logic and short-length prologue are error-prone but crucial.

## FILE: `sources/base-system/glibc/sysdeps/s390/memrchr.c`
- **Purpose:** IFUNC resolver for `__memrchr`.
- **Important symbols:** choose `MEMRCHR_Z13` on VX else default.
- **Integration/risk/study:** Standard resolver layer.

## FILE: `sources/base-system/glibc/sysdeps/s390/memset-z900.S`
- **Purpose:** asm implementations of `memset` for z900/z10/z196 plus `__memset_mvcle` helper.
- **Important symbols:** `MEMSET_Z*`, `HAVE_MEMSET_MVCLE` gated helper, threshold switches.
- **Dependencies/integration/risk:** Correct length adjustments around helper calls are subtle and critical.

## FILE: `sources/base-system/glibc/sysdeps/s390/memset.c`
- **Purpose:** IFUNC resolver for `memset`.
- **Important symbols:** STFLE-based dispatch to z196/z10/default.
- **Integration/risk/study:** Tied tightly to asm implementations and selector macros.

## FILE: `sources/base-system/glibc/sysdeps/s390/preconfigure`
- **Purpose:** Generated preconfigure gate: maps `s390x` to base `s390` sysdeps and rejects 32-bit s390.
- **Important config:** `s390-32 is not supported anymore`.
- **Integration/risk/study:** Early architecture filter before full configure.

## FILE: `sources/base-system/glibc/sysdeps/s390/preconfigure.ac`
- **Purpose:** Source Autoconf fragment for the above preconfigure logic.
- **Important symbols:** `AC_MSG_ERROR` on `s390`.
- **Integration/risk/study:** Editable canonical form.

## FILE: `sources/base-system/glibc/sysdeps/s390/rawmemchr-c.c`
- **Purpose:** Builds C `rawmemchr` fallback, with symbol suppression/hiding under IFUNC.
- **Important symbols:** `RAWMEMCHR` remap, hidden alias `__GI___rawmemchr`.
- **Integration/risk/study:** Similar symbol-plumbing risk as other C fallbacks.

## FILE: `sources/base-system/glibc/sysdeps/s390/rawmemchr-vx.S`
- **Purpose:** z13 vector `rawmemchr`.
- **Important symbols:** `RAWMEMCHR_Z13`, page-boundary-safe prologue (`vlbb/lcbb`) then aligned vector loop.
- **Dependencies/integration/risk:** `rawmemchr` assumes terminator exists; loop intentionally unbounded until found, so implementation must be robust for page transitions.

## FILE: `sources/base-system/glibc/sysdeps/s390/rawmemchr.c`
- **Purpose:** IFUNC resolver for `__rawmemchr`.
- **Important symbols:** chooses `RAWMEMCHR_Z13` on VX else default.
- **Integration/risk/study:** Standard resolver glue.

## FILE: `sources/base-system/glibc/sysdeps/s390/s390x-mcount.S`
- **Purpose:** Instantiates profiling entry points `_mcount` and `__fentry__` from shared template.
- **Important symbols/config:** Defines `MCOUNT_*` macros, includes `s390x-mcount.h`, weak alias `mcount`.
- **Integration/risk/study:** Connects compiler-inserted profiling calls to libc profiler backend.

## FILE: `sources/base-system/glibc/sysdeps/s390/s390x-mcount.h`
- **Purpose:** Template implementing register-preserving profiling trampolines.
- **Important symbols:** `C_SYMBOL_NAME(MCOUNT_SYMBOL)`, saves/restores call-clobbered regs, calls `__mcount_internal`.
- **Dependencies/integration/risk:** Must preserve ABI exactly; any clobber or wrong caller/callee address extraction invalidates profiling data or crashes instrumented code.

