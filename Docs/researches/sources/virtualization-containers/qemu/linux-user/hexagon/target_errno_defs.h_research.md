# Research: sources/virtualization-containers/qemu/linux-user/hexagon/target_errno_defs.h

Source group: `group-036490-3745cd9b435e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-user/hexagon/cpu_loop.c`
- Purpose: Main Linux-user execution loop for Hexagon target; dispatches traps/exceptions, syscalls, and pending signals.
- Important symbols/config: `cpu_loop()`, `init_main_thread()`, trap cases (`HEX_EVENT_TRAP0`, `EXCP_ATOMIC`, `EXCP_DEBUG`, alignment/invalid packet causes), syscall ABI (`r6` syscall number, `r0..r5` args, PC advance by 4).
- Dependencies: QEMU user-mode runtime (`cpu_exec*`, `qemu_process_cpu_events`, `do_syscall`, `process_pending_signals`, `force_sig_fault`), Hexagon register constants.
- Integration role: Core handoff point between translated CPU execution and Linux-user emulation services (syscall layer, signal delivery, debug/atomic handling).
- Risks: PC adjustment around syscall restart is correctness-critical; wrong trap mapping can mis-signal guest; default unhandled trap exits process immediately.
- Study notes: Confirm Hexagon trap encoding/semantics (`trap0(#1)` path) and how `-QEMU_ESETPC`/`-QEMU_ESIGRETURN` are used by signal/syscall subsystems.

### `sources/virtualization-containers/qemu/linux-user/hexagon/elfload.c`
- Purpose: Maps ELF `e_flags` values to QEMU Hexagon CPU model strings.
- Important symbols/config: `get_elf_cpu_model(uint32_t eflags)` with explicit mappings (`v5`..`v73`, plus `v67t`/`v71t` aliases).
- Dependencies: Standard `snprintf`; consumed by ELF loader path in linux-user.
- Integration role: Selects/labels CPU model at load time so guest binary ISA level matches emulated core.
- Risks: Unknown flags degrade to string `"unknown (0x...)"`; stale mapping can break newer toolchains/binaries.
- Study notes: Compare with upstream Hexagon ELF flag definitions to ensure completeness and compatibility.

### `sources/virtualization-containers/qemu/linux-user/hexagon/meson.build`
- Purpose: Registers Hexagon syscall-number header generator in build system.
- Important symbols/config: Adds `syscall_nr_generators['hexagon']` using `syscallhdr.sh`, output `@BASENAME@_nr.h`.
- Dependencies: Meson `generator()`, shell script `syscallhdr.sh`, input syscall table(s).
- Integration role: Build-time bridge from declarative syscall table to C preprocessor constants used by syscall emulation.
- Risks: Script argument contract mismatch or table format drift can silently generate wrong syscall numbers.
- Study notes: Trace where generated `_nr.h` is included to verify ABI selector args and optional offsets.

### `sources/virtualization-containers/qemu/linux-user/hexagon/signal.c`
- Purpose: Implements Hexagon Linux-user signal frame setup/restore and `rt_sigreturn` behavior.
- Important symbols/config: Target frame structs (`target_user_regs_struct`, `target_ucontext`, `target_rt_sigframe`), `QEMU_BUILD_BUG_ON(sizeof...==48*4)`, `setup_rt_frame()`, `do_rt_sigreturn()`, `setup_sigtramp()`, `TARGET_ARCH_HAS_SIGTRAMP_PAGE` interaction.
- Dependencies: User memory helpers (`lock_user*`, `__put_user`, `__get_user`), signal core (`target_sigsp`, `target_save_altstack`, `target_restore_altstack`, `set_sigmask`, `force_sig`), trace hooks.
- Integration role: Connects guest signal ABI to host signal events; preserves/restores full CPU context and sigmask across handler execution.
- Risks: Struct layout/packing errors break ABI; bad user-memory access leads forced `SIGSEGV`; predicate packing (`p3_0`) must match kernel/userspace expectations.
- Study notes: Verify trampoline magic words are intentionally retained only for unwinder detection; validate register coverage vs Hexagon kernel sigcontext.

