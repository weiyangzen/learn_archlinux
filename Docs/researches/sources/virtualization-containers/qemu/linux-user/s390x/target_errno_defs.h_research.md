# Research: sources/virtualization-containers/qemu/linux-user/s390x/target_errno_defs.h

Source group: `group-036509-b678eeafd8af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-user/s390x/Makefile.vdso`
- **Purpose:** Builds the s390x linux-user replacement VDSO shared object (`vdso.so`).
- **Key symbols/config:** Includes `config-target.mak`; compiles `vdso.S` with `-nostdlib -shared`; sets soname to `linux-vdso64.so.1`; links via `vdso.ld`.
- **Dependencies/integration:** Depends on `vdso.S`, `vdso.ld`, `vdso-asmoffset.h`; output is consumed later by Meson `gen_vdso`.
- **Risks/study notes:** Hardcoded linker flags and script path mean build fragility if layout/toolchain assumptions change.

## `sources/virtualization-containers/qemu/linux-user/s390x/cpu_loop.c`
- **Purpose:** Main s390x linux-user execution loop handling traps, syscalls, debug, program exceptions, and signal delivery.
- **Key symbols/config:** `cpu_loop`, `get_pgm_data_si_code`, `init_main_thread`; trap cases like `EXCP_SVC`, `EXCP_PGM`, `EXCP_DEBUG`; syscall restart via `-QEMU_ERESTARTSYS`.
- **Dependencies/integration:** Uses core linux-user hooks (`do_syscall`, `force_sig_fault`, `process_pending_signals`) and s390x CPU state fields (`psw`, `regs`, exception codes).
- **Risks/study notes:** Unhandled trap/PGM paths call `exit(EXIT_FAILURE)` (hard fail); signal `si_code` mapping for PGM_DATA intentionally mirrors kernel behavior and is easy to regress.

## `sources/virtualization-containers/qemu/linux-user/s390x/elfload.c`
- **Purpose:** Defines s390x ELF personality data for linux-user: cpu model string, hwcap bits, and core-register copy-out.
- **Key symbols/config:** `get_elf_cpu_model` returns `"qemu"`; `get_elf_hwcap` composes `HWCAP_S390_*`; `elf_hwcap_str`; `elf_core_copy_regs`.
- **Dependencies/integration:** Relies on feature probes (`s390_has_feat`) and target register layouts from `target_elf.h`/`target_ptrace.h`.
- **Risks/study notes:** HWCAP exposure must stay aligned with emulated feature support; mismatch can mislead guest libraries/runtime dispatch.

## `sources/virtualization-containers/qemu/linux-user/s390x/meson.build`
- **Purpose:** Meson wiring for syscall-number header generation and VDSO symbol extraction.
- **Key symbols/config:** Registers generator for `'s390x'` using `syscallhdr.sh`; `gen_vdso.process('vdso.so', extra_args: -s/-r ...)`.
- **Dependencies/integration:** Connects build graph to `syscall.tbl`, `syscallhdr.sh`, and `vdso.so`; adds generated include to `linux_user_ss` for `TARGET_S390X`.
- **Risks/study notes:** Build correctness depends on exact exported VDSO symbols (`__kernel_sigreturn`, `__kernel_rt_sigreturn`).

## `sources/virtualization-containers/qemu/linux-user/s390x/signal.c`
- **Purpose:** s390x linux-user signal ABI implementation: frame setup/restore, sigreturn/rt_sigreturn, trampoline setup.
- **Key symbols/config:** `sigframe`, `rt_sigframe`, `target_ucontext`; `setup_frame`, `setup_rt_frame`, `do_sigreturn`, `do_rt_sigreturn`, `setup_sigtramp`; `STACK_FRAME_OVERHEAD`; `TARGET_UC_VXRS`.
- **Dependencies/integration:** Uses target/user memory helpers (`lock_user_struct`, `__put_user`, `__get_user`), altstack helpers, feature checks (`S390_FEAT_VECTOR`), and CPU PSW/FPR/VR state.
- **Risks/study notes:** ABI layout is strict; any struct/offset drift breaks user-space compatibility. Several `FIXME` placeholders indicate known incompleteness for some signal context fields.

## `sources/virtualization-containers/qemu/linux-user/s390x/sockbits.h`
- **Purpose:** s390x socket bit definitions reuse generic linux-user definitions.
- **Key symbols/config:** Single include of `../generic/sockbits.h`.
- **Dependencies/integration:** Arch layer delegates socket constants/flags to generic implementation.
- **Risks/study notes:** Minimal arch specialization; risk is mainly if s390x ever requires divergent constants.

