# Research: sources/virtualization-containers/qemu/linux-user/mips/syscall-args-o32.c.inc

Source group: `group-036504-23643892d84c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-user/mips/cpu_loop.c`
- **Purpose:** Core MIPS linux-user execution loop: run translated CPU, handle traps/syscalls, map exceptions to host signals, and initialize thread CPU/FPU mode from ELF metadata.
- **Important symbols/config:** `cpu_loop`, `do_tr_or_bp`, `init_main_thread`; O32-only `mips_syscall_args[]` + `MIPS_SYSCALL_NUMBER_UNUSED`; syscall restart/sigreturn sentinels (`-QEMU_ERESTARTSYS`, `-QEMU_ESIGRETURN`, `-QEMU_ESETPC`); errno cutoff `(abi_ulong)-1133`.
- **Dependencies:** `do_syscall`, `force_sig*`, `process_pending_signals`, `get_user_ual`, FPU helpers (`GET_FP_CAUSE`, `restore_snan_bit_mode`), ELF ABI flags via `image_info`.
- **Integration role:** Central dispatch point joining TCG execution, syscall ABI marshalling, signal delivery, and per-binary FPU compatibility policy.
- **Risks:** O32 arg-count table drift can corrupt syscall argument extraction; stack reads for args 5-8 can fault; FPU mode negotiation is complex and exits hard on incompatibility; magic errno boundary must match target errno definitions.

### `sources/virtualization-containers/qemu/linux-user/mips/elfload.c`
- **Purpose:** Provides MIPS ELF runtime descriptors: CPU model choice, ELF hwcap/base-platform strings, and core-register dump serialization.
- **Important symbols/config:** `get_elf_cpu_model`, `get_elf_hwcap`, `get_elf_base_platform`, `elf_core_copy_regs`; HWCAP bit enum; feature macros (`GET_FEATURE_*`).
- **Dependencies:** CPU env fields (`insn_flags`, CP0 config/status), ELF flags (`EF_MIPS_*`), `target_elf_gregset_t`, endian swap helpers (`tswapl`).
- **Integration role:** Feeds ELF loader/auxv/core-dump paths with architecture-accurate identity/capabilities.
- **Risks:** Model/hwcap mapping can become stale as new CPUs/features land; missed bits affect guest feature detection and loader behavior.

### `sources/virtualization-containers/qemu/linux-user/mips/meson.build`
- **Purpose:** Registers generator for MIPS syscall-number headers.
- **Important symbols/config:** `syscall_nr_generators['mips']`; invokes `syscallhdr.sh`; fixed offset `"4000"` for O32 numbering base.
- **Dependencies:** Meson generator pipeline, `syscallhdr.sh`, syscall table inputs.
- **Integration role:** Build-time source of `TARGET_NR_*` constants used by syscall emulation.
- **Risks:** Wrong offset/args produce globally incorrect syscall numbers.

### `sources/virtualization-containers/qemu/linux-user/mips/signal.c`
- **Purpose:** Implements MIPS linux-user signal frame setup/restore and sigreturn trampolines (legacy and RT).
- **Important symbols/config:** ABI-specific `target_sigcontext`; `setup_sigcontext`, `restore_sigcontext`, `setup_frame` (O32), `setup_rt_frame`, `do_sigreturn`, `do_rt_sigreturn`, `setup_sigtramp`; ISA mode fixup via `mips_set_hflags_isa_mode_from_pc`.
- **Dependencies:** user-memory access macros (`__put_user`, `__get_user`, `lock_user_struct`), signal mask conversion helpers, altstack helpers, trace hooks.
- **Integration role:** Bridges QEMU CPU state and guest-visible Linux signal ABI, including handler entry and return semantics.
- **Risks:** Frame layout must exactly match kernel ABI; bad user frame handling forces `SIGSEGV`; comments note uncertainty around nested signals (`CP0_EPC` reset behavior).

