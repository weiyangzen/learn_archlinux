# Research: sources/base-system/glibc/sysdeps/sparc/atomic-machine.h

Source group: `group-003025-e7d9096236fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sparc/Makefile`
- **Purpose:** SPARC-specific glibc build rules by subdir (`gmon`, `csu`, `elf`, `nscd`).
- **Important symbols/config:** `long-double-fcts = yes`; `sysdep_routines += sparc-mcount`; PIC flags for `crti.S/crtn.S`; `test-xfail-check-wx-segment = *` for `elf`; `routines += cpu_relax`; `ASFLAGS-.os += -fPIC`.
- **Dependencies:** glibc top-level make variables (`subdir`, routine lists, test vars).
- **Integration role:** Injects SPARC behavior into profiling, startup objects, loader tests, nscd spin-loop support, assembler PIC handling.
- **Risks/study notes:** W^X test is globally xfailed in `elf` on SPARC due to PLT rewriting; can mask real regressions if behavior changes.

### `sources/base-system/glibc/sysdeps/sparc/Subdirs`
- **Purpose:** Adds SPARC subcomponent directories.
- **Important symbols/config:** `soft-fp`.
- **Dependencies:** glibc sysdeps directory resolution.
- **Integration role:** Ensures software floating-point support code is in SPARC sysdeps search path.
- **Risks/study notes:** Minimal file; real behavior lives in `soft-fp` subtree.

### `sources/base-system/glibc/sysdeps/sparc/abort-instr.h`
- **Purpose:** Defines architecture abort trap instruction.
- **Important symbols/config:** `ABORT_INSTRUCTION` -> `asm ("unimp 0xf00")`.
- **Dependencies:** Compiler inline asm support for SPARC.
- **Integration role:** Used by generic abort/assert paths needing a guaranteed crash instruction.
- **Risks/study notes:** Assumes `unimp` reliably faults on all supported SPARC modes.

### `sources/base-system/glibc/sysdeps/sparc/atomic-machine.h`
- **Purpose:** SPARC atomic barrier and spin-wait primitives (v9).
- **Important symbols/config:** `atomic_full_barrier`, `atomic_read_barrier`, `atomic_write_barrier`, `atomic_spin_nop()` -> `__cpu_relax()`.
- **Dependencies:** `__sparc_v9__`, assembler `membar`, external `__cpu_relax`.
- **Integration role:** Backend for glibc atomic/memory-ordering abstractions on SPARC.
- **Risks/study notes:** No definitions outside v9 block; non-v9 behavior must be supplied elsewhere in sysdeps chain.

### `sources/base-system/glibc/sysdeps/sparc/backtrace.c`
- **Purpose:** Implements `__backtrace`/`backtrace` on SPARC.
- **Important symbols/config:** `struct layout` frame layout; `backtrace_helper`; fallback stack walk using `%fp/%i7` and `BACKTRACE_STACK_BIAS`; weak alias to `backtrace`.
- **Dependencies:** libgcc unwinder via `unwind-link.h` (`_Unwind_Backtrace`, `_Unwind_GetIP`, `_Unwind_GetCFA`), `backtrace_flush_register_windows()`, SPARC register-window conventions.
- **Integration role:** Runtime stack unwinding for debugging/profiling APIs.
- **Risks/study notes:** Dual-path unwind (libgcc vs manual) increases complexity; manual walk depends on precise frame format and register-window flushing correctness.

### `sources/base-system/glibc/sysdeps/sparc/configure`
- **Purpose:** Autoconf-generated local configure fragment placeholder.
- **Important symbols/config:** None beyond comment header.
- **Dependencies:** generated from `configure.ac`.
- **Integration role:** Hook point in glibc configure flow for SPARC (currently no checks).
- **Risks/study notes:** Empty now; future SPARC probes would land here.

### `sources/base-system/glibc/sysdeps/sparc/configure.ac`
- **Purpose:** Source fragment for SPARC configure logic.
- **Important symbols/config:** `GLIBC_PROVIDES`.
- **Dependencies:** top-level glibc autoconf macros.
- **Integration role:** Declares presence of local configure fragment; no extra tests.
- **Risks/study notes:** No architecture-specific configure validation here.

### `sources/base-system/glibc/sysdeps/sparc/cpu_relax.c`
- **Purpose:** Implements `__cpu_relax` busy-wait hint via IFUNC on SPARC v9.
- **Important symbols/config:** `__cpu_relax_generic` (repeated `rd %ccr`), `__cpu_relax_pause` (`wr ... %asr27`), `sparc_libc_ifunc` dispatch on `HWCAP_SPARC_PAUSE`.
- **Dependencies:** `sparc-ifunc.h`, hwcap bits, IFUNC runtime resolution.
- **Integration role:** Provides `atomic_spin_nop()` target and nscd spin-loop primitive.
- **Risks/study notes:** Correct hwcap detection is critical; pause instruction path is CPU-feature dependent.

