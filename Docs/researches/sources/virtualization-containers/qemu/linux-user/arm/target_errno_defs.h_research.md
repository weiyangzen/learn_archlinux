# Research: sources/virtualization-containers/qemu/linux-user/arm/target_errno_defs.h

Source group: `group-036487-39fe3768ea5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-user/arm/Makefile.vdso`
- **Purpose:** Builds ARM linux-user vDSO shared objects for three endianness modes (`vdso-be8.so`, `vdso-be32.so`, `vdso-le.so`).
- **Important symbols/config:** `LDFLAGS` enforces freestanding shared link (`-nostdlib -shared`), fixed soname `linux-vdso.so.1`, custom linker script `vdso.ld`, fixed max page size 4096, build-id sha1.
- **Dependencies:** Includes `config-target.mak`; sources `vdso.S`, `vdso.ld`, `vdso-asmoffset.h`.
- **Integration role:** Feeds generated `.so` artifacts later converted into `.c.inc` and compiled into linux-user ARM runtime.
- **Risks:** Manual flags and endian-specific compile options can drift from Meson flow; any offset mismatch with signal frame layout breaks trampolines.
- **Study notes:** `-Wl,-use-blx` comment indicates deliberate interworking behavior control.

### `sources/virtualization-containers/qemu/linux-user/arm/cpu_loop.c`
- **Purpose:** Main ARM linux-user execution/exception loop; translates guest traps/syscalls/signals into QEMU linux-user behavior.
- **Important symbols/config:** `cpu_loop`, `do_kernel_trap`, `arm_kernel_cmpxchg32_helper`, `arm_kernel_cmpxchg64_helper`, `atomic_mmu_lookup`, `emulate_arm_fpa11`, `init_main_thread`; kernel helper trap addresses at `0xffff0fxx`.
- **Dependencies:** Signal helpers (`force_sig*`), syscall path (`do_syscall`), mmap/page APIs, ARM CPSR/TLS helpers, semihosting, syndrome info.
- **Integration role:** Central dispatcher between translated CPU exceptions and linux-user ABI semantics (OABI/EABI syscall decode, SIGILL/SIGTRAP mapping, atomic helpers, restart behavior).
- **Risks:** Multiple `FIXME` reads of guest opcode without explicit fault handling; subtle ABI correctness around OABI conversion and PC adjustments; alignment/endian handling in atomic paths is critical.
- **Study notes:** Contains high-fidelity kernel-compat behavior notes (breakpoint UDF patterns, special syscall ranges, signal fault address semantics).

### `sources/virtualization-containers/qemu/linux-user/arm/elfload.c`
- **Purpose:** ARM ELF/linux-user personality glue: hwcap/hwcap2/platform reporting, commpage setup, core-reg dump copy, vDSO image selection.
- **Important symbols/config:** `get_elf_hwcap`, `get_elf_hwcap2`, `elf_hwcap_str`, `get_elf_platform`, `init_guest_commpage`, `get_vdso_image_info`; `HI_COMMPAGE` mapping and helper version word at `0xffff0ffc`.
- **Dependencies:** ARM feature detection (`arm_feature`, `cpu_isar_feature`), memory mapping/protection, page flags, generated `vdso-*.c.inc`.
- **Integration role:** Supplies auxv-visible capability/platform strings and installs helper/commpage/vDSO backing used by signal/syscall paths.
- **Risks:** Commpage mapping uses fixed high VA assumptions; failure exits process; duplicated include of `target_elf.h` suggests minor hygiene issue.
- **Study notes:** BE targets choose between BE8 and BE32 vDSO by ELF flags (`EF_ARM_EABI_VER4` + `EF_ARM_BE8`).

