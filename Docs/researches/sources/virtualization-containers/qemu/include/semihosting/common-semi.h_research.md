# Research: sources/virtualization-containers/qemu/include/semihosting/common-semi.h

Source group: `group-036453-efc88479de78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/semihosting/common-semi.h`

- **Purpose**: Declares the core cross-architecture semihosting entry/ABI helpers for “Angel-style” semihosting (Arm + RISC-V in comments).
- **Important symbols/config**:
  - `do_common_semihosting(CPUState *cs)`: main dispatcher entry.
  - Argument/return ABI helpers: `common_semi_arg`, `common_semi_set_ret`.
  - Capability/ABI shape probes: `is_64bit_semihosting`, `common_semi_sys_exit_is_extended`, `common_semi_has_synccache`.
  - Stack metadata: `common_semi_stack_bottom`.
- **Dependencies**: Relies on QEMU CPU core types (`CPUState`, `CPUArchState`) from other headers; this file itself is interface-only.
- **Integration role**: Central contract between target CPU semihost traps and shared semihosting syscall logic.
- **Risks**: ABI width mismatches (32/64-bit args/returns), incorrect extended-exit handling, and target-specific behavior hidden behind generic API.
- **Study notes**: Follow implementations of these helpers to map exact register conventions per target and error-return conventions.

## `sources/virtualization-containers/qemu/include/semihosting/console.h`

- **Purpose**: Declares semihosting debug-console I/O APIs, including blocking read semantics.
- **Important symbols/config**:
  - `qemu_semihosting_console_read`: may suspend CPU and re-execute instruction.
  - `qemu_semihosting_console_write`: best-effort write; short writes signal I/O issue.
  - Readiness controls: `qemu_semihosting_console_block_until_ready`, `qemu_semihosting_console_ready`.
- **Dependencies**: Uses `CPUState`; tied to QEMU chardev/event-loop behavior (not shown here).
- **Integration role**: Backend used by semihosting syscalls for stdin/stdout-style console channels.
- **Risks**: PC synchronization/re-execution requirements are strict; mishandling can cause repeated syscalls or guest state corruption.
- **Study notes**: Verify call sites update PC only after successful read as documented here.

## `sources/virtualization-containers/qemu/include/semihosting/guestfd.h`

- **Purpose**: Defines guest-visible FD abstraction used by semihosting to map guest FDs to multiple backing types.
- **Important symbols/config**:
  - `GuestFDType`: `Unused`, `Host`, `GDB`, `Static`, `Console`.
  - `GuestFD` union storage: host fd or static in-memory file (`data/len/off`).
  - Lifecycle/API: `alloc_guestfd`, `dealloc_guestfd`, `get_guestfd`, `associate_guestfd`, `staticfile_guestfd`.
- **Dependencies**: Uses standard integer/size types; implementation likely keeps a resizable table.
- **Integration role**: Decouples semihosting syscall layer from concrete I/O backend (host OS, gdb stub, synthetic static blobs, console).
- **Risks**: FD lifecycle bugs (use-after-free/recycled index), backend-type confusion, static buffer lifetime assumptions.
- **Study notes**: Inspect allocator table growth, thread-safety assumptions, and how `GuestFDGDB`/`GuestFDConsole` are initialized.

## `sources/virtualization-containers/qemu/include/semihosting/semihost.h`

- **Purpose**: Top-level semihosting feature/configuration interface exposed to core QEMU startup/runtime code.
- **Important symbols/config**:
  - Target routing enum: `SEMIHOSTING_TARGET_AUTO/NATIVE/GDB`.
  - Policy gates: `semihosting_enabled(bool is_user)`, `semihosting_arm_compatible`.
  - Argument plumbing: `semihosting_get_arg*`, `semihosting_get_cmdline`, fallback via `semihosting_arg_fallback`.
  - Init/config hooks: `qemu_semihosting_enable`, `qemu_semihosting_config_options`, `qemu_semihosting_chardev_init`, `qemu_semihosting_console_init`, `qemu_semihosting_guestfd_init`.
- **Dependencies**: Uses `Chardev` and semihosting-global state from QEMU core.
- **Integration role**: Bridge from machine/CLI configuration (`vl.c` hooks mentioned) into semihosting runtime behavior.
- **Risks**: Misconfiguration between AUTO/NATIVE/GDB paths, user-vs-privileged policy mistakes, argument fallback ambiguity.
- **Study notes**: Trace option parsing (`optstr`) and initialization order to confirm when console and guestfd subsystems become available.

## `sources/virtualization-containers/qemu/include/semihosting/syscalls.h`

- **Purpose**: Declares semihosting syscall operation functions (open/read/write/stat/etc.) with async completion callback model.
- **Important symbols/config**:
  - Core pattern: `CPUState *cs` + `gdb_syscall_complete_cb complete`.
  - Guest memory addressing: `vaddr` for pointers and buffers.
  - `*_gf` variants operate directly on resolved `GuestFD *` (`read_gf`, `write_gf`).
  - Multi-stage operation: `semihost_sys_flen` takes both `fstat_cb` and `flen_cb`.
  - Poll/event integration: `semihost_sys_poll_one(..., GIOCondition cond, int timeout)`.
- **Dependencies**:
  - `exec/vaddr.h`
  - `gdbstub/syscalls.h` (callback type and gdb syscall pathway)
  - Forward-declared `GuestFD`.
- **Integration role**: Shared syscall backend serving semihosting trap handlers and potentially gdb-mediated execution.
- **Risks**: Async callback ordering and guest memory pointer/length correctness; length semantics for strings vary (len may be 0 or include NUL).
- **Study notes**: Map each API to semihost opcodes and verify error-code translation between host errno/gdb responses/guest ABI.

## `sources/virtualization-containers/qemu/include/semihosting/uaccess.h`

- **Purpose**: System-emulation-only helpers/macros for reading/writing guest memory in semihosting paths.
- **Important symbols/config**:
  - Guard: `#ifdef CONFIG_USER_ONLY #error ...` (explicitly disallowed in user emulation).
  - Scalar access macros: `get_user_u64/u32/u8`, `put_user_u64/u32`, plus `*_ual` aliases.
  - Endianness handling via `cpu_internal_tswap{32,64}`.
  - Buffer/string lock APIs: `uaccess_lock_user`, `uaccess_lock_user_string`, `uaccess_unlock_user`, `uaccess_strlen_user`.
  - Convenience macros require in-scope `env`/`cs` (`lock_user`, `unlock_user`, `target_strlen`).
- **Dependencies**:
  - `exec/cpu-common.h`, `exec/tswap.h`, `exec/page-protection.h`, `exec/vaddr.h`.
  - Uses `cpu_memory_rw_debug(...)`.
- **Integration role**: Fundamental safety layer between semihost syscall handlers and guest virtual memory in softmmu/system mode.
- **Risks**: Macro context fragility (`env`/`cs` naming assumptions), partial-copy/error handling, potential misuse of debug memory API semantics.
- **Study notes**: Confirm caller-side locking/unlocking discipline and whether `copy` modes avoid stale host pointers across blocking paths.