## `sources/virtualization-containers/qemu/linux-user/s390x/syscall.tbl`
- **Purpose:** Source syscall table for s390, including `common`, `32`, and `64` ABI mappings.
- **Key symbols/config:** Columns: syscall number, ABI class, name, 64-bit entry, compat entry; includes modern syscalls up to `462 (mseal)`.
- **Dependencies/integration:** Parsed by `syscallhdr.sh` to generate target syscall number headers used by linux-user syscall dispatch/trampolines.
- **Risks/study notes:** Must track kernel numbering/compat behavior; duplicated numbers across ABIs are intentional but error-prone when generating headers.

## `sources/virtualization-containers/qemu/linux-user/s390x/syscallhdr.sh`
- **Purpose:** Converts `syscall.tbl` into C `#define TARGET_NR_*` headers.
- **Key symbols/config:** ABI filter regex from `$3`; optional name prefix `$4` and numeric offset `$5`; include guard auto-derived from output filename.
- **Dependencies/integration:** Invoked by Meson generator for s390x syscall headers.
- **Risks/study notes:** Uses shell text tools (`grep`, `sort`, `read`) and positional parsing; malformed table rows or unusual whitespace can affect output silently.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_cpu.h`
- **Purpose:** s390x linux-user per-arch CPU ABI helpers for clone/TLS/SP operations.
- **Key symbols/config:** `cpu_clone_regs_child`, `cpu_clone_regs_parent`, `cpu_set_tls`, `get_sp_from_cpustate`.
- **Dependencies/integration:** Used by generic linux-user clone/thread and signal-stack logic.
- **Risks/study notes:** TLS split into `aregs[0:1]` is arch-specific contract; wrong mapping breaks thread-local storage.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_elf.h`
- **Purpose:** s390x ELF target constants and core-dump register typedef.
- **Key symbols/config:** `ELF_CLASS=ELFCLASS64`, `ELF_MACHINE=EM_S390`, `VDSO_HEADER="vdso.c.inc"`, `HAVE_ELF_HWCAP`, `HAVE_ELF_CORE_DUMP`.
- **Dependencies/integration:** Included by ELF loader and core dump paths; pulls in `target_ptrace.h` register struct.
- **Risks/study notes:** Wrong ELF constants would break loader/runtime interoperability.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_errno_defs.h`
- **Purpose:** Declares errno mapping policy for s390x target.
- **Key symbols/config:** Includes `../generic/target_errno_defs.h`; comment states generic errno usage.
- **Dependencies/integration:** Used by syscall error translation.
- **Risks/study notes:** Low complexity; assumes s390x errno values match generic mapping.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_fcntl.h`
- **Purpose:** s390x fcntl constants/types delegation.
- **Key symbols/config:** Includes `../generic/fcntl.h`.
- **Dependencies/integration:** Shared by syscall translation for file-control operations.
- **Risks/study notes:** Arch-specific divergence is not represented here; validate if kernel ABI ever differs.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_mman.h`
- **Purpose:** Defines s390x memory-layout constants used by linux-user mmap/ELF placement.
- **Key symbols/config:** `TASK_UNMAPPED_BASE = 1<<41`; `ELF_ET_DYN_BASE = (((1<<42)/3*2) & ~0xffffffffull)`; then includes generic mman definitions.
- **Dependencies/integration:** Influences process virtual address layout and PIE base behavior.
- **Risks/study notes:** Layout constants mirror kernel formulas; mismatch can cause address-space collisions or guest loader differences.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_prctl.h`
- **Purpose:** Placeholder for s390x-specific `prctl` support.
- **Key symbols/config:** Comment explicitly says no special support required.
- **Dependencies/integration:** Signals to generic code that no arch overrides are provided.
- **Risks/study notes:** Easy to overlook if future s390x-specific `prctl` features are needed.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_proc.h`
- **Purpose:** Implements s390x `/proc/cpuinfo` emulation for linux-user.
- **Key symbols/config:** `show_facilities`, `show_cpu_summary`, `show_cpu_ids`, `open_cpuinfo`; `HAVE_ARCH_PROC_CPUINFO`.
- **Dependencies/integration:** Uses CPU model metadata, `get_elf_hwcap`/`elf_hwcap_str`, feature blocks (`s390_get_feat_block`), and host CPU count (`sysconf`).
- **Risks/study notes:** Intentional approximation (fixed bogomips, omitted cache/topology/mhz fields); consumers relying on exact kernel output may observe differences.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_ptrace.h`
- **Purpose:** Defines target ptrace-visible register structures for s390x.
- **Key symbols/config:** `target_psw_t`, `struct target_s390_regs` with PSW/GPRs/ACRs/`orig_gpr2`.
- **Dependencies/integration:** Shared by signal, ELF core dump, and ptrace-related ABI serialization.
- **Risks/study notes:** Struct layout must remain ABI-accurate; field size/order errors corrupt debugger/core interactions.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_resource.h`
- **Purpose:** s390x resource-limit/constants delegation to generic definitions.
- **Key symbols/config:** Includes `../generic/target_resource.h`.
- **Dependencies/integration:** Used by resource-related syscall emulation.
- **Risks/study notes:** Minimal local logic; depends on generic compatibility.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_signal.h`
- **Purpose:** Declares s390x signal ABI flags/capabilities.
- **Key symbols/config:** `TARGET_SA_RESTORER`, `TARGET_ARCH_HAS_SETUP_FRAME`, `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- **Dependencies/integration:** Gates arch-specific signal frame/trampoline code paths in linux-user signal core.
- **Risks/study notes:** Misdeclared capability macros can route execution into wrong generic/arch signal logic.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_structs.h`
- **Purpose:** Defines s390x target IPC/shared-memory structs with ABI-width conditionals.
- **Key symbols/config:** `target_ipc_perm`, `target_shmid_ds`; conditional field sizing/padding for `TARGET_ABI_BITS`.
- **Dependencies/integration:** Used by SysV IPC syscall marshalling/unmarshalling.
- **Risks/study notes:** Padding and type-width accuracy are critical; subtle misalignment causes userspace ABI breakage.