### `sources/virtualization-containers/qemu/linux-user/arm/meson.build`
- **Purpose:** Meson wiring for ARM linux-user subdir, syscall-number header generation, and vDSO blob-to-include generation.
- **Important symbols/config:** `syscall_nr_generators['arm']` invoking `syscallhdr.sh`; `gen_vdso.process(...)` for be8/be32/le with symbol prefixing.
- **Dependencies:** `nwfpe` subdir, shell script generator, prebuilt `.so` artifacts.
- **Integration role:** Ensures all endian vDSO variants are built and available regardless of `TARGET_BIG_ENDIAN` quirk in `source_set.apply()`.
- **Risks:** Build-system coupling between Makefile-produced `.so` and Meson-generated includes can be fragile if paths/targets diverge.
- **Study notes:** Comment explains why both BE and LE headers are always compiled.

### `sources/virtualization-containers/qemu/linux-user/arm/signal.c`
- **Purpose:** ARM linux-user signal frame construction/restoration, sigreturn trampolines, VFP context save/restore.
- **Important symbols/config:** `setup_frame`, `setup_rt_frame`, `do_sigreturn`, `do_rt_sigreturn`, `setup_sigtramp`, `setup_return`; structs `sigframe`, `rt_sigframe`, `target_ucontext`, `target_vfp_sigframe`; constants `SIGFRAME_RC3_OFFSET`, `RT_SIGFRAME_RC3_OFFSET`.
- **Dependencies:** Generic signal core, ARM feature checks, VFP register APIs, user memory lock/unlock helpers, `vdso-asmoffset.h`.
- **Integration role:** Implements ABI-compatible user stack layouts and return mechanics (including FDPIC and Thumb/A32 variants), tightly coupled to vDSO trampoline table.
- **Risks:** Layout/offset correctness is critical; corruption or mismatch causes badframe SIGSEGV; `valid_user_regs()` currently stubbed (`return 1`) so validation is minimal.
- **Study notes:** Includes both real trampoline page setup and legacy “retcode on stack” for ABI compatibility.

### `sources/virtualization-containers/qemu/linux-user/arm/sockbits.h`
- **Purpose:** ARM linux-user socket bit definitions import.
- **Important symbols/config:** Direct include of `../generic/sockbits.h`.
- **Dependencies:** Generic linux-user socket constants.
- **Integration role:** Declares no ARM override; reuses generic mapping.
- **Risks:** Any ARM-specific divergence would be missed unless this wrapper is replaced.
- **Study notes:** Placeholder architecture hook file.

### `sources/virtualization-containers/qemu/linux-user/arm/syscall.tbl`
- **Purpose:** Canonical ARM syscall number table with ABI tags and entry symbols.
- **Important symbols/config:** Columns: `<num> <abi> <name> [entry] [oabi compat entry]`; supports `common/oabi/eabi`; includes modern syscalls up to `462 (mseal)`.
- **Dependencies:** Consumed by header-generation tooling (`syscallhdr.sh`, Meson generator).
- **Integration role:** Source of `TARGET_NR_*` numbering and ABI split behavior used by syscall dispatch.
- **Risks:** Table drift from kernel definitions directly impacts syscall ABI correctness; sparse/legacy holes must remain stable.
- **Study notes:** Explicit compat handling for OABI wrappers (`sys_oabi_*`) and time32/time64 transitions.

### `sources/virtualization-containers/qemu/linux-user/arm/syscallhdr.sh`
- **Purpose:** Generates C headers of `TARGET_NR_*` defines from `syscall.tbl` filtered by ABI set.
- **Important symbols/config:** `my_abis` regex conversion, numeric sort, optional `prefix` and `offset`, include guard synthesis (special `_UAPI` handling).
- **Dependencies:** POSIX shell utilities (`grep`, `sort`, `basename`, `sed`).
- **Integration role:** Build-time bridge from declarative table to compile-time syscall constants.
- **Risks:** Parsing depends on table formatting assumptions and whitespace; shell portability/quoting edge cases.
- **Study notes:** Supports adjusted numbering via `offset` expression output.

