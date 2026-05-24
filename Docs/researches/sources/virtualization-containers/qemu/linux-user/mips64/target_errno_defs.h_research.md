# Research: sources/virtualization-containers/qemu/linux-user/mips64/target_errno_defs.h

Source group: `group-036505-d4c45f08a079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-user/mips64/cpu_loop.c`
- **Purpose**: Thin wrapper that reuses generic MIPS linux-user CPU loop logic for MIPS64.
- **Important symbols/config**: No local symbols; entirely `#include "../mips/cpu_loop.c"`.
- **Dependencies**: `linux-user/mips/cpu_loop.c`.
- **Integration role**: Keeps mips64 target wired into shared MIPS execution/exception loop without duplicating code.
- **Risks**: ABI-specific behavior is indirect; changes in shared MIPS loop can silently affect mips64.
- **Study notes**: Real behavior is in included MIPS file; inspect that for syscall trap/exception dispatch details.

### `sources/virtualization-containers/qemu/linux-user/mips64/elfload.c`
- **Purpose**: Reuse MIPS ELF loader implementation for mips64 linux-user.
- **Important symbols/config**: Direct include of `../mips/elfload.c`.
- **Dependencies**: Shared MIPS ELF loading path.
- **Integration role**: Centralizes ELF loading semantics across MIPS variants.
- **Risks**: ABI/ELF-flag edge cases must be handled in shared code; local file offers no guardrails.
- **Study notes**: Pair with `target_elf.h` in this directory for mips64 ABI checks.

### `sources/virtualization-containers/qemu/linux-user/mips64/meson.build`
- **Purpose**: Registers syscall-number header generation for `mips64`.
- **Important symbols/config**:
  - `syscall_nr_generators += { 'mips64': generator(...) }`
  - Uses `syscallhdr.sh`; passes extra args `''` (prefix) and `TARGET_SYSCALL_OFFSET` (offset macro name).
- **Dependencies**: Meson `generator`, shell script `syscallhdr.sh`, syscall table inputs.
- **Integration role**: Build-time bridge from `.tbl` syscall definitions to generated `*_nr.h`.
- **Risks**: Wrong script args or table format breaks syscall constant generation.
- **Study notes**: Verify generated headers during build logs when syscall dispatch mismatches appear.

### `sources/virtualization-containers/qemu/linux-user/mips64/signal.c`
- **Purpose**: mips64 signal emulation entrypoint with target-header selection override.
- **Important symbols/config**:
  - `#define MIPS_TARGET_SIGNAL_H` before including shared `../mips/signal.c`.
  - Comment indicates forcing inclusion of `mips64/target_signal.h`.
- **Dependencies**: Shared MIPS signal implementation + local `target_signal.h`.
- **Integration role**: Shares signal machinery while ensuring mips64 signal constants/layouts are used.
- **Risks**: Macro/include-order fragility; accidental header resolution changes can corrupt signal ABI.
- **Study notes**: Debug signal frame issues by checking this macro path first.

### `sources/virtualization-containers/qemu/linux-user/mips64/sockbits.h`
- **Purpose**: Re-export shared MIPS socket bit definitions.
- **Important symbols/config**: Include-only wrapper.
- **Dependencies**: `../mips/sockbits.h`.
- **Integration role**: ABI consistency for socket flags/options.
- **Risks**: None locally; shared-header regressions propagate.
- **Study notes**: Check shared file for actual constants mapping.

### `sources/virtualization-containers/qemu/linux-user/mips64/syscall_n32.tbl`
- **Purpose**: Syscall number table for MIPS **n32 ABI**.
- **Important symbols/config**:
  - Format: `<nr> n32 <name> <entry> <compat-entry?>`.
  - Heavy use of `compat_sys_*` wrappers and many `*_time32` entries.
  - Includes newer syscalls (`io_uring_*`, `openat2`, `landlock_*`, `mseal`).
  - Numbering gaps/reservations documented (e.g., 333–402 unassigned, 447 reserved).
- **Dependencies**: Consumed by `syscallhdr.sh`/Meson generator; runtime mapping logic in syscall dispatcher.
- **Integration role**: Authoritative n32 syscall ABI map for generated `syscall_n32_nr.h`.
- **Risks**:
  - Drift from kernel tables causes wrong syscall routing.
  - Time32/time64 split is error-prone.
  - `compat_` vs native handler mismatches can break structs/arg marshalling.
- **Study notes**: For syscall bugs, compare this table’s entry symbol against dispatcher implementation and generated macros.

### `sources/virtualization-containers/qemu/linux-user/mips64/syscall_n64.tbl`
- **Purpose**: Syscall number table for MIPS **n64 ABI**.
- **Important symbols/config**:
  - Format: `<nr> n64 <name> <entry>`.
  - More direct `sys_*` handlers than n32; fewer compat wrappers.
  - Includes modern syscall set up to `mseal`.
  - Reserved ranges noted (e.g., 329–423 reserved).
