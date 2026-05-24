# Research: sources/virtualization-containers/qemu/linux-user/x86_64/target_errno_defs.h

Source group: `group-036512-c5d9330d1398`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-user/x86_64/Makefile.vdso`
- **Purpose:** Builds the x86_64 linux-user replacement VDSO shared object (`vdso.so`) for tests/target packaging.
- **Key config/symbols:** Includes `config-target.mak`; defines `SUBDIR`; build rule links with `-nostdlib -shared`, SONAME `linux-vdso.so.1`, build-id `sha1`, dual hash style, and custom linker script `vdso.ld`.
- **Dependencies:** `vdso.S`, `vdso.ld`, toolchain `CC`, target config from TCG test build dir.
- **Integration role:** Produces the VDSO blob consumed by linux-user x86_64 runtime inclusion flow.
- **Risks:** Tight coupling to linker behavior and flags; any mismatch with runtime expectations (SONAME/symbol map/layout) can break guest signal/time paths.

## `sources/virtualization-containers/qemu/linux-user/x86_64/cpu_loop.c`
- **Purpose:** Reuses i386 linux-user CPU loop implementation for x86_64 target.
- **Key config/symbols:** Single include of `../i386/cpu_loop.c`.
- **Dependencies:** i386 cpu loop source provides actual logic.
- **Integration role:** Avoids duplicate execution-loop logic between i386/x86_64 user emulation.
- **Risks:** x86_64 behavior depends on i386 file conditionals; regressions there can silently affect this target.

## `sources/virtualization-containers/qemu/linux-user/x86_64/elfload.c`
- **Purpose:** x86_64 ELF/linux-user hooks for CPU model, HWCAP/platform exposure, guest commpage setup, and core-reg dump mapping.
- **Key symbols/config:** `get_elf_cpu_model()` => `"max"`; `get_elf_hwcap()` from `features[FEAT_1_EDX]`; `get_elf_platform()` => `"x86_64"`; `init_guest_commpage()` marks vsyscall page executable/valid; `elf_core_copy_regs()` populates `target_elf_gregset_t`.
- **Dependencies:** `target_elf.h`, CPU/env/task-state helpers, page flag APIs, global `reserved_va`, target constants like `TARGET_VSYSCALL_PAGE`.
- **Integration role:** Bridges emulated CPU state to guest-visible ELF aux/core-dump conventions.
- **Risks:** Reserved VA conflict hard-exits; register field mapping must stay exact for debugger/core compatibility; HWCAP exposure tied to selected feature word only.

## `sources/virtualization-containers/qemu/linux-user/x86_64/meson.build`
- **Purpose:** Meson-side syscall header generation registration and VDSO inclusion for x86_64 linux-user.
- **Key config/symbols:** Adds `'x86_64'` generator using `syscallhdr.sh`; creates `vdso_inc = gen_vdso.process('vdso.so')`; conditionally adds to `linux_user_ss` when `TARGET_X86_64`.
- **Dependencies:** `sh`, `gen_vdso` helper object, `syscallhdr.sh`, `vdso.so`.
- **Integration role:** Hooks architecture artifacts into build graph.
- **Risks:** Broken generator args or missing `vdso.so` disrupt linux-user build.

## `sources/virtualization-containers/qemu/linux-user/x86_64/signal.c`
- **Purpose:** Reuses i386 signal emulation while forcing x86_64 signal header selection.
- **Key config/symbols:** `#define I386_TARGET_SIGNAL_H` before including `../i386/signal.c`.
- **Dependencies:** i386 signal core plus x86_64 `target_signal.h` behavior.
- **Integration role:** Shared signal machinery with target-specific constants/ABI definitions.
- **Risks:** Macro-guard coupling is fragile; i386-side refactors can unintentionally alter x86_64 semantics.

## `sources/virtualization-containers/qemu/linux-user/x86_64/sockbits.h`
- **Purpose:** Uses generic socket bit definitions for x86_64 linux-user.
- **Dependencies:** `../generic/sockbits.h`.
- **Integration role:** Confirms no x86_64-specific socket bit overrides.
- **Risks:** If kernel ABI diverges, generic mapping may become stale for this target.

## `sources/virtualization-containers/qemu/linux-user/x86_64/syscall_64.tbl`
- **Purpose:** Source syscall-number table for x86_64 (common/64/x32 ABI entries).
- **Key config/symbols:** Canonical rows `<nr> <abi> <name> <entry...>`; includes legacy x32 remapped range `512-547`; contains modern syscalls up to `462` (`mseal`).
- **Dependencies:** Consumed by `syscallhdr.sh` to emit target syscall header macros.
- **Integration role:** Central ABI contract for syscall dispatch numbering in linux-user.
- **Risks:** Any numbering drift from kernel tables causes wrong syscall translation; mixed ABI (`common`, `64`, `x32`) handling errors are high impact.