### `sources/virtualization-containers/qemu/linux-user/arm/target_cpu.h`
- **Purpose:** ARM linux-user CPU ABI helpers (VA limit, clone reg init, TLS access, SP getter).
- **Important symbols/config:** `MAX_RESERVED_VA` maps to `arm_max_reserved_va`; TLS via `cpu_set_tls/cpu_get_tls`; `cpu_clone_regs_child`.
- **Dependencies:** ARM feature bits and secure/non-secure register access.
- **Integration role:** Shared inline hooks used by generic linux-user core for process/thread setup and address-space policy.
- **Risks:** Wrong VA limit breaks commpage/m-profile behavior; TLS bank selection depends on secure-state logic.
- **Study notes:** M-profile explicitly constrained to `0x7fffffff` to avoid high-address magic regions.

### `sources/virtualization-containers/qemu/linux-user/arm/target_elf.h`
- **Purpose:** ARM linux-user ELF target constants/capability declarations.
- **Important symbols/config:** `ELF_MACHINE=EM_ARM`, `ELFCLASS32`, `HAVE_ELF_HWCAP*`, `HAVE_VDSO_IMAGE_INFO`, `HI_COMMPAGE=0xffff0f00`.
- **Dependencies:** `target_ptrace.h` for `target_pt_regs` used in core dump regset wrapper.
- **Integration role:** Compile-time contract enabling ARM-specific ELF/auxv/commpage/vDSO paths.
- **Risks:** `HI_COMMPAGE` assumption must align with commpage mapping and reserved VA policy.
- **Study notes:** `EXSTACK_DEFAULT true` sets default executable stack behavior for target ELF handling.

### `sources/virtualization-containers/qemu/linux-user/arm/target_errno_defs.h`
- **Purpose:** ARM errno mapping hook.
- **Important symbols/config:** No ARM overrides; includes `../generic/target_errno_defs.h`.
- **Dependencies:** Generic errno definitions.
- **Integration role:** Signals ARM target reuses generic errno translation.
- **Risks:** None specific in this file.
- **Study notes:** Minimal architecture adapter.

### `sources/virtualization-containers/qemu/linux-user/arm/target_fcntl.h`
- **Purpose:** ARM-specific open/fcntl flag definitions before generic include.
- **Important symbols/config:** `TARGET_O_DIRECTORY`, `TARGET_O_NOFOLLOW`, `TARGET_O_DIRECT`, `TARGET_O_LARGEFILE`.
- **Dependencies:** `../generic/fcntl.h`.
- **Integration role:** Ensures ABI-accurate numeric values for ARM target flags.
- **Risks:** Flag value mismatch causes userspace ABI breakage.
- **Study notes:** Only a few flags overridden; rest inherited generically.

### `sources/virtualization-containers/qemu/linux-user/arm/target_flat.h`
- **Purpose:** ARM flat-binary support hook.
- **Important symbols/config:** Includes `../generic/target_flat.h`.
- **Dependencies:** Generic flat ABI support.
- **Integration role:** No ARM customization here.
- **Risks:** None in wrapper itself.
- **Study notes:** Architecture stub file.

### `sources/virtualization-containers/qemu/linux-user/arm/target_mman.h`
- **Purpose:** ARM mmap layout constants.
- **Important symbols/config:** `TASK_UNMAPPED_BASE=0x40000000`, `ELF_ET_DYN_BASE=0x00400000`.
- **Dependencies:** `../generic/target_mman.h`.
- **Integration role:** Influences user VA placement for mappings and ET_DYN load base.
- **Risks:** Address layout mismatches can affect ASLR/compat expectations and collision behavior.
- **Study notes:** Comments cite upstream ARM kernel defaults.

### `sources/virtualization-containers/qemu/linux-user/arm/target_prctl.h`
- **Purpose:** ARM prctl hook placeholder.
- **Important symbols/config:** Comment says no special support required.
- **Dependencies:** None.
- **Integration role:** Confirms fallback to generic behavior.
- **Risks:** Missing future ARM-specific prctl extensions if needed.
- **Study notes:** Intentional no-op file.

### `sources/virtualization-containers/qemu/linux-user/arm/target_proc.h`
- **Purpose:** Implements ARM `/proc/cpuinfo` emulation text generation.
- **Important symbols/config:** `open_cpuinfo`; derives arch/model/features from MIDR + `get_elf_hwcap*`; prints per-online-CPU entries.
- **Dependencies:** ARM feature helpers, MIDR field macros, sysconf, hwcap string mappers.
- **Integration role:** User-visible procfs compatibility layer for target processes.
- **Risks:** Reported CPU identity/features are synthesized; mismatch vs real kernel formatting can break parsers.
- **Study notes:** Non-v8 handling has special formatting differences (variant/part widths, legacy “Hardware/Revision/Serial” lines).