### `sources/virtualization-containers/qemu/linux-user/mips/sockbits.h`
- **Purpose:** MIPS socket-level constants and socket type/flag definitions for ABI translation.
- **Important symbols/config:** `TARGET_SOL_SOCKET`, `TARGET_SO_*`, `enum sock_type`, `TARGET_SOCK_TYPE_MASK`, `TARGET_SOCK_CLOEXEC/NONBLOCK`.
- **Dependencies:** Generic socket/syscall translation layers; `TARGET_O_*` flags.
- **Integration role:** Ensures socket options/types from guest MIPS map correctly to host operations.
- **Risks:** Constant mismatches with kernel UAPI cause subtle runtime behavior bugs.

### `sources/virtualization-containers/qemu/linux-user/mips/syscall-args-o32.c.inc`
- **Purpose:** O32 syscall argument-count table indexed by syscall number (post-`-4000` normalization).
- **Important symbols/config:** Entries `0..462`; holes marked `MIPS_SYSCALL_NUMBER_UNUSED`; includes new time64/io_uring/etc syscall counts.
- **Dependencies:** Consumed by `cpu_loop.c` for stack argument fetch policy.
- **Integration role:** Decides how many args are read from regs vs stack for O32 dispatch.
- **Risks:** Any count/index drift breaks syscall ABI marshalling silently.

### `sources/virtualization-containers/qemu/linux-user/mips/syscall_nr.h`
- **Purpose:** Thin include wrapper for generated O32 syscall number header.
- **Important symbols/config:** `#include "syscall_o32_nr.h"`.
- **Dependencies:** Build-generated header output.
- **Integration role:** Stable include path used by linux-user MIPS code.
- **Risks:** Build/generation failure propagates as missing syscall constants.

### `sources/virtualization-containers/qemu/linux-user/mips/syscall_o32.tbl`
- **Purpose:** Authoritative O32 syscall table with numbers, names, and kernel entry symbols.
- **Important symbols/config:** Number/name mapping through legacy and modern syscalls, reserved gaps, arch-specific range, time64 additions.
- **Dependencies:** Parsed by generator scripts; aligned with kernel syscall metadata.
- **Integration role:** Source of truth feeding generated `TARGET_NR_*` and related syscall ABI artifacts.
- **Risks:** Divergence from kernel table or from `syscall-args-o32.c.inc` introduces dispatch/compat defects.

### `sources/virtualization-containers/qemu/linux-user/mips/syscallhdr.sh`
- **Purpose:** Generates header macros (`TARGET_NR_*`) from syscall tables.
- **Important symbols/config:** ABI filter via regex (`my_abis`), optional prefix/offset, special-case rename `fadvise64 -> fadvise64_64`, include guard synthesis.
- **Dependencies:** POSIX shell tools (`grep`, `sort`, `sed`), table format stability.
- **Integration role:** Build-time transformer used by Meson syscall-number generation.
- **Risks:** Text-parsing assumptions can fail if table format changes; sort/filter mistakes reorder or drop definitions.

### `sources/virtualization-containers/qemu/linux-user/mips/target_cpu.h`
- **Purpose:** MIPS target hooks for clone register setup, TLS setup, and SP access.
- **Important symbols/config:** `cpu_clone_regs_child`, `cpu_clone_regs_parent`, `cpu_set_tls`, `get_sp_from_cpustate`.
- **Dependencies:** `TaskState` (`use_k0_tls`), CP0 user-local register.
- **Integration role:** Connects generic thread/syscall logic to MIPS register conventions (v0/a3 return, `$sp`, TLS mirrors).
- **Risks:** TLS dual-write (`CP0_UserLocal` and optional `gpr[26]`) must match guest runtime expectations.