### `sources/virtualization-containers/qemu/linux-user/hexagon/sockbits.h`
- Purpose: Reuses generic socket bit definitions for Hexagon.
- Important symbols/config: Single include `../generic/sockbits.h`.
- Dependencies: Generic linux-user socket constants layer.
- Integration role: Declares no Hexagon-specific socket flag deviations.
- Risks: If real Hexagon UAPI diverges from generic definitions, socket option translation may be subtly wrong.
- Study notes: Cross-check against Hexagon kernel UAPI headers when diagnosing socket ABI issues.

### `sources/virtualization-containers/qemu/linux-user/hexagon/syscall.tbl`
- Purpose: Canonical syscall-number table used to generate Hexagon target syscall macros.
- Important symbols/config: Columns encode syscall number, ABI selector (`common`, `32`, `64`, `time32`, arch tags), syscall name, kernel entry/compat handlers.
- Dependencies: Parsed by `syscallhdr.sh` during Meson build.
- Integration role: Source-of-truth mapping for syscall dispatch constants in linux-user emulation.
- Risks: Table updates must stay synchronized with guest kernel ABI; mixed 32/64/time64 entries are high-risk for mismatch/regression.
- Study notes: Pay special attention to duplicate numbers by ABI and late-numbered modern syscalls (`io_uring`, `openat2`, `landlock`, futex variants, `mseal`).