### `sources/base-system/glibc/sysdeps/sparc/crti.S`
- **Purpose:** Prologue/start of `.init` and `.fini` sections; defines `_init`/`_fini`.
- **Important symbols/config:** `PREINIT_FUNCTION` (default `__gmon_start__`), weak/hidden handling, `STACKFRAME_SIZE` by `__arch64__`, PIC GOT setup macros, call to preinit hook.
- **Dependencies:** `libc-symbols.h`, `sysdep.h`, linker semantics for `_init/_fini`, PIC relocations.
- **Integration role:** Startup/teardown scaffolding linked into executables/shared objects.
- **Risks/study notes:** SPARC PIC/GOT sequence has strict relocation-offset coupling; fragile to instruction reordering.

### `sources/base-system/glibc/sysdeps/sparc/crtn.S`
- **Purpose:** Epilogues for `.init` and `.fini`.
- **Important symbols/config:** `jmp %i7 + 8; restore` in both sections.
- **Dependencies:** SPARC calling convention/register windows.
- **Integration role:** Completes prologues emitted by `crti.S`.
- **Risks/study notes:** Must stay paired with `crti.S` prologue conventions.

### `sources/base-system/glibc/sysdeps/sparc/dl-dtprocnum.h`
- **Purpose:** Declares count of SPARC processor-specific dynamic tags.
- **Important symbols/config:** `DT_THISPROCNUM DT_SPARC_NUM`.
- **Dependencies:** ELF/SPARC dynamic tag definitions.
- **Integration role:** Used by dynamic linker internals sizing tables/logic for proc-specific DT entries.
- **Risks/study notes:** Depends on correct `DT_SPARC_NUM` from ELF headers.

### `sources/base-system/glibc/sysdeps/sparc/dl-lookupcfg.h`
- **Purpose:** SPARC fixup value/relocation configuration for dynamic symbol lookup and PLT fixups.
- **Important symbols/config:** `DL_FIXUP_VALUE_TYPE`, conversion macros, `DL_SPARC_FIXUP` (32/64 split), `DL_FIXUP_BINDNOW_RELOC` logic.
- **Dependencies:** `ElfW`, `PLTREL`, relocation structs, `sparc_fixup_plt` / `sparc64_fixup_plt`, loader audit flow.
- **Integration role:** Bridges generic `_dl_fixup` machinery to SPARC PLT relocation semantics.
- **Risks/study notes:** Bind-now vs lazy path differences are subtle; wrong branch can break auditing/fixups. File has typo in comment (“tail cail”) but functional macros are key.

### `sources/base-system/glibc/sysdeps/sparc/elf-initfini.h`
- **Purpose:** Enables loader support for `DT_INIT`/`DT_FINI`.
- **Important symbols/config:** `#define ELF_INITFINI 1`.
- **Dependencies:** dynamic loader generic init/fini logic.
- **Integration role:** Architecture opt-in for classic init/fini entry handling.
- **Risks/study notes:** Simple feature gate; interacts with `crti/crtn` and linker-produced tags.

### `sources/base-system/glibc/sysdeps/sparc/gccframe.h`
- **Purpose:** SPARC override for unwind register count before including generic gcc frame defs.
- **Important symbols/config:** `FIRST_PSEUDO_REGISTER 101`.
- **Dependencies:** `sysdeps/generic/gccframe.h`.
- **Integration role:** Tunes unwind metadata interpretation for SPARC register file.
- **Risks/study notes:** Incorrect register count would corrupt frame unwinding behavior.

### `sources/base-system/glibc/sysdeps/sparc/ldsodefs.h`
- **Purpose:** Extends runtime loader audit hook struct members for SPARC PLT enter/exit callbacks.
- **Important symbols/config:** `ARCH_PLTENTER_MEMBERS`, `ARCH_PLTEXIT_MEMBERS` with `sparc32_*` and `sparc64_*` function pointers.
- **Dependencies:** `elf.h`, audit ABI structs (`La_sparc*`), then `#include_next <ldsodefs.h>`.
- **Integration role:** Injects SPARC-specific audit callback signatures into ld.so internal data structures.
- **Risks/study notes:** Signature mismatch risk is high-impact. `sparc64_gnu_pltexit` uses `La_sparc32_*` types in this file, worth verifying against ABI headers.

### `sources/base-system/glibc/sysdeps/sparc/machine-gmon.h`
- **Purpose:** SPARC gprof/mcount interface declarations.
- **Important symbols/config:** namespace remap `mcount_internal -> __mcount_internal`; `_MCOUNT_DECL`; empty `MCOUNT` macro.
- **Dependencies:** `sysdep.h`, profiling runtime.
- **Integration role:** Connects generic gmon instrumentation points to SPARC assembly implementation.
- **Risks/study notes:** Depends on external assembly entry (`_mcount`) and internal handler contract.

### `sources/base-system/glibc/sysdeps/sparc/mempcpy.S`
- **Purpose:** Declares implementation location.
- **Important symbols/config:** comment: `mempcpy is in memcpy.S`.
- **Dependencies:** SPARC `memcpy.S`.
- **Integration role:** Avoids duplicate implementation; keeps symbol mapping/documentation clear.
- **Risks/study notes:** Real behavior/perf must be studied in `memcpy.S` not here.