## `sources/virtualization-containers/qemu/linux-user/s390x/target_syscall.h`
- **Purpose:** s390x syscall-layer arch constants and feature macros.
- **Key symbols/config:** `UNAME_MACHINE "s390x"`, `UNAME_MINIMUM_RELEASE "2.6.32"`, `TARGET_CLONE_BACKWARDS2`, `TARGET_MCL_*`.
- **Dependencies/integration:** Consumed by generic syscall emulation paths for uname/clone/mlock behavior.
- **Risks/study notes:** Reported uname release floor can affect guest feature probing heuristics.

## `sources/virtualization-containers/qemu/linux-user/s390x/termbits.h`
- **Purpose:** s390x terminal bit definitions via generic include.
- **Key symbols/config:** Includes `../generic/termbits.h`.
- **Dependencies/integration:** Used for termios-related syscall translation.
- **Risks/study notes:** No local overrides; assumes generic termbits compatibility.

## `sources/virtualization-containers/qemu/linux-user/s390x/vdso-asmoffset.h`
- **Purpose:** Shared assembly/C constant for s390x signal/VDSO stack frame sizing.
- **Key symbols/config:** `STACK_FRAME_OVERHEAD 160`.
- **Dependencies/integration:** Included by `vdso.S` and `signal.c` to keep frame-size assumptions aligned.
- **Risks/study notes:** Any mismatch across producers/consumers can break call-frame/signal-return correctness.

## `sources/virtualization-containers/qemu/linux-user/s390x/vdso.S`
- **Purpose:** Assembly implementation of replacement s390x VDSO entry points.
- **Key symbols/config:** Macros `raw_syscall`, `vdso_syscall`; exports `__kernel_gettimeofday`, `__kernel_clock_gettime`, `__kernel_clock_getres`, `__kernel_getcpu`, `__kernel_sigreturn`, `__kernel_rt_sigreturn`; markers `sigreturn_region_start/end`.
- **Dependencies/integration:** Built into `vdso.so`; symbols are extracted/embedded via build system; uses `STACK_FRAME_OVERHEAD` and syscall numbers from `<asm/unistd.h>`.
- **Risks/study notes:** Direct syscall stubs depend on stable calling conventions; unwind info intentionally minimal and called out as TODO.

## `sources/virtualization-containers/qemu/linux-user/s390x/vdso.ld`
- **Purpose:** Linker script defining VDSO symbol versioning, program headers, and section layout.
- **Key symbols/config:** Version node `LINUX_2.6.29`; global exported `__kernel_*` symbols; custom `PHDRS` and `SECTIONS` with writable-load segment setup.
- **Dependencies/integration:** Used by VDSO link step in `Makefile.vdso`; controls final ELF metadata consumed by guest runtime.
- **Risks/study notes:** Nonstandard RWX/load arrangement is deliberate for relocation then reprotection; toolchain/linker behavior changes can impact correctness/security properties.

## `sources/virtualization-containers/qemu/linux-user/s390x/vdso.so`
- **Purpose:** Built ELF shared object artifact for s390x replacement VDSO.
- **Key symbols/config:** Binary contains expected exports (`__kernel_gettimeofday`, `__kernel_clock_gettime`, `__kernel_clock_getres`, `__kernel_getcpu`, `__kernel_sigreturn`, `__kernel_rt_sigreturn`) and soname `linux-vdso64.so.1`.
- **Dependencies/integration:** Generated from `vdso.S` + `vdso.ld`; consumed by Meson `gen_vdso` flow to produce includable VDSO payload.
- **Risks/study notes:** Being a checked-in binary can drift from sources/build flags; reproducibility and reviewability are limited versus source-only generation.