### `sources/virtualization-containers/qemu/linux-user/mips/target_elf.h`
- **Purpose:** MIPS ELF target traits and core-regset type definition.
- **Important symbols/config:** `ELF_CLASS=ELFCLASS32`, `ELF_MACHINE=EM_MIPS`, `EXSTACK_DEFAULT=true`, `HAVE_ELF_*` feature flags, `target_elf_gregset_t`.
- **Dependencies:** `target_ptrace.h` for `target_pt_regs`.
- **Integration role:** Configures linux-user ELF loader/core-dump behavior for MIPS target.
- **Risks:** Hardcoded class/machine expectations matter for mixed-ABI handling.

### `sources/virtualization-containers/qemu/linux-user/mips/target_errno_defs.h`
- **Purpose:** Overrides generic errno numbers with MIPS ABI-specific values.
- **Important symbols/config:** Extensive `#undef/#define TARGET_E*`; notable high value `TARGET_EDQUOT 1133`.
- **Dependencies:** `../generic/target_errno_defs.h`; syscall return handling in `cpu_loop.c`.
- **Integration role:** Canonical target errno mapping for all translated syscalls.
- **Risks:** Mismatch with syscall-error cutoff logic (`-1133`) or host mapping causes wrong guest-visible errors.

### `sources/virtualization-containers/qemu/linux-user/mips/target_fcntl.h`
- **Purpose:** MIPS `fcntl/open` constants and lock-struct ABI definitions.
- **Important symbols/config:** `TARGET_O_*`, `TARGET_F_*`; 32-bit `struct target_flock`; `TARGET_F_*LK64`.
- **Dependencies:** `../generic/fcntl.h`; ABI width via `TARGET_ABI_BITS`.
- **Integration role:** Governs flag/structure translation for file-control syscalls.
- **Risks:** Struct packing/layout errors break lock semantics and userspace compatibility.

### `sources/virtualization-containers/qemu/linux-user/mips/target_mman.h`
- **Purpose:** MIPS memory-management constants and address-space layout helpers.
- **Important symbols/config:** `TARGET_MAP_*`, `TARGET_PROT_SEM`, `TASK_UNMAPPED_BASE`, `ELF_ET_DYN_BASE`.
- **Dependencies:** `TARGET_VIRT_ADDR_SPACE_BITS`, page macros, `../generic/target_mman.h`.
- **Integration role:** Influences mmap/mprotect translation and loader placement policy.
- **Risks:** Address-base miscalculation can cause collisions or ASLR/layout regressions.

### `sources/virtualization-containers/qemu/linux-user/mips/target_prctl.h`
- **Purpose:** Implements MIPS `prctl` FP-mode get/set behavior.
- **Important symbols/config:** `do_prctl_get_fp_mode`, `do_prctl_set_fp_mode`; mode bits `PR_FP_MODE_FR/FRE`; capability checks (`FCR0_F64`, `FCR0_FREP`); FPR lane reshuffling when toggling FR.
- **Dependencies:** CPU status/config bitmasks, FPU register layout (`fpr_t`, `FP_ENDIAN_IDX`), MIPS hflags.
- **Integration role:** Runtime FP ABI transition mechanism exposed to guest userspace.
- **Risks:** Incorrect FR transition data shuffle can corrupt FP state; strict validity checks return `-TARGET_EOPNOTSUPP` for unsupported combos.

### `sources/virtualization-containers/qemu/linux-user/mips/target_proc.h`
- **Purpose:** Declares absence of MIPS-specific `/proc` customizations.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Generic `/proc` handling.
- **Integration role:** Explicitly defers to shared implementation.
- **Risks:** None in-file; feature gaps would live elsewhere.

### `sources/virtualization-containers/qemu/linux-user/mips/target_ptrace.h`
- **Purpose:** Defines MIPS `pt_regs` layout for ptrace/core-dump interfaces.
- **Important symbols/config:** `struct target_pt_regs` with GPRs, `lo/hi`, and CP0 EPC/badvaddr/status/cause.
- **Dependencies:** `abi_ulong` sizing, ELF core regset usage.
- **Integration role:** Shared register ABI contract across ptrace-like and dump paths.
- **Risks:** Field ordering/size mismatches break debugger and core analysis tooling.