## `sources/virtualization-containers/qemu/linux-user/x86_64/syscall_nr.h`
- **Purpose:** x86_64 syscall-number include shim.
- **Key symbols/config:** Includes generated `syscall_64_nr.h`.
- **Dependencies:** Build-generated header from table/script pipeline.
- **Integration role:** Stable include point for consumers regardless of generation details.
- **Risks:** Missing generated file breaks compile; include indirection can hide generation failures until late.

## `sources/virtualization-containers/qemu/linux-user/x86_64/syscallhdr.sh`
- **Purpose:** Generates `TARGET_NR_*` macro headers from syscall table input.
- **Key config/symbols:** ABI filter regex from `($3)`; optional name `prefix` and numeric `offset`; deterministic `sort -n`; auto include-guard derivation from output filename.
- **Dependencies:** POSIX shell tools (`grep`, `sort`, `sed`, `tr`, `basename`), table format consistency.
- **Integration role:** Build-time transformation layer between kernel-style tables and QEMU target headers.
- **Risks:** Parsing assumes whitespace/column shape; malformed rows or unusual names can produce wrong macros silently.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_cpu.h`
- **Purpose:** Reuses i386 target CPU definitions for x86_64 linux-user.
- **Dependencies:** `../i386/target_cpu.h`.
- **Integration role:** Shared x86 family CPU-target interface.
- **Risks:** Architecture-specific edge cases rely on i386 header guards/conditionals.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_elf.h`
- **Purpose:** x86_64 ELF target traits and core-dump register container type.
- **Key symbols/config:** `ELFCLASS64`, `EM_X86_64`, `VDSO_HEADER "vdso.c.inc"`, feature flags (`HAVE_ELF_HWCAP`, `HAVE_ELF_PLATFORM`, `HAVE_ELF_CORE_DUMP`, `HAVE_GUEST_COMMPAGE`), `target_elf_gregset_t`.
- **Dependencies:** `target_ptrace.h` for `target_user_regs_struct`.
- **Integration role:** Drives generic ELF loader/core code through target-specific macros/types.
- **Risks:** Wrong constants or type size mismatch breaks loader behavior and core dump compatibility.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_errno_defs.h`
- **Purpose:** Declares x86_64 target uses generic errno mapping.
- **Dependencies:** `../generic/target_errno_defs.h`.
- **Integration role:** Keeps errno translation unified.
- **Risks:** If x86_64-specific errno divergence appears, generic include would be insufficient.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_fcntl.h`
- **Purpose:** Declares x86_64 target uses generic fcntl constants/structures.
- **Dependencies:** `../generic/fcntl.h`.
- **Integration role:** Avoids per-arch duplication.
- **Risks:** ABI drift vs generic definitions would affect open/fcntl syscall correctness.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_mman.h`
- **Purpose:** Defines x86_64-specific mmap base constants, then imports generic mman layer.
- **Key symbols/config:** `TASK_UNMAPPED_BASE` from virtual address space thirds; `ELF_ET_DYN_BASE` as `TASK_UNMAPPED_BASE * 2`.
- **Dependencies:** Target page macros/VA bits from broader target config; `../generic/target_mman.h`.
- **Integration role:** Influences guest virtual memory layout and PIE load base choices.
- **Risks:** Incorrect base math can raise mapping collisions or loader placement regressions.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_prctl.h`
- **Purpose:** Marker file stating no special x86_64 prctl additions.
- **Integration role:** Explicitly documents “no override”.
- **Risks:** Easy to overlook if new prctl arch-specific behavior becomes necessary.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_proc.h`
- **Purpose:** Marker file stating no target-specific `/proc` support.
- **Integration role:** Placeholder for possible future x86_64 proc customizations.
- **Risks:** Missing overrides may surface only when guest tooling expects arch-specific proc details.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_ptrace.h`
- **Purpose:** Defines x86_64 guest user-register struct for ptrace/core interfaces.
- **Key symbols/config:** `struct target_user_regs_struct` with full x86_64 GPRs, segment selectors, FS/GS bases.
- **Dependencies:** `abi_ulong` type from broader target headers.
- **Integration role:** Canonical register layout used by core dump emission and ptrace-facing code.
- **Risks:** Field order/width mismatches are critical ABI breakages for debuggers and crash tooling.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_resource.h`
- **Purpose:** Uses generic resource-limit definitions.
- **Dependencies:** `../generic/target_resource.h`.
- **Integration role:** Shared rlimit/resource ABI mapping.
- **Risks:** Target-specific deviations would require override not present here.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_signal.h`
- **Purpose:** x86_64 signal ABI flags layered on generic signal definitions.
- **Key symbols/config:** `TARGET_SA_RESTORER = 0x04000000`; `TARGET_ARCH_HAS_SIGTRAMP_PAGE = 0` with note that `SA_RESTORER` is mandatory.
- **Dependencies:** `../generic/signal.h`.
- **Integration role:** Controls signal frame/restorer behavior in linux-user emulation.
- **Risks:** Wrong restorer semantics can cause signal-return crashes or libc incompatibility.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_structs.h`
- **Purpose:** x86_64 overrides for target data structures, mainly SysV semaphore descriptor layout.
- **Key symbols/config:** Includes generic structs; defines `TARGET_SEMID64_DS`; custom `struct target_semid64_ds` with always-present padding fields.
- **Dependencies:** `../generic/target_structs.h`, IPC permission types.
- **Integration role:** Ensures struct packing/field positions match x86 kernel/userspace ABI.
- **Risks:** Struct layout mismatch causes subtle IPC syscall corruption.

## `sources/virtualization-containers/qemu/linux-user/x86_64/target_syscall.h`
- **Purpose:** x86_64 syscall/ABI constants and target structs for LDT/IPC/message queue.
- **Key symbols/config:** User CS/DS selectors, LDT/GDT/TLS constants, `target_modify_ldt_ldt_s`, `target_ipc64_perm`, `target_msqid64_ds`, uname constants, `ARCH_{SET,GET}_{FS,GS}`, mlock flags.
- **Dependencies:** Basic integer and `abi_ulong` types; consumed by syscall handling paths.
- **Integration role:** Defines architecture-specific payload layouts/constants for ioctl/prctl/syscall translation.
- **Risks:** Bitfield simplification via `flags` in `target_modify_ldt_ldt_s` must remain ABI-correct; stale constants impact kernel API emulation accuracy.

## `sources/virtualization-containers/qemu/linux-user/x86_64/termbits.h`
- **Purpose:** Uses generic terminal bit definitions.
- **Dependencies:** `../generic/termbits.h`.
- **Integration role:** Shared tty ioctl/termios compatibility layer.
- **Risks:** Any x86-specific termios difference is not represented here.

## `sources/virtualization-containers/qemu/linux-user/x86_64/vdso.S`
- **Purpose:** Handwritten replacement VDSO code for x86_64 guest, exporting common time/getcpu entry points.
- **Key symbols/config:** Macros `vdso_syscall`, weak aliases (`clock_gettime`, `gettimeofday`, `time`, `clock_getres`); `__vdso_getcpu` returns cpu/node derived from zeroed `ecx` (effectively cpu 0).
- **Dependencies:** `asm/unistd.h` syscall numbers; linked by `vdso.ld`.
- **Integration role:** Provides guest-visible VDSO symbols without relying on host kernel VDSO mapping.
- **Risks:** `getcpu` behavior is intentionally synthetic; performance/NUMA-aware guest software may get misleading data.

## `sources/virtualization-containers/qemu/linux-user/x86_64/vdso.ld`
- **Purpose:** Custom linker script controlling exported versions/symbols and segment layout for replacement VDSO.
- **Key symbols/config:** Version node `LINUX_2.6` exports both plain and `__vdso_*` symbols; explicit PHDRs (including RWX load segment); section order/layout tailored for post-link relocation handling.
- **Dependencies:** GNU ld script semantics; paired with `vdso.S` and build flags.
- **Integration role:** Ensures produced `vdso.so` matches expected symbol/version contract and relocation assumptions.
- **Risks:** RWX and custom section placement are sensitive/security-relevant; linker behavior differences can alter binary shape.

## `sources/virtualization-containers/qemu/linux-user/x86_64/vdso.so`
- **Purpose:** Built ELF shared object artifact of replacement VDSO.
- **Key symbols/config observed:** Contains `linux-vdso.so.1`, version `LINUX_2.6`, symbols like `__vdso_clock_gettime`, `__vdso_gettimeofday`, `__vdso_getcpu`.
- **Dependencies:** Generated from `vdso.S` + `vdso.ld` by the build rule.
- **Integration role:** Runtime/embedded blob consumed by linux-user x86_64 target.
- **Risks:** Binary artifact in source tree can drift from source scripts; difficult to review in text diffs, so reproducibility checks matter.

**Study notes across this group**
- Most x86_64 files are thin wrappers over `i386`/`generic`, so true behavior often lives upstream in shared sources.
- ABI-shape files (`target_ptrace.h`, `target_syscall.h`, `target_structs.h`, `syscall_64.tbl`) are highest risk for compatibility regressions.
- VDSO path (`vdso.S`/`vdso.ld`/`vdso.so` + build glue) is a self-contained subsystem worth validating with symbol/version and runtime signal/time tests after changes.

