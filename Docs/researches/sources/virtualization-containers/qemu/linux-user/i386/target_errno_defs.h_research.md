# Research: sources/virtualization-containers/qemu/linux-user/i386/target_errno_defs.h

Source group: `group-036492-474f870b73c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/Makefile.vdso`
- **Purpose:** Builds the i386 linux-user replacement vDSO shared object (`vdso.so`).
- **Key config/symbols:** Includes target config, sets `SUBDIR`, and links with SONAME `linux-gate.so.1`, custom linker script `vdso.ld`, build-id/hash flags, `-m32 -nostdlib -shared`.
- **Dependencies/integration:** Consumes `vdso.S`, `vdso.ld`, `vdso-asmoffset.h`; output is later consumed by Meson `gen_vdso` flow.
- **Risks/study notes:** Toolchain must support 32-bit output; linker-script or offset drift will break signal trampoline ABI.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/cpu_loop.c`
- **Purpose:** Core linux-user x86 execution loop: dispatches traps/syscalls, maps CPU exceptions to host-delivered target signals, initializes thread CPU state.
- **Important symbols/config:** `cpu_loop`, `emulate_vsyscall` (x86_64), `maybe_handle_vm86_trap`, `init_main_thread`, descriptor helpers `write_dt`/`set_idt`, `target_cpu_free`.
- **Dependencies:** Heavy coupling to syscall layer (`do_syscall`), signal layer (`force_sig*`, `process_pending_signals`), memory mapping (`target_mmap/munmap`), x86 CPU internals (`cpu_x86_load_seg`, CR/EFER/hflags fields).
- **Integration role:** Bridge between translated TB execution (`cpu_exec`) and linux-user ABI behavior (syscall calling convention, exception semantics, segment/IDT/GDT setup).
- **Risks:** ABI32/ABI64 branches are easy to regress; exception-to-signal mapping must match Linux behavior; static `idt_table` and manual GDT/IDT construction are brittle.
- **Study notes:** Cross-check with `signal.c` and `target_syscall.h` for stack/segment assumptions and vm86 handling expectations.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/elfload.c`
- **Purpose:** i386 ELF personality hooks for model string, HWCAP/platform auxv values, and core-dump register serialization.
- **Important symbols/config:** `get_elf_cpu_model` returns `"max"`, `get_elf_hwcap` uses `FEAT_1_EDX`, `get_elf_platform` clamps family to `i386..i686`, `elf_core_copy_regs`.
- **Dependencies:** Uses CPU object property `"family"`, task state `orig_ax`, endianness helpers (`tswapal`).
- **Integration role:** Provides architecture-specific callbacks used during ELF load and core dump generation.
- **Risks/study notes:** Platform string is family-clamped, so nonstandard family exposure is intentionally normalized; verify core register layout compatibility with `target_ptrace.h`.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/meson.build`
- **Purpose:** Meson wiring for i386 syscall-number header generation and vDSO symbol extraction.
- **Important symbols/config:** Adds `syscall_nr_generators['i386']` using `syscallhdr.sh`; runs `gen_vdso.process('vdso.so', extra_args: -s __kernel_sigreturn -r __kernel_rt_sigreturn)`.
- **Dependencies:** Requires shell tool, `syscall_32.tbl`, built `vdso.so`, and `gen_vdso` infrastructure defined elsewhere.
- **Integration role:** Injects generated headers/inc into `linux_user_ss` when `TARGET_I386`.
- **Risks/study notes:** Build graph depends on consistent symbol names in `vdso.S`; rename drift breaks generated include artifacts.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/signal.c`
- **Purpose:** Implements x86 linux-user signal frame setup/teardown, including legacy and RT signal paths plus FP/XSTATE save-restore.
- **Important symbols/config:** `setup_frame` (32-bit), `setup_rt_frame`, `do_sigreturn`/`do_rt_sigreturn`, `restore_sigcontext`, `get_sigframe`, FP state enum `FPSTATE_{FSAVE,FXSAVE,XSAVE}`.
- **Dependencies:** CPU feature bits, xsave helpers (`cpu_x86_xsave/xrstor`), user memory access (`lock_user`, `__put_user/__get_user`), altstack helpers, vdso offsets from `i386/vdso-asmoffset.h`.
- **Integration role:** Enforces target Linux ABI-visible signal semantics and coordinates with vDSO trampolines (`__kernel_sigreturn`, `__kernel_rt_sigreturn`).
- **Risks:** Extremely ABI-offset-sensitive; mismatch with `vdso-asmoffset.h` or frame packing can corrupt unwinding/returns; XSAVE magic/size validation is security-critical.
- **Study notes:** Read together with `vdso.S` and Linux x86 signal ABI docs; verify behavior for SA_RESTORER-required x86_64 path and vm86-era 32-bit quirks.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/sockbits.h`
- **Purpose:** Architecture-local include shim.
- **Important symbols/config:** Direct include of `../generic/sockbits.h`.
- **Dependencies/integration:** Reuses generic socket bit definitions for i386 target.
- **Risks/study notes:** Minimal; only risk is generic header semantic changes affecting i386 unexpectedly.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/syscall_32.tbl`
- **Purpose:** Canonical i386 syscall number table (name/entry mapping), used for generating target syscall constants.
- **Important symbols/config:** Rows map `number abi name entry [compat entry] [noreturn]`; includes legacy, compat, and time64-era syscalls.
- **Dependencies:** Parsed by `syscallhdr.sh` via Meson generator.
- **Integration role:** Source-of-truth for generated `TARGET_NR_*` macros used by linux-user syscall dispatch code.
- **Risks:** Drift vs upstream kernel numbering causes wrong syscall translation; sparse/unassigned numbers require parser stability.
- **Study notes:** Treat as data, not logic; validate generator output when table updates (especially around time64 additions).

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/syscall_nr.h`
- **Purpose:** Thin architecture syscall-number include adapter.
- **Important symbols/config:** Includes generated `syscall_32_nr.h`.
- **Dependencies/integration:** Consumed by code needing `TARGET_NR_*` constants.
- **Risks/study notes:** Build depends on generator producing the referenced header name.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/syscallhdr.sh`
- **Purpose:** Generates C `#define TARGET_NR_*` headers from syscall table input.
- **Important symbols/config:** Inputs: table, output, ABI filter, prefix, optional offset; creates include guard derived from output filename.
- **Dependencies:** Uses `grep`, `sort`, shell text processing; expects syscall table format stability.
- **Integration role:** Build-time bridge from kernel-style table data to compile-time constants used in QEMU linux-user.
- **Risks:** Parsing is positional (`read nr abi name entry`), so format changes can silently misgenerate; offset/prefix misuse can remap numbers.
- **Study notes:** Good candidate for regression test with representative table snippets.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_cpu.h`
- **Purpose:** i386 linux-user CPU ABI helper declarations/inlines.
- **Important symbols/config:** `cpu_clone_regs_child`, `cpu_clone_regs_parent`, `cpu_set_tls`, `get_sp_from_cpustate`, declarations for `do_arch_prctl`/`do_set_thread_area`.
- **Dependencies:** Target ABI split (`TARGET_ABI32`) and x86 segment/TLS mechanics.
- **Integration role:** Used by generic linux-user process/thread management paths for clone/TLS/stack operations.
- **Risks/study notes:** TLS path differs significantly between 32-bit (`set_thread_area` + GS reload) and 64-bit (`arch_prctl FS`); mistakes break thread-local storage.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_elf.h`
- **Purpose:** i386 ELF target configuration and auxv architecture extensions.
- **Important symbols/config:** `ELFCLASS32`, `EM_386`, `VDSO_HEADER "vdso.c.inc"`, `elf_check_machine`, AT_SYSINFO injection via `ARCH_DLINFO`.
- **Dependencies:** `target_ptrace.h` for register struct used by core dump gregset.
- **Integration role:** Governs ELF loader compatibility checks and i386-specific aux vector population for vDSO entry.
- **Risks:** i386 uniquely emits `AT_SYSINFO`; mismatch with vDSO setup can break libc fast paths.
- **Study notes:** Review with `elfload.c` and vdso generation flow to understand AT_SYSINFO vs AT_SYSINFO_EHDR behavior.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_errno_defs.h`
- **Purpose:** i386 errno definitions mapping.
- **Important symbols/config:** Delegates to `../generic/target_errno_defs.h`.
- **Dependencies/integration:** Reuses generic target errno mapping in syscall error translation paths.
- **Risks/study notes:** Low local risk; inherits all behavior from generic errno layer.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_fcntl.h`
- **Purpose:** i386 fcntl constants/types wrapper.
- **Important symbols/config:** Includes `../generic/fcntl.h`.
- **Dependencies/integration:** Exposes fcntl ABI constants to syscall emulation.
- **Risks/study notes:** Local file is passive; verify generic file covers i386-specific flags when kernel evolves.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_mman.h`
- **Purpose:** i386 memory-layout constants for userspace mapping defaults.
- **Important symbols/config:** `TASK_UNMAPPED_BASE 0x40000000`, `ELF_ET_DYN_BASE 0x00400000`, then includes generic mman definitions.
- **Dependencies:** Mirrors Linux x86 32-bit address-space conventions.
- **Integration role:** Influences mmap base/randomization behavior and ELF ET_DYN load positioning in linux-user.
- **Risks/study notes:** Wrong base values can cause guest VA conflicts or loader incompatibilities.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_prctl.h`
- **Purpose:** Marker that no extra i386-specific `prctl` constants are needed here.
- **Important symbols/config:** Comment-only file.
- **Dependencies/integration:** Keeps per-arch include contract satisfied.
- **Risks/study notes:** If new i386-only `prctl` behavior is needed, this is a likely extension point.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_proc.h`
- **Purpose:** Marker that no i386-specific `/proc` emulation additions exist.
- **Important symbols/config:** Comment-only file.
- **Dependencies/integration:** Placeholder include target for per-arch `/proc` hooks.
- **Risks/study notes:** Future procfs ABI deltas for i386 would need implementation here.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_ptrace.h`
- **Purpose:** Defines target-visible i386 `user_regs_struct` layout for ptrace/core-dump interactions.
- **Important symbols/config:** `struct target_user_regs_struct` fields in kernel-compatible order.
- **Dependencies:** Used by `target_elf.h` gregset and register copy code in `elfload.c`.
- **Integration role:** ABI contract for register serialization to tooling/debuggers/core files.
- **Risks/study notes:** Field order/size errors are high-impact and hard to diagnose externally.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_resource.h`
- **Purpose:** i386 resource-limit wrapper.
- **Important symbols/config:** Includes `../generic/target_resource.h`.
- **Dependencies/integration:** Uses generic resource constants/struct mappings.
- **Risks/study notes:** Passive wrapper; compatibility depends on generic definitions.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_signal.h`
- **Purpose:** i386 signal ABI feature flags.
- **Important symbols/config:** Defines `TARGET_SA_RESTORER`, `TARGET_ARCH_HAS_SETUP_FRAME`, `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- **Dependencies:** Consumed by generic signal delivery paths and i386 `signal.c`.
- **Integration role:** Enables architecture-owned signal frame construction and trampoline-page usage.
- **Risks/study notes:** These flags gate major control flow; incorrect settings would route to wrong generic/arch signal behavior.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_structs.h`
- **Purpose:** i386 target struct wrapper.
- **Important symbols/config:** Includes `../generic/target_structs.h`.
- **Dependencies/integration:** Uses generic target structure definitions.
- **Risks/study notes:** No local logic; watch for generic struct changes impacting i386 ABI assumptions.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/target_syscall.h`
- **Purpose:** i386-specific syscall ABI constants and data structures (segments, LDT/GDT, vm86, uname/personality knobs).
- **Important symbols/config:** `__USER_CS/__USER_DS`, GDT/LDT constants, `target_modify_ldt_ldt_s`, vm86/vm86plus structs/flags, `UNAME_MACHINE "i686"`, clone/madvise/select feature macros.
- **Dependencies:** Used by syscall emulation, CPU init, signal/vm86 handling.
- **Integration role:** Central ABI header tying linux-user i386 behavior to legacy kernel/userspace contracts.
- **Risks:** Legacy vm86 and descriptor semantics are fragile; typo-like macro names in rare paths can hide latent bugs.
- **Study notes:** Cross-reference with `cpu_loop.c` (segment setup, vm86 traps) and syscall handlers for `modify_ldt`, `set_thread_area`, `arch_prctl`.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/termbits.h`
- **Purpose:** i386 terminal-bits wrapper.
- **Important symbols/config:** Includes `../generic/termbits.h`.
- **Dependencies/integration:** Pulls generic termios/terminal bit definitions.
- **Risks/study notes:** Minimal local risk.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/vdso-asmoffset.h`
- **Purpose:** Hardcoded offset constants linking C signal-frame layout to assembly CFI/trampoline logic.
- **Important symbols/config:** `SIGFRAME_SIGCONTEXT_eip = 64`, `RT_SIGFRAME_SIGCONTEXT_eip = 220`.
- **Dependencies:** Included by `signal.c` (static asserts) and `vdso.S` (CFI definitions).
- **Integration role:** Prevents drift between struct layout and unwind/trampoline assembly.
- **Risks/study notes:** Must be regenerated/updated with any sigframe layout change; mismatch is catastrophic for unwinding/sigreturn correctness.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/vdso.S`
- **Purpose:** Assembly implementation of replacement i386 vDSO symbols plus signal-return stubs with unwind metadata.
- **Important symbols/config:** `__kernel_vsyscall`, `__vdso_*` wrappers, `__kernel_sigreturn`, `__kernel_rt_sigreturn`, macros for syscall argument marshalling and EBX preservation, CFI signal-frame directives.
- **Dependencies:** Linux syscall numbers (`asm/unistd.h`), frame offsets (`vdso-asmoffset.h`), linker versioning in `vdso.ld`.
- **Integration role:** Exported into `vdso.so`, then injected into guest process auxv/loader flow; used by libc and QEMU signal return setup.
- **Risks:** ABI and unwinder correctness rely on exact CFI/offsets; syscall wrapper correctness is critical.
- **Study notes:** Verify `__vdso_getcpu` syscall number choice against intended ABI/tests, since wrapper wiring is easy to misconfigure.

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/vdso.ld`
- **Purpose:** Linker script defining vDSO entrypoint, symbol versions, segment layout, and section placement.
- **Important symbols/config:** `ENTRY(__kernel_vsyscall)`, symbol version blocks `LINUX_2.6`/`LINUX_2.5`, explicit PHDRs, RWX load segment during relocation, `.text` fill with NOP pattern.
- **Dependencies:** Linked with `vdso.S`; consumed by Makefile link rule.
- **Integration role:** Shapes ELF metadata expected by userspace (`linux-gate.so.1`, versioned exports) and QEMU’s vDSO relocation logic.
- **Risks:** Segment permissions/layout mistakes can break relocation, loader compatibility, or hardening expectations.
- **Study notes:** Compare with kernel/user vDSO scripts to understand deliberate divergences (e.g., temporary writable headers/segments).

## FILE: `sources/virtualization-containers/qemu/linux-user/i386/vdso.so`
- **Purpose:** Built binary artifact of the i386 replacement vDSO.
- **Important symbols/config:** ELF shared object exporting `__kernel_vsyscall`, `__kernel_sigreturn`, `__kernel_rt_sigreturn`, and `__vdso_*` symbols with Linux version tags.
- **Dependencies/integration:** Generated from `vdso.S` + `vdso.ld`; consumed by build tooling (`gen_vdso`) and runtime vDSO injection.
- **Risks/study notes:** Binary should not be hand-edited; if source/linker changes, regenerate and re-verify exported symbols/versioning/unwind sections.

