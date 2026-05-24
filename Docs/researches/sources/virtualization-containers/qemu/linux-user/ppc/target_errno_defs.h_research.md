# Research: sources/virtualization-containers/qemu/linux-user/ppc/target_errno_defs.h

Source group: `group-036507-1fcf4b04a444`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

# Research Notes — `group-036507-1fcf4b04a444`

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/Makefile.vdso`
- **Purpose:** Builds PPC linux-user replacement vDSO shared objects (`vdso-32.so`, `vdso-64.so`, `vdso-64le.so`) from `vdso.S`.
- **Important symbols/config:** `LDFLAGS32/LDFLAGS64` enforce `-nostdlib`, custom linker scripts, fixed SONAMEs (`linux-vdso*.so.1`), SHA1 build-id, max page size 4096.
- **Dependencies:** Includes `config-target.mak`; requires `vdso-32.ld`, `vdso-64.ld`, `vdso-asmoffset.h`, compiler support for `-m32`, `-mbig-endian`, `-mlittle-endian`.
- **Integration role:** Produces architecture-specific vDSO binaries later consumed by linux-user runtime/meson-generated includes.
- **Risks:** Toolchain flag incompatibility; mismatch between linker scripts and assembly expectations; endian-specific build regressions.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/cpu_loop.c`
- **Purpose:** Main PPC linux-user execution loop and trap/exception dispatcher; bridges translated CPU exceptions to guest-visible Linux behavior.
- **Important symbols/config:** `cpu_loop`, `do_syscall`, `process_pending_signals`, `env->error_code` decoding, `POWERPC_EXCP_*` switch, `EXCP_ATOMIC`, `init_main_thread`.
- **Dependencies:** QEMU core exec/event APIs, signal helpers, syscall layer, PPC env state (`gpr`, `nip`, `crf`, `msr`, reservation addr).
- **Integration role:** Central runtime control point for guest instruction execution, syscall entry, signal injection, and ABI-specific thread entry setup.
- **Risks:** Large exception matrix is fragile; many cases abort intentionally (limited coverage); syscall path relies on PPC CR0 overflow semantics and special return codes (`-QEMU_ESIGRETURN`, `-QEMU_ESETPC`).

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/elfload.c`
- **Purpose:** PPC-specific ELF loading metadata: default CPU model, auxv HWCAP/HWCAP2 population, and core dump register export.
- **Important symbols/config:** `get_elf_cpu_model`, `get_elf_hwcap`, `get_elf_hwcap2`, `elf_core_copy_regs`; `QEMU_PPC_FEATURE*` bit definitions mirroring Linux AT_HWCAP fields.
- **Dependencies:** `PowerPCCPU` feature flags (`insns_flags`, `insns_flags2`), `target_elf.h`, ptrace register structs, endian swap helpers.
- **Integration role:** Controls what guest userspace “sees” as CPU capability via auxv and ELF core notes.
- **Risks:** Under/over-advertised capabilities can break userland feature probing; partial feature modeling is explicitly acknowledged in comments.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/meson.build`
- **Purpose:** Meson wiring for PPC syscall-number header generation and vDSO include generation.
- **Important symbols/config:** `syscall_nr_generators['ppc']` using `syscallhdr.sh`; `gen_vdso.process(... extra_args ...)` for sigtramp symbol extraction.
- **Dependencies:** `sh`, `syscall.tbl`, `syscallhdr.sh`, prebuilt/generated `vdso-*.so`.
- **Integration role:** Build-system bridge from static tables/binaries to C headers/includes compiled into linux-user.
- **Risks:** Extra symbol args must match symbols exported by vDSO binaries; mismatch causes broken sigtramp setup.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/signal.c`
- **Purpose:** PPC linux-user signal frame creation/restoration, `sigreturn/rt_sigreturn`, and `swapcontext` emulation.
- **Important symbols/config:** `target_mcontext`, `target_sigcontext`, `target_ucontext`, `target_rt_sigframe`, `save_user_regs`, `restore_user_regs`, `setup_rt_frame`, `do_rt_sigreturn`, `do_swapcontext`, `setup_sigtramp`; many ABI-dependent offsets validated via `QEMU_BUILD_BUG_ON`.
- **Dependencies:** `vdso-asmoffset.h`, target/user memory access helpers (`lock_user_struct`, `__get_user`, `__put_user`), PPC register helpers, thread image ABI (`get_ppc64_abi`).
- **Integration role:** Critical ABI-compat layer between QEMU CPU state and Linux/PPC signal/ucontext layouts (32/64-bit, endianness, Altivec/VSX/SPE state).
- **Risks:** Very layout-sensitive; any struct/offset drift breaks unwinding or signal return; mixed ABI logic (ELFv1 OPD vs ELFv2 direct entry) is easy to regress.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/sockbits.h`
- **Purpose:** PPC override of socket option constants atop generic sockbits.
- **Important symbols/config:** Redefines `TARGET_SO_RCVLOWAT`..`TARGET_SO_PEERCRED` to PPC-specific numeric values.
- **Dependencies:** `../generic/sockbits.h`.
- **Integration role:** Ensures setsockopt/getsockopt numeric ABI matches PPC Linux.
- **Risks:** Constant drift from kernel ABI would cause silent behavior mismatches.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/syscall.tbl`
- **Purpose:** Canonical PPC syscall number/ABI table (common/32/64/spu/nospu), including compat entrypoints and time64 additions.
- **Important symbols/config:** Columns: `<nr> <abi> <name> <entry> <compat>`; includes modern syscalls through `462 mseal`.
- **Dependencies:** Parsed by `syscallhdr.sh` and Meson generator.
- **Integration role:** Source of truth for generated `TARGET_NR_*` headers and syscall dispatch consistency.
- **Risks:** Table errors propagate into generated headers; ABI tags (`32/64/common/nospu`) are correctness-critical.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/syscallhdr.sh`
- **Purpose:** Generates syscall-number header from `syscall.tbl` filtered by ABI set.
- **Important symbols/config:** `my_abis` regex from arg3, optional `prefix` and `offset`, drops `sys_ni_syscall`, emits include guard from output filename.
- **Dependencies:** POSIX shell tools (`grep`, `sort`, `sed`, `basename`), well-formed syscall table.
- **Integration role:** Build-time codegen path to produce target syscall macros consumed by linux-user code.
- **Risks:** Text-parsing fragility; regex/format assumptions can break if table format changes.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_cpu.h`
- **Purpose:** PPC linux-user CPU ABI helpers for clone/tls/stack/ABI flag extraction.
- **Important symbols/config:** `cpu_clone_regs_child`, `cpu_set_tls` (`r13` on PPC64, `r2` on PPC32), `get_ppc64_abi`, `get_sp_from_cpustate`.
- **Dependencies:** `CPUPPCState`, `image_info`.
- **Integration role:** Used by process/thread setup and ABI-sensitive control flow.
- **Risks:** TLS register choice is ABI-critical; comment notes no PPC64-on-32bit-binary support path.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_elf.h`
- **Purpose:** PPC ELF target definitions for linux-user (class, core regs, vDSO header choice, auxv arch entries).
- **Important symbols/config:** `ELF_CLASS`, `HAVE_ELF_HWCAP*`, `target_elf_gregset_t`, `VDSO_HEADER` selection by ABI/endianness, `ARCH_DLINFO` macro inserts `AT_IGNOREPPC` and cache line auxv entries.
- **Dependencies:** `target_ptrace.h`, runtime CPU/env values.
- **Integration role:** Governs ELF loader behavior and auxv shape expected by PPC glibc/userland.
- **Risks:** Auxv ordering/alignment requirements are subtle and compatibility-sensitive.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_errno_defs.h`
- **Purpose:** Declares PPC uses generic target errno mapping.
- **Important symbols/config:** Includes `../generic/target_errno_defs.h` only.
- **Dependencies:** Generic linux-user errno layer.
- **Integration role:** No PPC-specific errno override path.
- **Risks:** If PPC diverges for any errno value, this file would need specialization.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_fcntl.h`
- **Purpose:** PPC target open/fcntl flag constants plus generic fallback.
- **Important symbols/config:** Defines `TARGET_O_DIRECTORY`, `TARGET_O_NOFOLLOW`, `TARGET_O_LARGEFILE`, `TARGET_O_DIRECT`.
- **Dependencies:** `../generic/fcntl.h`.
- **Integration role:** Correct flag translation between guest and host syscall layers.
- **Risks:** Constant mismatch affects file-open semantics subtly.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_mman.h`
- **Purpose:** PPC memory-mapping ABI constants and defaults.
- **Important symbols/config:** `TARGET_MAP_NORESERVE`, `TARGET_MAP_LOCKED`; ABI-dependent `TASK_UNMAPPED_BASE`; `ELF_ET_DYN_BASE`.
- **Dependencies:** `../generic/target_mman.h`.
- **Integration role:** Influences guest virtual address layout for mmap/PIE loading in linux-user.
- **Risks:** Address-base mistakes can cause ASLR/layout conflicts or loader failures.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_prctl.h`
- **Purpose:** Placeholder noting no PPC-specific `prctl` extensions.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Generic path handles behavior.
- **Integration role:** Explicitly documents “no override” for target prctl handling.
- **Risks:** Easy to forget this file when adding PPC-specific prctl features later.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_proc.h`
- **Purpose:** Placeholder noting no PPC-specific `/proc` support hooks.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Generic implementation.
- **Integration role:** Explicit no-op architecture customization point.
- **Risks:** Same maintenance risk as `target_prctl.h` (feature additions may require revisiting).

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_ptrace.h`
- **Purpose:** Defines PPC `pt_regs` layout used for ptrace/core-dump register serialization.
- **Important symbols/config:** `struct target_pt_regs` with `gpr[32]`, `nip`, `msr`, syscall restart field (`orig_gpr3`), trap/fault fields; PPC64 uses `softe`, PPC32 uses `mq`.
- **Dependencies:** `abi_ulong` type system; consumed by ELF/core helpers.
- **Integration role:** ABI contract between internal CPU state export and Linux-format register blocks.
- **Risks:** Layout errors break ptrace compatibility and crash dump tooling.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_resource.h`
- **Purpose:** Reuses generic resource-limit definitions.
- **Important symbols/config:** Single include of `../generic/target_resource.h`.
- **Dependencies:** Generic linux-user resource layer.
- **Integration role:** No PPC-specific resource ABI customization.
- **Risks:** Low unless PPC-specific constants diverge.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_signal.h`
- **Purpose:** PPC signal ABI feature toggles.
- **Important symbols/config:** `TARGET_SA_RESTORER`, `TARGET_ARCH_HAS_SETUP_FRAME` for non-PPC64, `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- **Dependencies:** `../generic/signal.h`; used by signal runtime paths.
- **Integration role:** Enables arch-specific frame/trampoline handling in signal delivery.
- **Risks:** Wrong toggles lead to invalid handler return path or frame construction.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_structs.h`
- **Purpose:** PPC-specific IPC shared-memory structures (`ipc_perm`, `shmid_ds`) with ABI-width conditionals.
- **Important symbols/config:** 32-bit padding fields around time members; explicit unused slots mirroring kernel UAPI shape.
- **Dependencies:** ABI typedefs (`abi_*`), syscall marshalling layer.
- **Integration role:** Correct struct packing for SysV IPC syscalls in linux-user emulation.
- **Risks:** Padding/alignment mistakes produce kernel/userspace ABI corruption.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/target_syscall.h`
- **Purpose:** PPC syscall-related arch definitions and feature flags.
- **Important symbols/config:** `UNAME_MACHINE` selection (`ppc`, `ppc64`, `ppc64le`), `UNAME_MINIMUM_RELEASE`, `TARGET_CLONE_BACKWARDS`, `TARGET_MCL_*`, `TARGET_WANT_NI_OLD_SELECT`.
- **Dependencies:** Generic syscall framework.
- **Integration role:** Drives uname identity, clone argument order handling, and syscall feature policy.
- **Risks:** Wrong uname/clone semantics can break libc/runtime assumptions.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/termbits.h`
- **Purpose:** PPC termios/tty constants, struct layouts, and ioctl numbers for guest-host translation.
- **Important symbols/config:** `struct target_termios`, `TARGET_NCCS`, many `TARGET_*` flag/baud/ioctl macros.
- **Dependencies:** Target ioctl encoding macros and generic tty translation paths.
- **Integration role:** Required for terminal-related syscall/ioctl ABI correctness.
- **Risks:** Large constant surface area prone to drift; typo-level mistakes can silently mis-handle tty behavior.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/vdso-32.ld`
- **Purpose:** Linker script for 32-bit PPC replacement vDSO.
- **Important symbols/config:** Exports versioned `LINUX_2.6.15` symbol set (clock/time/getcpu/sigtramp); custom `PHDRS`; deliberate writable relocation-related layout before final RO protection.
- **Dependencies:** Linked with `vdso.S` output and build flags in `Makefile.vdso`.
- **Integration role:** Controls vDSO ELF shape/symbol visibility consumed by guest binaries and QEMU signal trampoline extraction.
- **Risks:** Script/ABI mismatch can break symbol lookup, unwind, or loader compatibility.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/vdso-32.so`
- **Purpose:** Built 32-bit PPC replacement vDSO ELF artifact.
- **Important symbols/config:** Embedded strings show exported symbols like `__kernel_gettimeofday`, `__kernel_clock_gettime64`, `__kernel_sigtramp32`, `__kernel_sigtramp_rt32`, SONAME `linux-vdso32.so.1`.
- **Dependencies:** Generated from `vdso.S` + `vdso-32.ld`.
- **Integration role:** Runtime binary source for generated include data (`gen_vdso`) and signal trampoline page setup.
- **Risks:** Binary artifact can become stale vs source scripts; difficult to review in text form without `readelf/objdump`.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/vdso-64.ld`
- **Purpose:** Linker script for 64-bit PPC replacement vDSO (BE/LE builds share script).
- **Important symbols/config:** Versioned exports include `__kernel_sigtramp_rt64`; no non-RT sigtramp export; same PHDR/section strategy as 32-bit.
- **Dependencies:** `vdso.S`, 64-bit linker invocation in `Makefile.vdso`.
- **Integration role:** Defines ELF contract for PPC64 vDSO consumed by linux-user runtime.
- **Risks:** Any exported symbol drift breaks meson `gen_vdso` expectations and runtime sigreturn plumbing.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/vdso-64.so`
- **Purpose:** Built PPC64 big-endian replacement vDSO artifact.
- **Important symbols/config:** Embedded exports include `__kernel_sigtramp_rt64`, clock/time/getcpu/sync_dicache; SONAME `linux-vdso64.so.1`.
- **Dependencies:** From `vdso.S` + `vdso-64.ld` with `-mbig-endian`.
- **Integration role:** Input for generated C include used by PPC64-BE linux-user.
- **Risks:** Artifact/source skew; binary inspection complexity.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/vdso-64le.so`
- **Purpose:** Built PPC64 little-endian replacement vDSO artifact.
- **Important symbols/config:** Same functional symbol set as 64-bit BE variant; little-endian ELF encoding.
- **Dependencies:** From `vdso.S` + `vdso-64.ld` with `-mlittle-endian`.
- **Integration role:** Input for PPC64LE linux-user vDSO include/runtime sigtramp handling.
- **Risks:** Endianness-specific regressions can be subtle; stale binary risk same as other `.so` blobs.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/vdso-asmoffset.h`
- **Purpose:** Compile-time constants tying assembly CFI/frame logic to C struct layout offsets.
- **Important symbols/config:** `SIGNAL_FRAMESIZE`; offsets for sigframe/rt_sigframe/mcontext fregs/vregs, split by ABI32 vs ABI64.
- **Dependencies:** Consumed by `vdso.S` and validated against C structs via `QEMU_BUILD_BUG_ON` in `signal.c`.
- **Integration role:** Critical ABI glue for unwind metadata and sigtramp correctness.
- **Risks:** Offset drift creates hard-to-debug unwinder/signal-return corruption.

## FILE: `sources/virtualization-containers/qemu/linux-user/ppc/vdso.S`
- **Purpose:** PPC replacement vDSO assembly: thin syscall wrappers plus sigreturn trampoline with DWARF CFI for unwinding.
- **Important symbols/config:** `vdso_syscall` macro functions (`__kernel_gettimeofday`, `__kernel_clock_gettime*`, etc.), `__kernel_sync_dicache` no-op, `__kernel_sigtramp_rt{32,64}`, optional `__kernel_sigtramp32`, extensive `.cfi_*` register mappings including Altivec/VSX handling.
- **Dependencies:** Linux syscall numbers (`asm/unistd.h`), ABI offset header (`vdso-asmoffset.h`), linker scripts exporting symbol versions.
- **Integration role:** Provides guest-visible vDSO entrypoints and correct unwinder metadata across signal frames in QEMU user-mode.
- **Risks:** CFI/offset correctness is highly sensitive; PPC64 vector-register indirection logic is complex and easy to break.

