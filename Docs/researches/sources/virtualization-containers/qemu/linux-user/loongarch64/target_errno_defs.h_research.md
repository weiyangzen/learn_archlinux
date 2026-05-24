# Research: sources/virtualization-containers/qemu/linux-user/loongarch64/target_errno_defs.h

Source group: `group-036501-5f1036f3d9ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/Makefile.vdso`
- **Purpose:** Builds LoongArch linux-user replacement VDSO shared object (`vdso.so`).
- **Key config/symbols:** Includes `config-target.mak`; links with `-nostdlib -shared -fpic`, SONAME `linux-vdso.so.1`, custom linker script `vdso.ld`, page size cap `-z,max-page-size=4096`.
- **Dependencies/integration:** Consumes `vdso.S`, `vdso.ld`, `vdso-asmoffset.h`; output is later embedded into linux-user target build.
- **Risks/study notes:** Hard-coded linker flags and ABI offsets must stay aligned with signal frame layout; drift can break unwinding/sigreturn behavior.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/cpu_loop.c`
- **Purpose:** Main LoongArch linux-user execution loop and trap-to-Linux-signal/syscall translation.
- **Key symbols:** `cpu_loop`, `init_main_thread`, break codes `BRK_OVERFLOW/BRK_DIVZERO`; handles `EXCCODE_SYS`, FP exceptions, breakpoints, LSX/LASX-disabled traps, atomic path.
- **Dependencies/integration:** Uses core user-mode runtime (`cpu_exec`, `do_syscall`, `process_pending_signals`, `force_sig_fault`); register ABI mapping uses `gpr[11]` syscall nr and args in `gpr[4..9]`.
- **Risks/study notes:** PC adjust/restart logic around syscalls is sensitive; special returns (`-QEMU_ESIGRETURN`, `-QEMU_ESETPC`) intentionally skip clobbering guest regs.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/elfload.c`
- **Purpose:** ELF target metadata hooks: CPU model string, HWCAP bits, platform string, core-register copyout.
- **Key symbols/config:** `get_elf_cpu_model -> "la464"`, `get_elf_hwcap`, `get_elf_platform -> "loongarch"`, `elf_core_copy_regs`.
- **Dependencies/integration:** Reads LoongArch CPUCFG fields (`FIELD_EX32`) to synthesize auxv HWCAP; uses `target_elf_gregset_t` from target headers.
- **Risks/study notes:** CPU model is fixed string (not eflags-derived); incomplete/incorrect HWCAP exposure can alter guest feature detection paths.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/meson.build`
- **Purpose:** Meson wiring for LoongArch linux-user VDSO embedding and syscall-number header generation.
- **Key config:** `gen_vdso.process('vdso.so', extra_args: ['-r', '__vdso_rt_sigreturn'])`; registers `syscall_nr_generators['loongarch64']` via `syscallhdr.sh`.
- **Dependencies/integration:** Couples built `vdso.so` into `linux_user_ss` for `TARGET_LOONGARCH64`.
- **Risks/study notes:** Generator inputs/ABI filters must match `syscall.tbl`; wrong `-r` symbol would break sigreturn trampoline hookup.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/signal.c`
- **Purpose:** LoongArch signal frame construction/restoration, rt-sigreturn path, and sigtramp installation.
- **Key symbols/config:** `target_sigcontext`, `target_{fpu,lsx,lasx}_context`, `target_sctx_info`, `setup_rt_frame`, `do_rt_sigreturn`, `setup_sigtramp`; magic values `FPU_CTX_MAGIC/LSX_CTX_MAGIC/LASX_CTX_MAGIC`; `SC_USED_FP`.
- **Dependencies/integration:** Depends on `vdso-asmoffset.h` ABI constants and vector/FP internals; integrates with generic linux-user signal delivery (`target_sigsp`, altstack save/restore, sigmask conversion).
- **Risks/study notes:** Frame ABI correctness is critical (alignment/size/offset invariants enforced by `QEMU_BUILD_BUG_ON`); malformed extcontext parsing falls to forced SIGSEGV; LSX/LASX enable-state drives saved context shape.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/sockbits.h`
- **Purpose:** Target socket-bit definitions entrypoint for LoongArch.
- **Key symbols/config:** Include guard + `#include "../generic/sockbits.h"`.
- **Dependencies/integration:** Reuses generic linux-user socket constants.
- **Risks/study notes:** No LoongArch override here; any arch-specific divergence would require explicit local defs.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/syscall.tbl`
- **Purpose:** Canonical syscall-number table consumed to generate LoongArch target syscall macros.
- **Key structure:** Columns encode number, ABI tag (`common`, `64`, `32`, `time32`, etc.), name, kernel entry, optional compat entry.
- **Dependencies/integration:** Parsed by `syscallhdr.sh` (via Meson generator) to create `_nr.h` headers used by linux-user syscall dispatch.
- **Risks/study notes:** Table sync with upstream kernel numbering is high impact; mixed ABI/time64 aliases are easy regression points.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/syscallhdr.sh`
- **Purpose:** Converts filtered rows from `syscall.tbl` into C `#define TARGET_NR_*` headers.
- **Key symbols/config:** ABI filter regex from arg3; optional `prefix` and `offset`; generated include guard from output filename.
- **Dependencies/integration:** Invoked by Meson generator for LoongArch syscall headers.
- **Risks/study notes:** Relies on `grep|sort|read` text pipeline; malformed table rows or unexpected ABI labels can silently alter output ordering/coverage.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_cpu.h`
- **Purpose:** LoongArch linux-user CPU ABI helpers for clone/TLS/stack access.
- **Key symbols:** `cpu_clone_regs_child`, `cpu_clone_regs_parent` (no-op), `cpu_set_tls`, `get_sp_from_cpustate`.
- **Dependencies/integration:** Used by generic linux-user thread/syscall code; register conventions: SP=`gpr[3]`, TLS=`gpr[2]`, child return value in `gpr[4]=0`.
- **Risks/study notes:** Register ABI assumptions must match kernel/userspace calling convention.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_elf.h`
- **Purpose:** LoongArch ELF target configuration for linux-user.
- **Key config:** `ELFCLASS64`, `EM_LOONGARCH`, `EXSTACK_DEFAULT true`, `VDSO_HEADER "vdso.c.inc"`, feature flags for hwcap/platform/core dump.
- **Dependencies/integration:** Exposes `target_elf_gregset_t` wrapping `target_user_pt_regs` from `target_ptrace.h`.
- **Risks/study notes:** Defines global ABI contract used by loader/core-dump code; mismatch affects tooling/debugger expectations.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_errno_defs.h`
- **Purpose:** Target errno mapping selection.
- **Key config:** Directly includes generic errno definitions.
- **Dependencies/integration:** No LoongArch-specific errno overrides in linux-user path.
- **Risks/study notes:** Assumes generic errno values match LoongArch Linux UAPI.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_fcntl.h`
- **Purpose:** Target fcntl/open flag definitions selection.
- **Key config:** Includes `../generic/fcntl.h`.
- **Dependencies/integration:** Feeds syscall argument translation for file-control operations.
- **Risks/study notes:** Any LoongArch-specific flag divergence would need local override.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_mman.h`
- **Purpose:** Memory-layout constants for mmap/ELF placement in LoongArch linux-user.
- **Key config:** `TASK_UNMAPPED_BASE = PAGE_ALIGN((1<<VA_BITS)/3)`; `ELF_ET_DYN_BASE = TASK_UNMAPPED_BASE*2`; then includes generic mman defs.
- **Dependencies/integration:** Used by loader/mmap placement heuristics.
- **Risks/study notes:** VA-space assumptions affect ASLR-like behavior and collision risk with guest mappings.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_prctl.h`
- **Purpose:** Marker that no target-specific `prctl` additions are required.
- **Key symbols/config:** Comment-only file.
- **Dependencies/integration:** Falls back entirely to shared linux-user behavior.
- **Risks/study notes:** Future LoongArch-specific `prctl` ops would require revisiting this stub.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_proc.h`
- **Purpose:** Marker that no target-specific `/proc` handling is implemented.
- **Key symbols/config:** Comment-only file.
- **Dependencies/integration:** Uses generic proc emulation paths.
- **Risks/study notes:** Missing arch-specific proc formatting could matter for strict guest tooling.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_ptrace.h`
- **Purpose:** Defines LoongArch user register layout for ptrace/core interfaces.
- **Key symbols:** `struct target_user_pt_regs` with `regs[32]`, `orig_a0`, `csr_era`, `csr_badv`, `reserved[10]`.
- **Dependencies/integration:** Consumed by ELF core dump structs and ptrace-related code paths.
- **Risks/study notes:** Layout must stay UAPI-compatible with Linux LoongArch `ptrace.h`.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_resource.h`
- **Purpose:** Resource-limit/type definitions selection.
- **Key config:** Includes generic target resource header.
- **Dependencies/integration:** Used by `getrlimit/prlimit` and related translation code.
- **Risks/study notes:** Assumes generic mappings suffice for LoongArch.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_signal.h`
- **Purpose:** Signal ABI header selection + sigtramp capability flag.
- **Key config:** Includes generic signal defs; sets `TARGET_ARCH_HAS_SIGTRAMP_PAGE 1`.
- **Dependencies/integration:** Enables arch-specific trampoline page setup (`setup_sigtramp` in `signal.c`).
- **Risks/study notes:** Flag must match actual runtime tramp installation behavior.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_structs.h`
- **Purpose:** Target struct layout mapping entrypoint.
- **Key config:** Includes generic `target_structs.h`.
- **Dependencies/integration:** Shared syscall struct translation paths.
- **Risks/study notes:** No local overrides; depends on generic layouts being ABI-correct for LoongArch.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/target_syscall.h`
- **Purpose:** LoongArch syscall-layer constants.
- **Key config:** `UNAME_MACHINE "loongarch64"`, minimum release `"5.19.0"`, `TARGET_MCL_*` flags.
- **Dependencies/integration:** Used by uname emulation and syscall constant translation.
- **Risks/study notes:** Kernel release floor influences guest compatibility checks in userland.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/termbits.h`
- **Purpose:** Terminal ioctl/termios bit definitions selection.
- **Key config:** Includes generic `termbits.h`.
- **Dependencies/integration:** Used by tty/ioctl translation in linux-user.
- **Risks/study notes:** No local overrides; arch-specific termios differences would require update.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/vdso-asmoffset.h`
- **Purpose:** Shared hard-coded size/offset constants between C signal code and VDSO assembly unwind metadata.
- **Key symbols:** `sizeof_rt_sigframe`, `sizeof_sigcontext`, `sizeof_sctx_info`, `offsetof_sigcontext*`, `offsetof_fpucontext_fr`.
- **Dependencies/integration:** Included by both `signal.c` and `vdso.S`.
- **Risks/study notes:** This is a fragile ABI lockstep file; any struct layout change must update offsets or unwinding/sigreturn breaks.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/vdso.S`
- **Purpose:** Replacement LoongArch VDSO implementation plus `__vdso_rt_sigreturn` trampoline with DWARF CFI.
- **Key symbols/config:** Exports `__vdso_gettimeofday`, `__vdso_clock_gettime`, `__vdso_clock_getres`, `__vdso_getcpu`, `__vdso_rt_sigreturn`; uses syscall stubs via `$a7`.
- **Dependencies/integration:** Depends on Linux syscall numbers and `vdso-asmoffset.h`; symbol `__vdso_rt_sigreturn` is consumed by build embedding (`-r` selection).
- **Risks/study notes:** CFI offsets are tightly coupled to signal-frame layout (currently FPU baseline); advanced vector-context variability (LSX/LASX) is a key area to audit.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/vdso.ld`
- **Purpose:** Custom linker script and symbol-version map for replacement VDSO.
- **Key config:** Version namespace `LINUX_5.10`; exports only selected `__vdso_*` symbols; explicit `PHDRS` and section ordering.
- **Dependencies/integration:** Used by `Makefile.vdso` during link; shapes load segments, notes, dynamic info, EH frame presence.
- **Risks/study notes:** Segment flags/layout are nontrivial (initial writable relocation assumptions); mistakes can break loader protections or unwind metadata placement.

## `sources/virtualization-containers/qemu/linux-user/loongarch64/vdso.so`
- **Purpose:** Built ELF binary artifact of the replacement VDSO.
- **Key observed symbols/config:** Contains `linux-vdso.so.1`, version `LINUX_5.10`, exported `__vdso_*` functions including `__vdso_rt_sigreturn`.
- **Dependencies/integration:** Embedded by build system for runtime injection/use in LoongArch linux-user emulation.
- **Risks/study notes:** Binary-in-tree can become stale relative to `vdso.S`/`vdso.ld`/offset headers; reproducibility and source-of-truth policy should be checked.