- **Dependencies**: Header generation pipeline + syscall dispatch layer.
- **Integration role**: Source of truth for `syscall_n64_nr.h` constants used with offseted target syscall numbers.
- **Risks**:
  - Kernel/QEMU divergence leads to ABI breakage.
  - Reserved slots and unusual ABI tags (e.g., one `common` line) can confuse parsers if assumptions are strict.
- **Study notes**: Validate parser behavior on non-`n64` ABI token lines and sparse numbering.

### `sources/virtualization-containers/qemu/linux-user/mips64/syscall_nr.h`
- **Purpose**: Selects syscall-number namespace by target ABI.
- **Important symbols/config**:
  - `TARGET_ABI_MIPSO32` → offset `4000`, include `syscall_o32_nr.h`
  - `TARGET_ABI_MIPSN32` → offset `6000`, include `syscall_n32_nr.h`
  - else (n64) → offset `5000`, include `syscall_n64_nr.h`
- **Dependencies**: ABI compile-time defines, generated headers.
- **Integration role**: Central ABI switch for `TARGET_NR_*` macros.
- **Risks**: Wrong ABI define at build time remaps entire syscall table incorrectly.
- **Study notes**: Offsets are integral to MIPS linux syscall encoding; check this first when all syscalls appear shifted.

### `sources/virtualization-containers/qemu/linux-user/mips64/syscallhdr.sh`
- **Purpose**: Generates C headers (`TARGET_NR_*`) from syscall `.tbl` files.
- **Important symbols/config**:
  - Inputs: table, output path, ABI filter list, prefix, optional offset.
  - Builds include guard from output filename.
  - Filters lines by ABI via `grep -E`, sorts numerically, emits defines.
  - If offset set, emits `(#offset + nr)` form.
- **Dependencies**: POSIX shell tools (`grep`, `sort`, `sed`, `tr`, `basename`).
- **Integration role**: Build-time codegen used by Meson generator entry.
- **Risks**:
  - Assumes table format stability and whitespace conventions.
  - Grep pattern may silently skip malformed lines.
  - `sort -n`/shell arithmetic relies on numeric `nr`.
- **Study notes**: Re-run script manually for debugging generated header discrepancies.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_cpu.h`
- **Purpose**: mips64 linux-user CPU target wrapper to shared MIPS target CPU defs.
- **Important symbols/config**: Include-only `../mips/target_cpu.h`.
- **Dependencies**: Shared MIPS target CPU structures/macros.
- **Integration role**: Namespace-local entrypoint expected by linux-user target build.
- **Risks**: Local file cannot enforce mips64-only constraints.
- **Study notes**: Follow include chain into shared MIPS file for actual register/env definitions.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_elf.h`
- **Purpose**: MIPS64 ELF target metadata and core-dump register set shape.
- **Important symbols/config**:
  - `ELF_CLASS ELFCLASS64`, `ELF_MACHINE EM_MIPS`, `EXSTACK_DEFAULT true`.
  - `elf_check_abi(x)` switches on `TARGET_ABI_MIPSN32` and `EF_MIPS_ABI2`.
  - Enables `HAVE_ELF_HWCAP`, `HAVE_ELF_BASE_PLATFORM`, `HAVE_ELF_CORE_DUMP`.
  - Defines `target_elf_gregset_t` with union: raw reserved[45] and `target_pt_regs`.
- **Dependencies**: `target_ptrace.h`, ELF constants/macros.
- **Integration role**: Controls ELF acceptance and core register layout for linux-user mips64.
- **Risks**:
  - ABI-flag check errors can load wrong binaries.
  - `gregset` layout mismatch affects ptrace/core dump tooling compatibility.
- **Study notes**: Compare with Linux `arch/mips/include/asm/elf.h` when debugging core dumps/ABI rejects.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_errno_defs.h`
- **Purpose**: Declares mips64 errno mapping source as shared MIPS definitions.
- **Important symbols/config**: Guard + include `../mips/target_errno_defs.h`.
- **Dependencies**: Shared errno constants.
- **Integration role**: Keeps target errno values aligned with MIPS Linux ABI.
- **Risks**: Any mismatch in shared errno table propagates to syscall error translation.
- **Study notes**: Useful anchor when host/target errno confusion appears.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_fcntl.h`
- **Purpose**: Reuse MIPS fcntl constants/structures.
- **Important symbols/config**: Include-only.
- **Dependencies**: `../mips/target_fcntl.h`.
- **Integration role**: ABI definitions for file-control syscalls.
- **Risks**: Shared-definition drift.
- **Study notes**: Check shared header for `O_*`, `F_*` mapping details.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_mman.h`
- **Purpose**: Reuse MIPS memory-management constants.
- **Important symbols/config**: Include-only.
- **Dependencies**: `../mips/target_mman.h`.
- **Integration role**: `mmap/mprotect/mlock` flag ABI definitions.
- **Risks**: Incorrect flags can cause subtle memory syscall behavior differences.
- **Study notes**: Pair with syscall handlers for memory-related bug tracing.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_prctl.h`
- **Purpose**: Reuse MIPS `prctl` constants.
- **Important symbols/config**: Include-only.
- **Dependencies**: `../mips/target_prctl.h`.
- **Integration role**: Target-specific `prctl` option mapping.
- **Risks**: Shared mapping errors affect process-control semantics.
- **Study notes**: Inspect shared file when adding new `prctl` support.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_proc.h`
- **Purpose**: Explicitly states no mips64-specific `/proc` support additions here.
- **Important symbols/config**: Comment only.
- **Dependencies**: None local.
- **Integration role**: Signals reliance on generic linux-user proc handling.
- **Risks**: Missing arch-specific `/proc` quirks may remain unimplemented.
- **Study notes**: If `/proc` incompatibilities arise, this is a likely extension point.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_ptrace.h`
- **Purpose**: Defines target MIPS register set structure for ptrace/core contexts.
- **Important symbols/config**:
  - `struct target_pt_regs` with `regs[32]`, `lo`, `hi`, `cp0_epc`, `cp0_badvaddr`, `cp0_status`, `cp0_cause`.