### `sources/virtualization-containers/qemu/linux-user/hexagon/syscallhdr.sh`
- Purpose: Generates C header with `TARGET_NR_*` syscall defines from `syscall.tbl`.
- Important symbols/config: Args: `in out abis prefix offset`; ABI filter via regex; optional `offset` arithmetic; generated include guard from output filename.
- Dependencies: POSIX shell tools (`grep`, `sort`, `sed`, `tr`, `basename`).
- Integration role: Build-time transformer enabling architecture/ABI-specific syscall constant sets.
- Risks: Regex-based parsing is fragile to table formatting changes; shell word-splitting assumptions may break on unusual input.
- Study notes: Confirm which ABI expression is passed by Meson (`$3`) and whether sorting behavior affects intended syscall ordering for duplicates.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_cpu.h`
- Purpose: Hexagon-specific helpers for clone/TLS/SP interactions in linux-user core.
- Important symbols/config: `cpu_clone_regs_child()`, `cpu_clone_regs_parent()` (no-op), `cpu_set_tls()` writes `UGP`, `get_sp_from_cpustate()`.
- Dependencies: `CPUHexagonState`, register index macros.
- Integration role: Architecture hook points used by generic clone/thread/signal code.
- Risks: TLS register choice (`UGP`) and child return value semantics (`r0=0`) must exactly match Linux ABI expectations.
- Study notes: Verify `flags` intentionally unused and parent no-op aligns with generic post-clone path.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_elf.h`
- Purpose: Defines ELF class/machine constants for Hexagon target binaries.
- Important symbols/config: `ELF_CLASS ELFCLASS32`, `ELF_MACHINE EM_HEXAGON`.
- Dependencies: Generic ELF loader macros/types.
- Integration role: Ensures loader accepts/interprets Hexagon 32-bit ELF correctly.
- Risks: Hardcoded 32-bit assumption; any future 64-bit Hexagon variant would need separate target handling.
- Study notes: Confirm this header is only used in 32-bit Hexagon linux-user configuration.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_errno_defs.h`
- Purpose: Declares errno mapping policy for Hexagon as generic.
- Important symbols/config: Includes `../generic/target_errno_defs.h`.
- Dependencies: Generic errno translation layer.
- Integration role: Avoids per-arch errno table duplication.
- Risks: Hidden ABI drift if Hexagon errno assignments differ from generic Linux set.
- Study notes: Usually low churn; revisit only when syscall error translation anomalies appear.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_fcntl.h`
- Purpose: Uses generic fcntl/open flag definitions for Hexagon.
- Important symbols/config: Includes `../generic/fcntl.h`.
- Dependencies: Generic file-control constants.
- Integration role: Supplies target-side `O_*`, `F_*` constants for syscall translation.
- Risks: Divergent arch-specific flag bits would require override; currently assumes none.
- Study notes: Check against Hexagon UAPI if file locking/open flag bugs surface.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_mman.h`
- Purpose: Provides Hexagon virtual memory layout constants plus generic mmap/mprotect definitions.
- Important symbols/config: `TASK_UNMAPPED_BASE 0x40000000`, `ELF_ET_DYN_BASE 0x08000000`, then include generic `target_mman.h`.
- Dependencies: Linux memory layout conventions for Hexagon userspace.
- Integration role: Influences mmap base selection and dynamic loader placement behavior.
- Risks: Incorrect base constants can cause address-space collisions or ASLR/layout incompatibilities.
- Study notes: Comments cite kernel headers; validate against target kernel versions used by workloads.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_prctl.h`
- Purpose: Marker that no Hexagon-specific `prctl` additions are needed.
- Important symbols/config: Comment-only file.
- Dependencies: Generic prctl handling elsewhere.
- Integration role: Explicitly opts into generic behavior.
- Risks: Missing future arch-specific `prctl` options could go unsupported silently.
- Study notes: Keep an eye on new Hexagon-specific `prctl` constants upstream.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_proc.h`
- Purpose: Declares no target-specific `/proc` emulation requirements.
- Important symbols/config: Comment-only file.
- Dependencies: Generic linux-user `/proc` machinery.
- Integration role: Documents architectural neutrality for procfs-facing behavior.
- Risks: If Hexagon expects unique `/proc/cpuinfo` or aux data, generic output may be incomplete.
- Study notes: Check only when guest tooling relies on arch-unique procfs fields.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_resource.h`
- Purpose: Reuses generic resource-limit structures/constants.
- Important symbols/config: Includes `../generic/target_resource.h`.
- Dependencies: Generic RLIMIT/getrusage translation.
- Integration role: No Hexagon-specific overrides required.
- Risks: Low unless arch ABI for resource structs diverges.
- Study notes: Pair with syscall.tbl `getrlimit/setrlimit/prlimit64` entries when debugging.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_signal.h`
- Purpose: Wires in generic signal constants and declares sigtramp-page capability.
- Important symbols/config: `TARGET_ARCH_HAS_SIGTRAMP_PAGE 1`.
- Dependencies: `../generic/signal.h`, architecture signal trampoline setup in `signal.c`.
- Integration role: Enables linux-user to allocate/use arch sigtramp page path.
- Risks: Macro and runtime `setup_sigtramp()` behavior must stay aligned.
- Study notes: Important coupling point with `default_rt_sigreturn` assignment in signal setup.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_structs.h`
- Purpose: Uses generic target structure definitions.
- Important symbols/config: Includes `../generic/target_structs.h`.
- Dependencies: Generic ABI struct translation layer.
- Integration role: Indicates no Hexagon-only struct overrides in this area.
- Risks: Any unnoticed struct-layout divergence could impact ioctl/syscall marshalling.
- Study notes: Investigate only when structure-size/packing bugs are suspected.

### `sources/virtualization-containers/qemu/linux-user/hexagon/target_syscall.h`
- Purpose: Hexagon syscall-layer target metadata/constants.
- Important symbols/config: `UNAME_MACHINE "hexagon"`, `UNAME_MINIMUM_RELEASE "4.15.0"`, `MLOCKALL/MCL` flag constants.
- Dependencies: Generic syscall emulation code consumes these macros.
- Integration role: Shapes uname personality and memory-lock flag translation.
- Risks: Minimum release string can affect guest feature gating; constants must match guest ABI bit values.
- Study notes: Review alongside uname emulation and `mlockall` syscall implementation paths.

### `sources/virtualization-containers/qemu/linux-user/hexagon/termbits.h`
- Purpose: Reuses generic terminal I/O bit definitions.
- Important symbols/config: Includes `../generic/termbits.h`.
- Dependencies: Generic termios translation layer.
- Integration role: Provides target termios constants without Hexagon-specific deltas.
- Risks: If Hexagon termbits deviate, tty ioctl behavior may be wrong.
- Study notes: Cross-check only when terminal mode/ioctl mismatches are observed.