### `sources/virtualization-containers/qemu/linux-user/arm/target_ptrace.h`
- **Purpose:** Defines ARM target register structure for ptrace/core interfaces.
- **Important symbols/config:** `struct target_pt_regs { regs[16], cpsr, orig_r0 }`.
- **Dependencies:** Used by ELF core dump structures and ptrace logic.
- **Integration role:** ABI shape shared across multiple ARM linux-user interfaces.
- **Risks:** Field order/size must match Linux UAPI expectations.
- **Study notes:** Replaces Linux macro-indexed register array style with named fields wrapper.

### `sources/virtualization-containers/qemu/linux-user/arm/target_resource.h`
- **Purpose:** ARM resource-limit hook.
- **Important symbols/config:** Includes `../generic/target_resource.h`.
- **Dependencies:** Generic resource constants/structs.
- **Integration role:** No ARM override.
- **Risks:** None local.
- **Study notes:** Thin adapter.

### `sources/virtualization-containers/qemu/linux-user/arm/target_signal.h`
- **Purpose:** ARM signal ABI flags/capability declarations.
- **Important symbols/config:** `TARGET_SA_RESTORER`, `TARGET_ARCH_HAS_SETUP_FRAME`, `TARGET_ARCH_HAS_SIGTRAMP_PAGE`.
- **Dependencies:** Generic signal definitions.
- **Integration role:** Enables ARM-specific `signal.c` frame/trampoline implementation.
- **Risks:** Wrong flag bits or capability toggles would break handler return path.
- **Study notes:** Explicitly advertises dedicated sigtramp page support.

### `sources/virtualization-containers/qemu/linux-user/arm/target_structs.h`
- **Purpose:** ARM target struct mapping hook.
- **Important symbols/config:** Includes `../generic/target_structs.h`.
- **Dependencies:** Generic target structure definitions.
- **Integration role:** No local overrides.
- **Risks:** None in wrapper.
- **Study notes:** Placeholder architecture include.

### `sources/virtualization-containers/qemu/linux-user/arm/target_syscall.h`
- **Purpose:** ARM syscall ABI constants and policy toggles.
- **Important symbols/config:** `ARM_SYSCALL_BASE`, `ARM_NR_*` private syscall numbers, `UNAME_MACHINE`, `UNAME_MINIMUM_RELEASE`, `TARGET_CLONE_BACKWARDS`, `target_shmlba()`.
- **Dependencies:** Used by syscall decode path in `cpu_loop.c` and generic syscall layer.
- **Integration role:** Encodes ARM-specific syscall numbering quirks, uname reporting, clone argument ordering, SHMLBA.
- **Risks:** Constant mismatch leads to incorrect syscall dispatch or visible ABI inconsistencies.
- **Study notes:** Endianness-specific uname string (`armv5teb` vs `armv5tel`).

### `sources/virtualization-containers/qemu/linux-user/arm/termbits.h`
- **Purpose:** ARM termios/tty bits hook.
- **Important symbols/config:** Includes `../generic/termbits.h`.
- **Dependencies:** Generic termbits.
- **Integration role:** No ARM-specific override.
- **Risks:** None local.
- **Study notes:** Another architecture passthrough.

### `sources/virtualization-containers/qemu/linux-user/arm/vdso-asmoffset.h`
- **Purpose:** Build-time fixed offsets used by assembly/C agreement for sigframe FDPIC slot.
- **Important symbols/config:** `SIGFRAME_RC3_OFFSET=756`, `RT_SIGFRAME_RC3_OFFSET=884`.
- **Dependencies:** Consumed by `vdso.S` and validated in `signal.c` via `QEMU_BUILD_BUG_ON`.
- **Integration role:** Hard contract between generated signal frame layout and trampoline code.
- **Risks:** Any struct layout change without regenerating/adjusting offsets causes broken sigreturn.
- **Study notes:** Comment ties value to `offsetof(struct sigframe, retcode[3])`.

