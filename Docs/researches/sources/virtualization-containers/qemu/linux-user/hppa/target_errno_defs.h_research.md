# Research: sources/virtualization-containers/qemu/linux-user/hppa/target_errno_defs.h

Source group: `group-036491-58554578a6f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/Makefile.vdso`
- Purpose: builds HPPA linux-user `vdso.so` from `vdso.S` with a custom linker script.
- Important config: `-nostdlib -shared`, SONAME `linux-vdso32.so.1`, build-id/hash style, linker script `vdso.ld`.
- Dependencies: `config-target.mak`, `vdso.S`, `vdso.ld`, `vdso-asmoffset.h`, target toolchain `$(CC)`.
- Integration role: legacy/non-meson path for generating the VDSO blob consumed by linux-user HPPA.
- Risks: build reproducibility depends on toolchain/linker behavior; mismatch with meson flow can create stale artifacts.
- Study notes: compare this recipe with meson’s `gen_vdso` usage to confirm single source of truth.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/cpu_loop.c`
- Purpose: main HPPA linux-user execution loop, syscall dispatch, exception-to-signal mapping, and initial thread register setup.
- Important symbols/config: `cpu_loop`, `hppa_lws`, `init_main_thread`, trap cases (`EXCP_*`), register conventions (`gr[20]` syscall nr, `gr[28]` return).
- Dependencies: core user-mode runtime (`do_syscall`, `process_pending_signals`, `force_sig_fault`), atomics (`qatomic_cmpxchg`), memory access helpers (`access_ok`, `g2h`).
- Integration role: central control point between translated CPU execution and linux-user syscall/signal ABI behavior.
- Risks: subtle ABI correctness (iaoq return, register clobbering), atomic emulation edge cases (`size` handling in `EXCP_SYSCALL_LWS`), signal code correctness.
- Study notes: verify HPPA syscall calling convention assumptions against `target_syscall.h` and signal frame layout in `signal.c`.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/elfload.c`
- Purpose: HPPA ELF personality hooks and guest commpage/page-zero setup.
- Important symbols/config: `get_elf_cpu_model` (`pa-7300lc`), `get_elf_platform` (`PARISC`), `init_guest_commpage`, `LO_COMMPAGE`.
- Dependencies: ELF loader path (`target_elf.h`), VA reservation state (`reserved_va`), host `mmap`.
- Integration role: ensures page zero behavior matches Linux HPPA expectations for gateway/VDSO-style syscall entry semantics.
- Risks: hard failure (`exit`) on mapping failure; assumptions around fixed mapping and `PROT_NONE` then execute flags.
- Study notes: read with translator-side “page zero special case” handling (`do_page_zero` mentioned in comment).

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/meson.build`
- Purpose: meson integration for HPPA syscall number header generation and VDSO include generation.
- Important symbols/config: `syscall_nr_generators['hppa']` using `syscallhdr.sh`; `vdso_inc = gen_vdso.process('vdso.so', extra_args: ['-r','__kernel_sigtramp_rt'])`; `linux_user_ss.add(when: 'TARGET_HPPA', if_true: vdso_inc)`.
- Dependencies: shell script generator, prebuilt/generated `vdso.so`, common `gen_vdso`.
- Integration role: modern build-system path wiring HPPA-specific generated headers and VDSO C include.
- Risks: if `vdso.so` not regenerated when assembly/linker inputs change, generated include may drift.
- Study notes: check meson dependency graph for `vdso.S`/`vdso.ld` invalidation.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/signal.c`
- Purpose: HPPA realtime signal frame construction/restoration and sigtramp setup.
- Important symbols/config: `target_sigcontext`, `target_ucontext`, `target_rt_sigframe`; compile-time layout checks (`QEMU_BUILD_BUG_ON`); `setup_rt_frame`, `do_rt_sigreturn`, `setup_sigtramp`.
- Dependencies: `vdso-asmoffset.h` constants, user memory lock helpers, signal mask/altstack helpers, CPU PSW/FR helpers.
- Integration role: enforces ABI-accurate frame layout used by guest handlers, debugger unwind, and `rt_sigreturn`.
- Risks: layout drift is critical; frame pointer math (`PARISC_RT_SIGFRAME_SIZE32`) and function-descriptor handling (`handler & 2`) are fragile.
- Study notes: cross-read with `vdso.S` unwind metadata and `vdso-asmoffset.h` to validate consistency chain.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/sockbits.h`
- Purpose: HPPA target socket option constants and socket-flag quirks.
- Important symbols/config: many `TARGET_SO_*`, `TARGET_SOL_SOCKET`, `TARGET_SOCK_NONBLOCK` remap due to `O_NONBLOCK` bit clash.
- Dependencies: consumed by generic socket syscall translation layers.
- Integration role: preserves guest-visible numeric ABI for setsockopt/getsockopt and socket type flags.
- Risks: stale constant tables can silently mis-translate options; duplicated alias macros need consistency.
- Study notes: verify against kernel UAPI for supported HPPA range, especially newer `*_NEW` timestamp/timeo options.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/syscall.tbl`
- Purpose: canonical HPPA syscall-number table (common/32/64 entries) used to generate headers.
- Important symbols/config: per-number rows with ABI split, compat entry points, time32/time64 transitions, modern syscalls through `462`.
- Dependencies: parsed by `syscallhdr.sh`; logically tied to syscall dispatch codegen/defines.
- Integration role: source-of-truth mapping guest syscall numbers to symbolic names in build outputs.
- Risks: malformed rows or ABI mismatches propagate into generated headers; compat-column correctness is easy to regress.
- Study notes: inspect generated `_nr.h` outputs and ensure no gaps where QEMU expects contiguous or known values.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/syscallhdr.sh`
- Purpose: generates `TARGET_NR_*` header from `syscall.tbl` filtered by ABI set.
- Important symbols/config: ABI regex construction from arg3, include guard synthesis from output filename, optional prefix/offset arithmetic.
- Dependencies: POSIX shell tools (`grep`, `sort`, `sed`), `syscall.tbl` schema stability.
- Integration role: build-time bridge from kernel-style syscall table to QEMU compile-time constants.
- Risks: regex/filter assumptions can break with whitespace/format changes; no strict validation for duplicate/conflicting entries.
- Study notes: add/inspect tests for mixed ABI filters and offset mode.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_cpu.h`
- Purpose: HPPA linux-user CPU ABI helpers for clone/TLS/stack access.
- Important symbols/config: `cpu_clone_regs_child`, `cpu_set_tls` (`cr[27]`), `get_sp_from_cpustate`, syscall return re-entry via `iaoq_*`.
- Dependencies: register model (`CPUHPPAState`), privilege bit `PRIV_USER`.
- Integration role: invoked by generic linux-user thread/syscall paths for arch-specific register semantics.
- Risks: incorrect child return/IP setup breaks fork/clone behavior; empty parent hook assumes no parent-side fixups needed.
- Study notes: correlate with `cpu_loop.c` syscall return path and clone syscall handling in common code.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_elf.h`
- Purpose: HPPA ELF target constants for linux-user loader.
- Important symbols/config: `ELFCLASS32`, `EM_PARISC`, `LO_COMMPAGE=0`, `STACK_ALIGNMENT=64`, `VDSO_HEADER="vdso.c.inc"`, `STACK_GROWS_DOWN=0`.
- Dependencies: included by ELF load path and stack setup logic.
- Integration role: defines architectural contract used by loader and commpage/VDSO plumbing.
- Risks: nonstandard stack direction/alignment assumptions must match runtime frame code.
- Study notes: verify `STACK_GROWS_DOWN=0` interpretation in generic linux-user stack builders.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_errno_defs.h`
- Purpose: overrides generic errno numbering with HPPA-specific values.
- Important symbols/config: extensive `#undef/#define TARGET_E*`, including networking range and HPPA-specific numeric placements.
- Dependencies: generic errno base header, syscall error translation utilities.
- Integration role: ensures guest errno values exposed by emulated syscalls match HPPA Linux ABI.
- Risks: one wrong mapping causes hard-to-debug guest behavior differences; large manual table is drift-prone.
- Study notes: compare with current HPPA UAPI errno header if updating.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_fcntl.h`
- Purpose: HPPA file-open/fcntl constants and lock command numbers.
- Important symbols/config: HPPA `TARGET_O_*` bit assignments (including special `TARGET_O_NONBLOCK_MASK`), `TARGET_F_*` cmd ids.
- Dependencies: included before `../generic/fcntl.h` to overlay arch specifics.
- Integration role: used by open/fcntl syscall translation for flag bit conversion.
- Risks: flag-bit mismatches can invert semantics (e.g., `O_NONBLOCK`, `O_CLOEXEC`).
- Study notes: cross-check with `sockbits.h` comment on nonblock collision handling.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_mman.h`
- Purpose: HPPA mmap/madvise/msync constants and userspace mapping base defaults.
- Important symbols/config: `TARGET_MAP_*`, `TARGET_MADV_*`, `TASK_UNMAPPED_BASE=0x40000000`, `ELF_ET_DYN_BASE`.
- Dependencies: generic memory-management translation (`../generic/target_mman.h`).
- Integration role: provides architecture-specific numeric ABI for memory syscalls and loader base placement.
- Risks: base-address constants affect ASLR/layout compatibility; wrong map flag values break guest mmap semantics.
- Study notes: verify with HPPA kernel defaults when debugging loader/address-space issues.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_prctl.h`
- Purpose: selects generic unaligned-access prctl definitions for HPPA target.
- Important symbols/config: single include `target_prctl_unalign.h`.
- Dependencies: generic prctl translation layer.
- Integration role: minimal arch hook indicating no extra HPPA-local prctl constants here.
- Risks: none local; behavior depends entirely on generic header.
- Study notes: inspect generic include if prctl discrepancies arise.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_proc.h`
- Purpose: HPPA `/proc/cpuinfo` emulation content generator.
- Important symbols/config: `open_cpuinfo`, static strings (`PA-RISC 1.1e`, `PA7300LC`, model text), `HAVE_ARCH_PROC_CPUINFO`.
- Dependencies: host `sysconf(_SC_NPROCESSORS_ONLN)`, `dprintf`.
- Integration role: supplies guest-visible procfs CPU identity expected by userland tools.
- Risks: hardcoded model/capabilities may diverge from configured emulated CPU; potential compatibility assumptions in guest software.
- Study notes: compare with `get_elf_cpu_model` string choices for consistency.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_resource.h`
- Purpose: reuses generic resource limit/usage definitions.
- Important symbols/config: include-only wrapper.
- Dependencies: `../generic/target_resource.h`.
- Integration role: arch hook point with no HPPA overrides.
- Risks: none local.
- Study notes: only relevant if HPPA-specific rlimit numbering differences appear (not shown here).

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_signal.h`
- Purpose: HPPA signal numbers, sigaction flags, altstack struct, sigtramp capability flag.
- Important symbols/config: `TARGET_SIG*` map, `target_stack_t`, `TARGET_SA_*`, `TARGET_SS_AUTODISARM`, `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- Dependencies: consumed by signal delivery/return logic (`signal.c`) and generic signal code.
- Integration role: numeric ABI foundation for signal syscalls and frame handling.
- Risks: incorrect signal numbering/flags causes user-visible misdelivery or handler behavior regressions.
- Study notes: validate `TARGET_ARCH_HAS_SIGTRAMP_PAGE` interactions with VDSO/trampoline setup.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_structs.h`
- Purpose: HPPA ABI structs for SysV IPC/shm.
- Important symbols/config: `target_ipc_perm`, `target_shmid_ds` with explicit pad/unused fields for layout fidelity.
- Dependencies: generic syscall marshaling for IPC operations.
- Integration role: ensures host/guest struct conversion preserves HPPA field order/sizes.
- Risks: padding mistakes break shmctl/shmget interoperability.
- Study notes: pair with ioctl/syscall conversion paths when debugging IPC ABI issues.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/target_syscall.h`
- Purpose: HPPA syscall-layer constants and policy macros.
- Important symbols/config: `UNAME_MACHINE "parisc"`, `UNAME_MINIMUM_RELEASE "2.6.32"`, `TARGET_CLONE_BACKWARDS`, `TARGET_MCL_*`, `TARGET_DEFAULT_STACK_SIZE` (80 MiB).
- Dependencies: generic linux-user syscall wrappers and uname emulation.
- Integration role: tunes arch-specific syscall behavior and reported uname identity.
- Risks: uname/version floor may affect guest feature detection heuristics.
- Study notes: check why clone is marked backwards against argument ordering in dispatcher.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/termbits.h`
- Purpose: HPPA termios/tty ioctl ABI definitions.
- Important symbols/config: `target_termios{,2}`, flag bitfields, baud constants, control-char indexes, large ioctl constant set.
- Dependencies: ioctl translation machinery and target ioctl encoding macros (`TARGET_IO*`).
- Integration role: maps guest tty control requests and structs to host equivalents.
- Risks: very large constant surface; numeric or struct mismatch leads to subtle TTY behavior failures.
- Study notes: prioritize validation of `TCGETS2/TCSETS2` and high-speed baud fields for modern userland.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/vdso-asmoffset.h`
- Purpose: generated/static offsets and frame-size constants shared between C signal code and assembly trampoline.
- Important symbols/config: `sizeof_rt_sigframe`, `offsetof_sigcontext*`, `PARISC_RT_SIGFRAME_SIZE32`.
- Dependencies: must stay in sync with `signal.c` struct layouts and `vdso.S`.
- Integration role: ABI glue that prevents C/ASM disagreement in unwind and sigreturn paths.
- Risks: any stale offset causes corrupted unwinding or failed signal return.
- Study notes: build-time assertions in `signal.c` are the main guardrail.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/vdso.S`
- Purpose: HPPA replacement VDSO trampoline (`__kernel_sigtramp_rt`) with explicit unwind metadata for debuggers/unwinders.
- Important symbols/config: alignment and context offset word, dense `.cfi_*` map for GR/FR/SAR/return column, fixed instruction sequence ending in `rt_sigreturn` syscall branch.
- Dependencies: `asm/unistd.h` syscall numbers, `vdso-asmoffset.h` layout constants, linker script symbol export behavior.
- Integration role: provides executable trampoline used during signal return and debugger-compatible stack unwinding.
- Risks: comments explicitly warn sequence sensitivity (GDB depends on exact pattern); modifying instruction order or offsets can break debugging/signal return.
- Study notes: treat as ABI-locked code; verify against upstream kernel/gdb expectations before edits.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/vdso.ld`
- Purpose: custom linker script for HPPA VDSO shared object layout and symbol visibility.
- Important symbols/config: `VERSION` block with `LINUX_5.18` local-only export policy, custom `PHDRS`, controlled section placement including writable relocation-time areas.
- Dependencies: used directly by VDSO build command.
- Integration role: shapes ELF program headers/sections for runtime relocation and expected VDSO identity.
- Risks: visibility/export quirks can hide needed symbols; segment flag/layout mistakes can break loader assumptions.
- Study notes: comment explains kernel symbol-name mismatch history; QEMU intentionally omits restart-syscall trampoline.

### FILE: `sources/virtualization-containers/qemu/linux-user/hppa/vdso.so`
- Purpose: built ELF artifact of HPPA VDSO trampoline.
- Important symbols/config observed: SONAME `linux-vdso32.so.1`, symbol `__kernel_sigtramp_rt`, version tag `LINUX_5.18`, embedded unwind/dynamic sections.
- Dependencies: generated from `vdso.S` + `vdso.ld` toolchain output.
- Integration role: input to meson `gen_vdso.process(...)` for embedding into linux-user runtime.
- Risks: checked-in binary may become stale vs source; binary diff review is hard; toolchain/version changes can alter content.
- Study notes: treat as derived artifact; prefer reproducible regeneration and hash/check validation in CI if possible.

