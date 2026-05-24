# Research: sources/base-system/glibc/sysdeps/hppa/math-tests-snan-payload.h

Source group: `group-002695-becc54034696`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/hppa/Makefile`
- **Purpose:** HPPA-specific build knobs for glibc subdirs (`elf`, `csu`) and ABI declarations.
- **Key config:** `LDFLAGS-c_pic.os += -Wl,--unique=.text*`; `CFLAGS-rtld.c += -mdisable-fpregs`; `sysdep-dl-routines += dl-symaddr dl-fptr`; `long-double-fcts = no` (HPPA treats `long double` as 64-bit `double`).
- **Integration/deps:** Controls rtld/csu object selection and warning policy (`CFLAGS-dl-fptr.c = -Wno-error` due to known aliasing issues).
- **Risks/study notes:** Flags encode historical/toolchain workarounds; changing them can silently break loader behavior or ABI expectations.

## `sources/base-system/glibc/sysdeps/hppa/Versions`
- **Purpose:** Symbol version map for HPPA-specific exports.
- **Key symbols:** `GLIBC_PRIVATE`: `_dl_symbol_address`, `_dl_lookup_address`, `_dl_function_address`; `GLIBC_2.2`: `__clz_tab`.
- **Integration/deps:** Binds rtld-private interfaces used by libc and compatibility symbol exposure.
- **Risks/study notes:** Version-script changes are ABI-sensitive and can break old binaries/link-time resolution.

## `sources/base-system/glibc/sysdeps/hppa/__longjmp.c`
- **Purpose:** HPPA `__longjmp` restore path using inline assembly.
- **Key symbols/config:** Restores GPRs (`r3..r19,r27,r30,rp`) and FP callee-saves (`fr12..fr21`) from `jmp_buf`; coerces `val==0` to `1`.
- **Integration/deps:** Must match layout written by [`setjmp.S`](#sourcesbasesystemglibcsysdepshppasetjmps); optional `CHECK_SP`.
- **Risks/study notes:** Hard ABI coupling to offsets; inline asm clobber model is intentionally minimal; any layout drift is catastrophic.

## `sources/base-system/glibc/sysdeps/hppa/abort-instr.h`
- **Purpose:** Architecture-specific guaranteed crash primitive.
- **Key symbol:** `ABORT_INSTRUCTION` uses privileged `iitlbp`.
- **Integration/deps:** Used in fatal loader/startup paths (`dl-machine.h`, `dl-runtime.c`, `start.S`).
- **Risks/study notes:** Assumes instruction reliably traps in userspace across HPPA variants.

## `sources/base-system/glibc/sysdeps/hppa/add_n.S`
- **Purpose:** GMP-style limb addition routine `__mpn_add_n`.
- **Key behavior:** Adds equal-length limb vectors with carry chain; returns final carry in `%r28`.
- **Integration/deps:** Used by big integer internals in glibc’s imported GMP code paths.
- **Risks/study notes:** Tuned for cache/store contention; unrolling intentionally avoided.

## `sources/base-system/glibc/sysdeps/hppa/bsd-_setjmp.S`
- **Purpose:** BSD `_setjmp` entry point implemented as tail call.
- **Key behavior:** Branches to `__sigsetjmp` with `%r25=0` (no signal mask save).
- **Integration/deps:** Tail-call is required so unwind/setjmp state remains valid with longjmp.
- **Risks/study notes:** Converting to C/non-tail call would break semantics.

## `sources/base-system/glibc/sysdeps/hppa/bsd-setjmp.S`
- **Purpose:** BSD `setjmp` entry point wrapper.
- **Key behavior:** Tail-calls `__sigsetjmp` with `%r25=1` (save signal mask).
- **Integration/deps:** Depends on same tail-call constraint as `_setjmp`.
- **Risks/study notes:** ABI/call-frame details are intentionally minimal and fragile to refactoring.

## `sources/base-system/glibc/sysdeps/hppa/configure`
- **Purpose:** Generated autoconf probe script for HPPA assembler and loader constraints.
- **Key config output:** `ASM_LINE_SEP`, `HIDDEN_VAR_NEEDS_DYNAMIC_RELOC=1`, `PIE_UNSUPPORTED=1`.
- **Integration/deps:** Produced from `configure.ac`; affects `confdefs.h` and build feature gates.
- **Risks/study notes:** Encodes binutils compatibility policy (PIE disabled for old toolchains).

## `sources/base-system/glibc/sysdeps/hppa/configure.ac`
- **Purpose:** Source autoconf logic for HPPA checks.
- **Key config:** Assembler line separator detection (`!` preferred, fallback `;` in hacker mode), hidden-var reloc define, PIE unsupported define.
- **Integration/deps:** Regenerates `configure`.
- **Risks/study notes:** Probe assumptions tie to HPPA assembler syntax evolution.

## `sources/base-system/glibc/sysdeps/hppa/crti.S`
- **Purpose:** `.init`/`.fini` prologues and preinit registration for HPPA.
- **Key symbols:** `_init`, `_fini`, `gmon_initializer`, `.init_array` entry for `PREINIT_FUNCTION`.
- **Integration/deps:** Works with `crtn.S` epilogues; interacts with `__gmon_start__`, `__canonicalize_funcptr_for_compare`, `$$dyncall`.
- **Risks/study notes:** Handles weak `__gmon_start__` null-descriptor edge case to avoid runtime faults.

## `sources/base-system/glibc/sysdeps/hppa/crtn.S`
- **Purpose:** Completes `.init`/`.fini` with epilogues.
- **Key content:** Restores registers/returns; emits manual `.PARISC.unwind` entries for split functions.
- **Integration/deps:** Must mirror stack frame contract from `crti.S`.
- **Risks/study notes:** Unwind metadata is handcrafted because assembler can’t model split functions automatically.

## `sources/base-system/glibc/sysdeps/hppa/dl-fptr.c`
- **Purpose:** Core HPPA function-descriptor (plabel) allocation, caching, lookup-address canonicalization, and cleanup.
- **Key symbols:** `_dl_fptr_init`, `_dl_make_fptr`, `_dl_lookup_address`, `_dl_unmap`, `make_fptr_table`, `make_fdesc`, boot table/free-list/new table growth.
- **Integration/deps:** Depends on `dl-fptr.h`, `link_map_machine.fptr_table`, mmap/munmap, atomics, rtld fixup (`_dl_fixup`, `_dl_fix_reloc_arg`), HPPA PLT trampoline signature checks.
- **Risks/study notes:** Concurrency-heavy CAS paths; comments note ISO C aliasing concerns; relies on instruction-word pattern matching for lazy-resolve detection.

## `sources/base-system/glibc/sysdeps/hppa/dl-fptr.h`
- **Purpose:** HPPA function descriptor types and helper macros.
- **Key symbols/config:** `struct fdesc {ip,gp}`, `struct fdesc_table`, `_dl_boot_fptr_table`, `ELF_MACHINE_BOOT_FPTR_TABLE_LEN 64`, `ELF_MACHINE_LOAD_ADDRESS` asm macro.
- **Integration/deps:** Used by dynamic loader machine code and symbol resolution helpers.
- **Risks/study notes:** Boot table sizing must cover rtld symbols; load-address macro correctness is foundational.

## `sources/base-system/glibc/sysdeps/hppa/dl-irel.h`
- **Purpose:** IFUNC/IREL stubs for HPPA.
- **Key config:** `ELF_MACHINE_IREL 1` but `elf_ifunc_invoke`/`elf_irel` are no-op placeholders.
- **Integration/deps:** Satisfies generic build interfaces despite no real IFUNC implementation.
- **Risks/study notes:** Feature appears declared but effectively unsupported; future enablement requires real resolver logic.

## `sources/base-system/glibc/sysdeps/hppa/dl-lookupcfg.h`
- **Purpose:** HPPA-specific dynamic lookup/fixup configuration macros.
- **Key symbols/macros:** `ELF_FUNCTION_PTR_IS_SPECIAL`, `DL_UNMAP_IS_SPECIAL`, `DL_SYMBOL_ADDRESS`, `DL_LOOKUP_ADDRESS`, `DL_DT_FUNCTION_ADDRESS`, `DL_FIXUP_*`.
- **Integration/deps:** Bridges generic rtld flow to HPPA plabel semantics and special unmap behavior.
- **Risks/study notes:** Heavy macro indirection; plabel bit handling (`|2`, clear `~2`) is easy to misuse.

## `sources/base-system/glibc/sysdeps/hppa/dl-machine.h`
- **Purpose:** Main HPPA ELF dynamic loader machine backend.
- **Key symbols/config:** PLT/GOT constants, `PA_GP_RELOC`, bootstrap fdesc init, runtime setup for lazy binding, relocation handlers (`elf_machine_rela*`), `RTLD_START` assembly, relocation-class policy.
- **Integration/deps:** Central integration point for rtld startup, PLT trampolines, TLS relocs, symbol fixups, auditing hooks, and HPPA-specific ABI stack handling.
- **Risks/study notes:** Most critical/complex file in set; subtle races/orderings (atomic pair update), hand-encoded startup assembly, and mixed static/shared edge paths.

## `sources/base-system/glibc/sysdeps/hppa/dl-runtime.c`
- **Purpose:** HPPA extension over generic `elf/dl-runtime.c` for reloc-arg recovery.
- **Key symbol:** `_dl_fix_reloc_arg` scans `DT_JMPREL` to map a function descriptor back to relocation offset.
- **Integration/deps:** Called by trampoline when descriptor is partially relocated (`PA_GP_RELOC` path).
- **Risks/study notes:** Linear scan cost on miss; invalid pointer causes intentional abort.

## `sources/base-system/glibc/sysdeps/hppa/dl-runtime.h`
- **Purpose:** Runtime fixup helper declarations/macros.
- **Key symbols:** `_dl_fix_reloc_arg` prototype; `reloc_offset`/`reloc_index` clear `PA_GP_RELOC`.
- **Integration/deps:** Used by runtime fixup plumbing.
- **Risks/study notes:** Bit conventions must stay consistent with `dl-machine.h` and trampoline code.

## `sources/base-system/glibc/sysdeps/hppa/dl-symaddr.c`
- **Purpose:** HPPA symbol-to-address conversion for rtld interfaces.
- **Key behavior:** For `STT_FUNC`, returns plabel descriptor pointer with low bits set (`|2`); non-functions return raw value.
- **Integration/deps:** Uses `SYMBOL_ADDRESS` and `_dl_make_fptr`.
- **Risks/study notes:** Function/data pointer distinction is mandatory on HPPA.

## `sources/base-system/glibc/sysdeps/hppa/dl-trampoline.S`
- **Purpose:** Lazy-binding trampolines `_dl_runtime_resolve` and `_dl_runtime_profile`.
- **Key behavior:** Saves/restores ABI state, calls `_dl_fixup`/`_dl_profile_fixup`, handles `PA_GP_RELOC` fallback via `_dl_fix_reloc_arg`, supports audit pltexit path.
- **Integration/deps:** Must match PLT stub layout, gcc `__cffc` expectations, and loader fixup conventions.
- **Risks/study notes:** Extremely ABI-sensitive assembly; comments explicitly warn about instruction offset compatibility.

## `sources/base-system/glibc/sysdeps/hppa/elf-initfini.h`
- **Purpose:** Enables DT_INIT/DT_FINI handling.
- **Key config:** `#define ELF_INITFINI 1`.
- **Integration/deps:** Consumed by loader init/fini dispatch logic.
- **Risks/study notes:** Simple switch, but tied to crti/crtn/startup conventions.