### `sources/base-system/glibc/sysdeps/sparc/preconfigure`
- **Purpose:** Maps incoming machine triplets to SPARC sysdeps directory hierarchy.
- **Important symbols/config:** case mapping to `machine=sparc/sparc32`, `sparc/sparc32/sparcv9`, or `sparc/sparc64`; `base_machine=sparc`.
- **Dependencies:** configure `machine` canonicalization flow.
- **Integration role:** Determines which SPARC variant directories participate in sysdeps resolution.
- **Risks/study notes:** Triplet pattern coverage controls feature selection; misclassification can pick wrong ABI path.

### `sources/base-system/glibc/sysdeps/sparc/sparc-ifunc.h`
- **Purpose:** SPARC helper macros for IFUNC declarations/redirections in libc/libm.
- **Important symbols/config:** `sparc_libc_ifunc_redirected`, `sparc_libm_ifunc`, `sparc_libc_ifunc`, hidden-def helper for shared builds.
- **Dependencies:** `sysdep.h`, `__ifunc`, `libm_ifunc_init`, symbol visibility macros.
- **Integration role:** Standardizes hwcap-based runtime function selection patterns.
- **Risks/study notes:** IFUNC and hidden aliasing errors can cause symbol resolution bugs that are hard to diagnose.

### `sources/base-system/glibc/sysdeps/sparc/sparc-mcount.S`
- **Purpose:** SPARC assembly entry for profiling hook.
- **Important symbols/config:** `_mcount` captures caller/callee PCs (`%i7` to `%o0`, `%o7` to `%o1`) then branches to `__mcount_internal`; weak alias `mcount`.
- **Dependencies:** `sysdep.h`, C handler in gmon subsystem.
- **Integration role:** Low-level instrumentation trampoline used by profiling builds.
- **Risks/study notes:** Register/call-sequence correctness is critical; any ABI drift breaks profiling data.

### `sources/base-system/glibc/sysdeps/sparc/stackinfo.h`
- **Purpose:** SPARC stack growth/protection defaults.
- **Important symbols/config:** `_STACK_GROWS_DOWN 1`; `DEFAULT_STACK_PROT_PERMS (PROT_READ|PROT_WRITE|PROT_EXEC)`.
- **Dependencies:** includes `elf.h`; relies on generic mmap/prot constants through broader include context.
- **Integration role:** Supplies architecture stack assumptions to runtime/loader code.
- **Risks/study notes:** Default executable stack is security-relevant; overridden by `PT_GNU_STACK` when present.

### `sources/base-system/glibc/sysdeps/sparc/sysdep.h`
- **Purpose:** Core SPARC sysdep macros, especially assembler-side PIC thunks and symbol entry/exit wrappers.
- **Important symbols/config:** `SPARC_PIC_THUNK*`, `SETUP_PIC_REG*`, overridden `ENTRY/END`, `ENTRY_NOCFI/END_NOCFI`, `LOC`; includes `bits/hwcap.h`.
- **Dependencies:** assembler, ELF relocations (`_GLOBAL_OFFSET_TABLE_`), CFI macros from broader glibc asm framework.
- **Integration role:** Foundational macro layer used by many SPARC asm sources.
- **Risks/study notes:** Comments explicitly warn offset sensitivity around GOT references; edits can silently break relocation correctness or performance.

### `sources/base-system/glibc/sysdeps/sparc/thread_pointer.h`
- **Purpose:** Inline accessor for thread pointer register.
- **Important symbols/config:** `__thread_pointer()` returns `%g7`.
- **Dependencies:** SPARC TLS convention storing TP in `%g7`.
- **Integration role:** Used by TLS/runtime code requiring direct TP reads.
- **Risks/study notes:** Hard-codes ABI register choice; incompatible if ABI conventions differ.

### `sources/base-system/glibc/sysdeps/sparc/unwind-arch.h`
- **Purpose:** SPARC feature flags for dynamic unwind-link integration.
- **Important symbols/config:** `UNWIND_LINK_GETIP 1`, `UNWIND_LINK_FRAME_STATE_FOR 1`, `UNWIND_LINK_FRAME_ADJUSTMENT 0`, empty extra fields/init hooks.
- **Dependencies:** generic unwind-link framework.
- **Integration role:** Configures which libgcc unwinder entrypoints/fields are used on SPARC.
- **Risks/study notes:** Mis-set feature flags would break backtrace/unwind behavior.

### `sources/base-system/glibc/sysdeps/sparc/utmp-size.h`
- **Purpose:** Fixed struct-size constants for SPARC ABI/user accounting files.
- **Important symbols/config:** `UTMP_SIZE 384`, `LASTLOG_SIZE 292`.
- **Dependencies:** utmp/lastlog ABI compatibility expectations.
- **Integration role:** Ensures consistent on-disk/interprocess layout sizing in glibc compatibility code.
- **Risks/study notes:** These constants are ABI-sensitive; changes would risk binary/data-format incompatibility.