- **Dependencies**: `target_ulong` type from broader target headers.
- **Integration role**: Shared by ptrace handling and `target_elf_gregset_t`.
- **Risks**: Field order/size mismatch breaks debugger and signal/core interoperability.
- **Study notes**: Critical ABI struct; preserve exact layout when modifying.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_resource.h`
- **Purpose**: Reuse MIPS resource-limit definitions.
- **Important symbols/config**: Include-only.
- **Dependencies**: `../mips/target_resource.h`.
- **Integration role**: `getrlimit/setrlimit` constant mapping.
- **Risks**: Shared table errors affect resource syscall behavior.
- **Study notes**: Relevant for ulimit-related incompatibilities.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_signal.h`
- **Purpose**: MIPS64 target signal numbers, flags, and stack types for linux-user emulation.
- **Important symbols/config**:
  - Signal numbers `TARGET_SIGHUP..TARGET_SIGRTMIN`, aliases (`SIGABRT`, `SIGCLD`, `SIGPOLL`).
  - Notable quirk: `TARGET_SIGSTKFLT 7 /* XXX: incorrect */`.
  - `target_sigaltstack` struct (`ss_sp`, `ss_size`, `ss_flags`).
  - SA flags (`TARGET_SA_*`), SS flags (`TARGET_SS_*`, `TARGET_SS_AUTODISARM`), `TARGET_MINSIGSTKSZ`.
  - `TARGET_ARCH_HAS_SETUP_FRAME` only for `TARGET_ABI_MIPSO32`; `TARGET_ARCH_HAS_SIGTRAMP_PAGE` enabled.
- **Dependencies**: Used by shared signal emulation code.
- **Integration role**: Defines target-visible signal ABI and frame setup capabilities.
- **Risks**:
  - Incorrect/legacy constants can alter app signal behavior.
  - ABI-conditional frame support can produce divergent behavior across o32/n32/n64.
- **Study notes**: Cross-check with Linux MIPS signal ABI docs when diagnosing handler/altstack issues.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_structs.h`
- **Purpose**: Reuse shared MIPS target structure definitions.
- **Important symbols/config**: Include-only `../mips/target_structs.h`.
- **Dependencies**: Shared target struct ABI definitions.
- **Integration role**: Provides common syscall struct layouts for mips64 target.
- **Risks**: Hidden coupling to shared struct packing/alignment.
- **Study notes**: Primary place to inspect when struct argument marshalling fails.

### `sources/virtualization-containers/qemu/linux-user/mips64/target_syscall.h`
- **Purpose**: MIPS64 linux-user syscall/ABI constants and small helpers.
- **Important symbols/config**:
  - `UNAME_MACHINE "mips64"`, `UNAME_MINIMUM_RELEASE "2.6.32"`.
  - `TARGET_CLONE_BACKWARDS`.
  - `TARGET_MCL_CURRENT/FUTURE/ONFAULT`.
  - `TARGET_FORCE_SHMLBA`.
  - `TARGET_SYSMIPS_*` operation constants.
  - `target_shmlba(CPUMIPSState *env)` returns `0x40000`.
- **Dependencies**: `CPUMIPSState`, syscall translation/implementation code.
- **Integration role**: Arch-specific policy knobs for syscall translation layer.
- **Risks**:
  - Hardcoded values (e.g., SHMLBA) must match ABI expectations.
  - Clone argument order flag is critical for correct process creation semantics.
- **Study notes**: Start here for MIPS-only syscall behavior differences from other targets.

### `sources/virtualization-containers/qemu/linux-user/mips64/termbits.h`
- **Purpose**: Reuse shared MIPS terminal ioctl/termios bit definitions.
- **Important symbols/config**: Include-only wrapper.
- **Dependencies**: `../mips/termbits.h`.
- **Integration role**: Terminal-related ABI constants in ioctl path.
- **Risks**: Shared-definition mismatch can break TTY behavior.
- **Study notes**: Check shared header when terminal flags appear mis-translated.