## `sources/base-system/glibc/sysdeps/hppa/entry.h`
- **Purpose:** Defines canonical process entry address extraction.
- **Key symbols:** `_start`, `__canonicalize_funcptr_for_compare`, `ENTRY_POINT`.
- **Integration/deps:** Uses libgcc helper because entry is function descriptor-based.
- **Risks/study notes:** Pointer canonicalization dependency is external (`libgcc.so`).

## `sources/base-system/glibc/sysdeps/hppa/gccframe.h`
- **Purpose:** HPPA unwind register count override.
- **Key config:** `DWARF_FRAME_REGISTERS 89`.
- **Integration/deps:** Included before generic `gccframe.h`.
- **Risks/study notes:** Wrong register count breaks unwinding/debugging tools.

## `sources/base-system/glibc/sysdeps/hppa/get-rounding-mode.h`
- **Purpose:** Inline rounding-mode query for libc internals.
- **Key behavior:** Reads FPU control word via `_FPU_GETCW`, masks with `_FPU_HPPA_MASK_RM`.
- **Integration/deps:** `fenv.h`, `fpu_control.h`.
- **Risks/study notes:** Assumes HPPA control-word layout/mask correctness.

## `sources/base-system/glibc/sysdeps/hppa/jmpbuf-offsets.h`
- **Purpose:** Offset macro for stack pointer slot inside `jmp_buf`.
- **Key config:** `JB_SP (76/4)`.
- **Integration/deps:** Used by unwind logic.
- **Risks/study notes:** Must stay synchronized with `setjmp.S` layout.

