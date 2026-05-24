# Research: sources/virtualization-containers/qemu/linux-user/microblaze/target_errno_defs.h

Source group: `group-036503-8a30ab5f10dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/cpu_loop.c`
- **Purpose:** Main linux-user execution loop for MicroBlaze guest threads; dispatches traps/exceptions from `cpu_exec()` into syscall handling, signal delivery, atomic stepping, or fatal abort.
- **Important symbols/config:** `cpu_loop()`, `init_main_thread()`, `EXCP_*` cases, MicroBlaze register conventions (`r12` syscall nr, `r5-r10` args, `r3` return, `r14` return PC link), `D_FLAG/IMM_FLAG`, `ESR_EC_*`, `FSR_*`.
- **Dependencies:** QEMU user-mode runtime (`do_syscall`, `process_pending_signals`, `force_sig_fault`), CPU execution APIs (`cpu_exec_start/end`, `cpu_exec_step_atomic`), MicroBlaze CPU state fields (`pc`, `regs[]`, `esr`, `fsr`, `iflags`).
- **Integration role:** Core control point connecting translated guest execution to host syscalls/signals and Linux-user semantics.
- **Risks:** Unrecognized traps/hw exceptions terminate QEMU process; delayed-branch replay has a `FIXME` for immediate branches; syscall restart correctness relies on precise PC rollback and `r14` synchronization.
- **Study notes:** MicroBlaze syscall exit behavior is explicitly mirrored (`r14 == return PC`), including signal-return paths.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/elfload.c`
- **Purpose:** MicroBlaze ELF/linux-user hooks for CPU model selection and core-dump register export.
- **Important symbols/config:** `get_elf_cpu_model()`, `elf_core_copy_regs()`, endian suffix (`little-endian=on/off`), `tswapal()` for target-endian note encoding.
- **Dependencies:** `target_elf_gregset_t`/`target_pt_regs`, `mb_cpu_read_msr(env)`, ELF loader/core-dump framework.
- **Integration role:** Bridges runtime CPU state into ELF core notes and loader CPU model selection.
- **Risks:** Only fields explicitly copied are present in dump struct writes here; any missing field population must be handled elsewhere or remains zero/unset.
- **Study notes:** `eflags` is unused in model selection; endianness is compile-time/target-config driven.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/meson.build`
- **Purpose:** Registers syscall-number header generation for MicroBlaze during build.
- **Important symbols/config:** Adds `syscall_nr_generators['microblaze']` using `generator(sh, arguments: syscallhdr.sh ...)`.
- **Dependencies:** Meson `sh` program, local `syscallhdr.sh`, upstream syscall table input plumbing.
- **Integration role:** Build-time glue that turns `syscall.tbl` into generated `*_nr.h` macros consumed by linux-user syscall code.
- **Risks:** Breakage in shell script or argument contract blocks syscall macro generation.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/signal.c`
- **Purpose:** Implements MicroBlaze linux-user signal frame setup/teardown and sigreturn trampoline.
- **Important symbols/config:** `target_sigcontext`, `target_ucontext`, `target_rt_sigframe`, `setup_rt_frame()`, `do_rt_sigreturn()`, `setup_sigtramp()`, `default_rt_sigreturn`, handler args in `r5-r7`, stack pointer `r1`, return register `r15`.
- **Dependencies:** User memory helpers (`lock_user_struct`, `__put_user`, `__get_user`), signal mask converters, altstack helpers, tracing hooks, syscall number macro `TARGET_NR_rt_sigreturn`.
- **Integration role:** Enforces guest ABI-compatible signal delivery and restoration for RT signals in user-mode emulation.
- **Risks:** Legacy `do_sigreturn()` is unimplemented (`-TARGET_ENOSYS`); bad frame handling forces `SIGSEGV`; context save/restore covers GPRs+PC only in this file, so special register fidelity depends on broader ABI expectations.
- **Study notes:** Trampoline bytes encode `addi r12, r0, __NR_rt_sigreturn` + `brki r14, 0x8`; return-link offset handling (`-8`) reflects MicroBlaze delayed return semantics.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/sockbits.h`
- **Purpose:** Reuses generic linux-user socket bit definitions for MicroBlaze.
- **Important symbols/config:** Single include of `../generic/sockbits.h`.
- **Dependencies:** Generic socket ABI header.
- **Integration role:** Declares no MicroBlaze-specific socket flag divergence.
- **Risks:** If kernel MicroBlaze socket constants diverge from generic set, this layer would mask mismatch.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/syscall.tbl`
- **Purpose:** Authoritative syscall number table for MicroBlaze linux-user mapping.
- **Important symbols/config:** `<nr> <abi> <name> <entry>` format; mostly `common` ABI; includes legacy, `time32`, and `time64` entries up through recent syscall numbers.
- **Dependencies:** Parsed by `syscallhdr.sh` and build generation path; syscall dispatcher/wrappers keyed by generated `TARGET_NR_*`.
- **Integration role:** Defines guest syscall ABI surface and numbering compatibility with Linux MicroBlaze.
- **Risks:** Numbering or entry-name drift vs kernel headers causes wrong dispatch; table contains reserved/unused holes that tooling must preserve correctly.
- **Study notes:** Presence of both old and modern syscall variants indicates compatibility across libc/kernel eras.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/syscallhdr.sh`
- **Purpose:** Generates C header macros (`TARGET_NR_*`) from syscall table rows.
- **Important symbols/config:** Inputs `in out abis prefix offset`; regex-filter by ABI set; numeric sort; optional offset expression generation; include guard derived from output filename.
- **Dependencies:** POSIX shell utilities (`grep`, `sort`, `sed`, `tr`, `basename`).
- **Integration role:** Build-time transformer between declarative syscall table and compiled syscall-number constants.
- **Risks:** Minimal validation (duplicates/gaps not checked); relies on input row shape and shell tool behavior.
- **Study notes:** `nxt` is computed but unused beyond loop progression artifact.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_cpu.h`
- **Purpose:** MicroBlaze-specific ABI helpers for clone/TLS/stack access in linux-user.
- **Important symbols/config:** `cpu_clone_regs_child()`, `cpu_clone_regs_parent()`, `cpu_set_tls()`, `get_sp_from_cpustate()`, registers `R_SP`/`r3`/`r21`/`r1`.
- **Dependencies:** `CPUMBState`, target clone/syscall framework expectations.
- **Integration role:** Encodes architecture ABI semantics for thread creation and thread-local storage.
- **Risks:** Hardcoded register choices must stay aligned with MicroBlaze ABI and QEMU CPU state definitions.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_elf.h`
- **Purpose:** Declares MicroBlaze ELF identity and core-dump register set type.
- **Important symbols/config:** `ELFCLASS32`, `EM_MICROBLAZE`, compatibility with `EM_MICROBLAZE_OLD`, `HAVE_ELF_CORE_DUMP`, `target_elf_gregset_t`.
- **Dependencies:** `target_ptrace.h` for `struct target_pt_regs`.
- **Integration role:** Enables ELF loader checks and core-note format for this target.
- **Risks:** Machine check is narrow to known MicroBlaze IDs; nonstandard variants would fail loader check.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_errno_defs.h`
- **Purpose:** Uses generic errno mapping for MicroBlaze target.
- **Important symbols/config:** Include wrapper only.
- **Dependencies:** `../generic/target_errno_defs.h`.
- **Integration role:** States no arch-specific errno remapping.
- **Risks:** Any MicroBlaze-specific errno ABI quirk would not be represented here.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_fcntl.h`
- **Purpose:** Uses generic `fcntl` constants/structures.
- **Important symbols/config:** Include wrapper only.
- **Dependencies:** `../generic/fcntl.h`.
- **Integration role:** Shares common Linux-user file-control ABI definitions.
- **Risks:** Potential mismatch if MicroBlaze UAPI diverges from generic assumptions.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_flat.h`
- **Purpose:** Reuses generic flat-binary target support definitions.
- **Important symbols/config:** Include wrapper only.
- **Dependencies:** `../generic/target_flat.h`.
- **Integration role:** No MicroBlaze-specific overrides for flat format behavior.
- **Risks:** Hidden reliance on generic behavior being fully applicable.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_mman.h`
- **Purpose:** Defines MicroBlaze virtual-memory base constants before generic mmap policy include.
- **Important symbols/config:** `TASK_UNMAPPED_BASE 0x48000000`, `ELF_ET_DYN_BASE 0x08000000`.
- **Dependencies:** Kernel ABI conventions noted in comments, then `../generic/target_mman.h`.
- **Integration role:** Influences loader/mmap placement choices for guest process address space.
- **Risks:** Constants are tied to expected kernel config defaults; divergence can change ASLR/layout behavior.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_prctl.h`
- **Purpose:** Marker that no MicroBlaze-specific `prctl` extensions are required.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Generic prctl handling elsewhere.
- **Integration role:** Prevents unnecessary arch override layer.
- **Risks:** Future arch-specific prctl ops would need explicit addition here.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_proc.h`
- **Purpose:** Marker that no MicroBlaze-specific `/proc` emulation glue is needed.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Generic `/proc` logic.
- **Integration role:** Documents intentional absence of arch overrides.
- **Risks:** If guest tooling expects arch-specific `/proc` fields, behavior may be incomplete.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_ptrace.h`
- **Purpose:** Defines ptrace/core register struct layout for MicroBlaze guest ABI.
- **Important symbols/config:** `microblaze_reg_t` (`uint32_t`), `struct target_pt_regs` with `r[32], pc, msr, ear, esr, fsr, kernel_mode`.
- **Dependencies:** Used by ELF core dump and signal context-related code.
- **Integration role:** Canonical register layout contract for debugger/core interoperability.
- **Risks:** Layout/size must match Linux UAPI expectations exactly; mismatch breaks ptrace/core consumers.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_resource.h`
- **Purpose:** Reuses generic resource-limit and related definitions.
- **Important symbols/config:** Include wrapper only.
- **Dependencies:** `../generic/target_resource.h`.
- **Integration role:** No MicroBlaze-specific resource ABI customization.
- **Risks:** Arch-specific resource constants would require override not present here.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_signal.h`
- **Purpose:** MicroBlaze signal ABI toggles layered on generic signal definitions.
- **Important symbols/config:** `TARGET_SA_RESTORER`, `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- **Dependencies:** `../generic/signal.h`, signal runtime (`signal.c`) that installs trampoline page.
- **Integration role:** Enables architecture-specific signal return trampoline behavior in linux-user.
- **Risks:** Incorrect `SA_RESTORER`/trampoline assumptions can break signal handler returns.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_structs.h`
- **Purpose:** Reuses generic target structure definitions.
- **Important symbols/config:** Include wrapper only.
- **Dependencies:** `../generic/target_structs.h`.
- **Integration role:** Indicates generic struct mappings are accepted for this arch.
- **Risks:** Any struct packing/field differences in MicroBlaze ABI would need local overrides.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/target_syscall.h`
- **Purpose:** Declares MicroBlaze syscall-layer feature flags and uname identity.
- **Important symbols/config:** `UNAME_MACHINE "microblaze"`, `UNAME_MINIMUM_RELEASE "2.6.32"`, `TARGET_CLONE_BACKWARDS`, `TARGET_MCL_*`, `TARGET_WANT_NI_OLD_SELECT`.
- **Dependencies:** Generic linux-user syscall emulation framework and uname/clone handlers.
- **Integration role:** Steers architecture-specific syscall ABI behavior switches.
- **Risks:** Feature-flag mismatch vs real kernel ABI may cause subtle userspace incompatibilities.

## FILE: `sources/virtualization-containers/qemu/linux-user/microblaze/termbits.h`
- **Purpose:** Reuses generic terminal ioctl/termios bit definitions.
- **Important symbols/config:** Include wrapper only.
- **Dependencies:** `../generic/termbits.h`.
- **Integration role:** Shares common terminal ABI handling path.
- **Risks:** If MicroBlaze termios constants differ, this generic include would be insufficient.