### `sources/virtualization-containers/qemu/linux-user/arm/vdso-be32.so`
- **Purpose:** Prebuilt big-endian (BE32) ARM vDSO ELF image artifact.
- **Important symbols/config:** Embedded exports visible in blob: `__vdso_clock_gettime`, `__vdso_clock_gettime64`, `__vdso_clock_getres`, `__vdso_gettimeofday`, soname `linux-vdso.so.1`, version `LINUX_2.6`.
- **Dependencies:** Generated from `vdso.S` + `vdso.ld` via `Makefile.vdso`.
- **Integration role:** Input to `gen_vdso` that produces C include blob for runtime embedding.
- **Risks:** Binary artifact can become stale relative to source; hard to review in text diffs.
- **Study notes:** Contains `sigreturn_codes` region symbols, indicating trampoline table inclusion.

### `sources/virtualization-containers/qemu/linux-user/arm/vdso-be8.so`
- **Purpose:** Prebuilt big-endian (BE8) ARM vDSO ELF image artifact.
- **Important symbols/config:** Same exported vDSO symbols/versioning as other variants; endian mode differs.
- **Dependencies:** Built from same assembly/linker sources with `-mbig-endian -mbe8`.
- **Integration role:** Selected at runtime for BE EABIv4+ with `EF_ARM_BE8`.
- **Risks:** Same stale-artifact risk; BE8 correctness depends on ELF flag selection logic.
- **Study notes:** Carries `sigreturn_codes` symbol region like other vDSO variants.

### `sources/virtualization-containers/qemu/linux-user/arm/vdso-le.so`
- **Purpose:** Prebuilt little-endian ARM vDSO ELF image artifact.
- **Important symbols/config:** Exports standard vDSO time/gettimeofday symbols; includes sigreturn code region.
- **Dependencies:** Built from `vdso.S` + `vdso.ld` with `-mlittle-endian`.
- **Integration role:** Default vDSO image for little-endian targets (`get_vdso_image_info`).
- **Risks:** Binary-in-repo reviewability and synchronization with sources/build scripts.
- **Study notes:** Used to generate `vdso-le.c.inc`.

### `sources/virtualization-containers/qemu/linux-user/arm/vdso.S`
- **Purpose:** ARM replacement vDSO assembly implementing syscall wrappers and sigreturn trampoline table.
- **Important symbols/config:** Macros `raw_syscall`, `SYSCALL`, `fdpic_thunk`; exported wrappers `__vdso_clock_gettime*`, `__vdso_clock_getres`, `__vdso_gettimeofday`; `sigreturn_codes` table slots; CFI directives for unwinding/signal frames.
- **Dependencies:** `<asm/unistd.h>` syscall numbers, `vdso-asmoffset.h` offsets, linker script placement.
- **Integration role:** Core executable payload embedded as vDSO/commpage companion for linux-user ARM behavior parity.
- **Risks:** Tight ABI coupling with signal frame offsets and unwinder expectations; Thumb/A32 interworking assumptions are subtle.
- **Study notes:** Intentionally mirrors kernel instruction sequences for compatibility with code-inspecting tools/unwinders.

### `sources/virtualization-containers/qemu/linux-user/arm/vdso.ld`
- **Purpose:** Linker script defining vDSO symbol versioning, PHDRs, and section layout.
- **Important symbols/config:** Version node `LINUX_2.6` exports four vDSO symbols; custom PHDR layout includes RWX load segment initially for relocation; explicit section ordering.
- **Dependencies:** Consumed by `Makefile.vdso` link step.
- **Integration role:** Ensures produced vDSO ELF has expected ABI surface and load characteristics for QEMU’s embedding/relocation flow.
- **Risks:** Nonstandard segment permissions/layout may be security-sensitive if post-relocation protections fail.
- **Study notes:** Comments document deliberate writable-at-first design for self-relocation adjustments.