## `sources/base-system/glibc/sysdeps/hppa/jmpbuf-unwind.h`
- **Purpose:** Defines frame-unwind test against saved `jmp_buf`.
- **Key macro:** `_JMPBUF_UNWINDS` compares address with demangled saved SP.
- **Integration/deps:** Depends on `JB_SP` and setjmp ABI.
- **Risks/study notes:** Stack-growth direction assumptions matter.

## `sources/base-system/glibc/sysdeps/hppa/ldsodefs.h`
- **Purpose:** HPPA auditing hook members injected into loader defs.
- **Key config:** `ARCH_PLTENTER_MEMBERS` / `ARCH_PLTEXIT_MEMBERS` for `hppa_gnu_pltenter/pltexit`.
- **Integration/deps:** `#include_next <ldsodefs.h>` extension pattern.
- **Risks/study notes:** Signature mismatch would break LD_AUDIT ABI.

## `sources/base-system/glibc/sysdeps/hppa/libc-tls.c`
- **Purpose:** HPPA TLS address resolver override.
- **Key behavior:** `__tls_get_addr` returns `THREAD_DTV()[1].pointer.val + ti_offset` for static-linker-optimized model.
- **Integration/deps:** Includes generic `csu/libc-tls.c` and `dl-tls.h`.
- **Risks/study notes:** Assumes module 1 and PT_TLS presence in static binaries as documented.