### `sources/virtualization-containers/qemu/linux-user/mips/target_resource.h`
- **Purpose:** MIPS-specific resource-limit constant overrides.
- **Important symbols/config:** `TARGET_RLIM_INFINITY=0x7fffffffUL`; remapped `TARGET_RLIMIT_*` indices (`NOFILE=5`, `AS=6`, `RSS=7`, `NPROC=8`, `MEMLOCK=9`).
- **Dependencies:** `../generic/target_resource.h`.
- **Integration role:** Corrects get/setrlimit ABI numbers and semantics for MIPS guests.
- **Risks:** Wrong indices return/set incorrect resource categories.

### `sources/virtualization-containers/qemu/linux-user/mips/target_signal.h`
- **Purpose:** MIPS signal numbers, sigaction flags, altstack struct/flags, and signal ABI feature toggles.
- **Important symbols/config:** `TARGET_SIG*` numbering, `TARGET_SA_*`, `target_stack_t`, `TARGET_ARCH_HAS_SETUP_FRAME` (O32), `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- **Dependencies:** Generic signal emulation framework and ABI-dependent build flags.
- **Integration role:** Defines compile-time ABI constants consumed by `signal.c` and signal-common paths.
- **Risks:** Numeric mismatches alter delivered signal identity/handler behavior.

### `sources/virtualization-containers/qemu/linux-user/mips/target_structs.h`
- **Purpose:** MIPS IPC-related structure layouts (`ipc_perm`, `shmid_ds`, `semid64_ds`).
- **Important symbols/config:** `struct target_ipc_perm`, `struct target_shmid_ds`, `TARGET_SEMID64_DS`, `struct target_semid64_ds`.
- **Dependencies:** SysV IPC syscall translators and ABI scalar types.
- **Integration role:** Ensures guest-visible IPC memory layout compatibility.
- **Risks:** Padding/alignment mistakes break IPC control/data exchange.

### `sources/virtualization-containers/qemu/linux-user/mips/target_syscall.h`
- **Purpose:** MIPS syscall-environment constants and minor helpers.
- **Important symbols/config:** `UNAME_MACHINE`, `UNAME_MINIMUM_RELEASE`, `TARGET_CLONE_BACKWARDS`, `TARGET_MCL_*`, `TARGET_SYSMIPS_*`, `target_shmlba()`.
- **Dependencies:** Generic syscall layer expects these per-target hooks/macros.
- **Integration role:** Adjusts syscall semantics/reporting to MIPS Linux expectations.
- **Risks:** Wrong constants affect uname output, clone arg ordering, SysMIPS behavior, SHMLBA alignment.

### `sources/virtualization-containers/qemu/linux-user/mips/termbits.h`
- **Purpose:** MIPS termios/tty ABI definitions: structs, bitfields, baud constants, and ioctl numbers.
- **Important symbols/config:** `target_termios*` structs, `TARGET_*` `c_iflag/c_oflag/c_cflag/c_lflag` bits, `TARGET_V*` cc indices, extensive `TARGET_TIOC*`/`TARGET_TC*` ioctls.
- **Dependencies:** ioctl translation macros (`TARGET_IO*`), serial/winsize type declarations from common headers.
- **Integration role:** Backbone for tty ioctl and termios data translation in linux-user emulation.
- **Risks:** Large constant surface is maintenance-heavy; any mismatch causes hard-to-debug terminal behavior regressions.

**Study notes across this group:** Key coupling points are `syscall_o32.tbl` ↔ `syscallhdr.sh` ↔ generated `syscall_nr.h` and `syscall-args-o32.c.inc` ↔ `cpu_loop.c` dispatch. For behavior debugging, prioritize `cpu_loop.c` + `signal.c` state transitions, then validate ABI constants in `target_*` headers.