## `sources/base-system/glibc/sysdeps/hppa/libgcc-compat.c`
- **Purpose:** Backward compatibility symbol for old libgcc consumers.
- **Key symbols:** Versioned `__clz_tab` via `symbol_version(__clz_tab_internal, __clz_tab, GLIBC_2.2)`.
- **Integration/deps:** Guarded by `SHLIB_COMPAT(libc, GLIBC_2_0, GLIBC_2_2_6)`.
- **Risks/study notes:** ABI compatibility payload; table content should remain stable.

## `sources/base-system/glibc/sysdeps/hppa/linkmap.h`
- **Purpose:** HPPA machine-specific `link_map` extension.
- **Key fields:** `fptr_table_len`, `fptr_table`.
- **Integration/deps:** Used by function descriptor management (`dl-fptr.c`, `dl-machine.h`).
- **Risks/study notes:** Structure layout is runtime-critical for loader internals.

## `sources/base-system/glibc/sysdeps/hppa/lshift.S`
- **Purpose:** GMP-style limb left shift `__mpn_lshift`.
- **Key behavior:** Shifts vector by `cnt`, writes result vector, returns carry limb.
- **Integration/deps:** Big-int low-level operations.
- **Risks/study notes:** Uses HPPA shift/merge instructions (`vshd`, `mtsar`); count semantics must match callers.

## `sources/base-system/glibc/sysdeps/hppa/machine-gmon.h`
- **Purpose:** Profiling hook ABI declarations for `mcount`.
- **Key config:** `_MCOUNT_DECL` maps to `_mcount(from,self)`; `MCOUNT` macro marker.
- **Integration/deps:** gprof/gmon integration on HPPA.
- **Risks/study notes:** Relies on GCC passing correct arguments directly.

## `sources/base-system/glibc/sysdeps/hppa/math-tests-snan-payload.h`
- **Purpose:** Test expectation tuning for signaling-NaN payload behavior.
- **Key config:** `SNAN_TESTS_PRESERVE_PAYLOAD 0`.
- **Integration/deps:** Math test framework config.
- **Risks/study notes:** Documents architecture behavior so failures aren’t misclassified.

## `sources/base-system/glibc/sysdeps/hppa/memcopy.h`
- **Purpose:** HPPA override for word merge primitive in memcopy algorithms.
- **Key behavior:** Replaces `MERGE` macro with inline asm (`shrpw`/`shrpd`) and `_Static_assert` on `OPSIZ`.
- **Integration/deps:** Extends generic `memcopy.h`.
- **Risks/study notes:** Performance/correctness hinge on compiler constraint handling and `sar` usage.

## `sources/base-system/glibc/sysdeps/hppa/nan-high-order-bit.h`
- **Purpose:** Declares HPPA NaN quiet/signaling bit convention.
- **Key config:** `HIGH_ORDER_BIT_IS_SET_FOR_SNAN 1`.
- **Integration/deps:** Used by math/NaN handling logic.
- **Risks/study notes:** Counter to common IEEE-754-2008 interpretation; easy portability trap.

## `sources/base-system/glibc/sysdeps/hppa/preconfigure`
- **Purpose:** Canonicalizes machine tuple for HPPA variants pre-configure.
- **Key mapping:** `hppa*64* -> hppa/hppa64`; otherwise `hppa -> hppa/hppa1.1`.
- **Integration/deps:** Early build-system dispatch.
- **Risks/study notes:** Wrong canonicalization selects wrong sysdeps tree.

## `sources/base-system/glibc/sysdeps/hppa/rshift.S`
- **Purpose:** GMP-style limb right shift `__mpn_rshift`.
- **Key behavior:** Shifts vector right by `cnt`, stores result, returns carry-out limb.
- **Integration/deps:** Low-level multiprecision arithmetic.
- **Risks/study notes:** `vshd`/loop edge handling must preserve exact limb ordering.

## `sources/base-system/glibc/sysdeps/hppa/setjmp.S`
- **Purpose:** HPPA `__sigsetjmp` state capture implementation.
- **Key behavior:** Saves callee GPRs, PIC/static link regs, SP, RP, and FP callee-saves to fixed layout (168 bytes), then tail-branches to `__sigjmp_save`.
- **Integration/deps:** Layout consumed by `__longjmp.c`, `jmpbuf-offsets.h`.
- **Risks/study notes:** Contains explicit historical padding; offset drift breaks longjmp/unwinding.

## `sources/base-system/glibc/sysdeps/hppa/shlib-versions`
- **Purpose:** Shared-library dependency baseline metadata.
- **Key config:** `libgcc_s=4`.
- **Integration/deps:** Influences glibc/libgcc compatibility declarations.
- **Risks/study notes:** Version floor impacts runtime linker compatibility on older systems.

## `sources/base-system/glibc/sysdeps/hppa/sotruss-lib.c`
- **Purpose:** HPPA implementation of sotruss audit callbacks.
- **Key symbols:** `la_hppa_gnu_pltenter`, `la_hppa_gnu_pltexit`; sets `HAVE_ARCH_PLTENTER/EXIT`.
- **Integration/deps:** Uses generic `elf/sotruss-lib.c` helpers (`print_enter/print_exit`) and HPPA audit structs.
- **Risks/study notes:** `la_hppa_gnu_pltenter` returns `sym->st_value` directly; assumes calling convention compatibility.

## `sources/base-system/glibc/sysdeps/hppa/stackinfo.h`
- **Purpose:** Architecture stack model declarations.
- **Key config:** Default stack perms `RWX`; `_STACK_GROWS_UP 1`.
- **Integration/deps:** Used by stack setup/protection logic.
- **Risks/study notes:** Up-growing stack is unusual; generic assumptions often invert.

## `sources/base-system/glibc/sysdeps/hppa/start.S`
- **Purpose:** User program entry `_start` for HPPA ELF.
- **Key behavior:** Constructs libc start-call frame, loads `main` and `__libc_start_main` plabels, sets args including `rtld_fini`, then calls `__libc_start_main`; traps if return.
- **Integration/deps:** Couples with rtld `RTLD_START`, HPPA plabel ABI, `entry.h` canonicalization.
- **Risks/study notes:** Critical ABI boundary; comments note reliance on PLABEL32 reloc strategy for compatibility.

## `sources/base-system/glibc/sysdeps/hppa/string-fzb.h`
- **Purpose:** Fast boolean zero/equality byte detection primitives.
- **Key symbols:** `has_zero`, `has_eq`, `has_zero_eq` via `asm goto`; asserts 32-bit `op_t`.
- **Integration/deps:** Used by optimized string routines.
- **Risks/study notes:** Branch-oriented asm semantics are compiler-sensitive.

## `sources/base-system/glibc/sysdeps/hppa/string-fzc.h`
- **Purpose:** Zero/equality byte index computation helpers.
- **Key symbols:** `index_first_zero/eq/zero_eq/zero_ne`, `index_last_zero/eq`; byte tests with `extrw`.
- **Integration/deps:** Shared by string/memory search implementations.
- **Risks/study notes:** Manual byte-order/index mapping is easy to regress; tuned due to no `clz/ctz`.

## `sources/base-system/glibc/sysdeps/hppa/string-fzi.h`
- **Purpose:** Generic find-mask to first/last index conversion.
- **Key symbols:** `index_first`, `index_last`; HPPA byte-test sequence.
- **Integration/deps:** Includes `string-fza.h`/`string-optype.h`.
- **Risks/study notes:** Same no-`clz/ctz` tradeoff; depends on mask encoding conventions.

## `sources/base-system/glibc/sysdeps/hppa/sub_n.S`
- **Purpose:** GMP-style limb subtraction `__mpn_sub_n`.
- **Key behavior:** Subtracts equal-length vectors with borrow propagation; returns final borrow flag encoding in `%r28`.
- **Integration/deps:** Big-int arithmetic internals.
- **Risks/study notes:** Carry/borrow return convention must match callers exactly.

## `sources/base-system/glibc/sysdeps/hppa/sysdep.h`
- **Purpose:** HPPA assembler/syscall macro layer over generic sysdeps.
- **Key config:** Forces `ASM_LINE_SEP !`; defines `ENTRY`, `END`, syscall pseudo macros, label helpers.
- **Integration/deps:** Included by most HPPA assembly sources.
- **Risks/study notes:** Macro-level ABI/codegen conventions; incorrect changes ripple widely.

## `sources/base-system/glibc/sysdeps/hppa/thread_pointer.h`
- **Purpose:** Thread pointer read/write intrinsics for HPPA.
- **Key symbols:** `__thread_pointer()` reads `cr27`; `__set_thread_pointer()` writes via privileged sequence (`ble` path).
- **Integration/deps:** TLS runtime and threading internals.
- **Risks/study notes:** Control-register manipulation is architecture- and privilege-sequence-sensitive.

## `sources/base-system/glibc/sysdeps/hppa/tininess.h`
- **Purpose:** Floating-point underflow tininess policy.
- **Key config:** `TININESS_AFTER_ROUNDING 1`.
- **Integration/deps:** Math/fenv behavior configuration.
- **Risks/study notes:** Affects edge-case exception/results near underflow thresholds.

## `sources/base-system/glibc/sysdeps/hppa/tst-audit.h`
- **Purpose:** HPPA-specific aliases for audit test harness.
- **Key config:** Maps generic test names to `la_hppa_gnu_pltenter/pltexit` and HPPA register/retval structs.
- **Integration/deps:** Used by rtld audit tests.
- **Risks/study notes:** Test glue must match architecture callback ABI exactly.

## `sources/base-system/glibc/sysdeps/hppa/utmp-size.h`
- **Purpose:** HPPA fixed struct sizes for utmp/lastlog compatibility tests.
- **Key config:** `UTMP_SIZE 384`, `LASTLOG_SIZE 292`.
- **Integration/deps:** ABI/layout validation in libc login/accounting interfaces.
- **Risks/study notes:** Any struct packing drift would surface as ABI breakage.

