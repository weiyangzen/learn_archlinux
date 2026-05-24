# Research: sources/virtualization-containers/qemu/linux-user/signal-common.h

Source group: `group-036483-9897607bca43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-user/meson.build`
- **Purpose:** Defines the linux-user build unit in QEMU and conditionally assembles source files/features.
- **Important symbols/config:** `have_linux_user` gate, `linux_user_ss = ss.source_set()`, `common_user_inc`, conditional adds for `TARGET_HAS_BFLT`, `TARGET_I386`, `CONFIG_ARM_COMPATIBLE_SEMIHOSTING`, `get_option('plugins')`.
- **Dependencies:** Pulls in `rt`, `libdw`; uses Meson `generator()` with native `gen-vdso` tool; includes many arch subdirs.
- **Integration role:** Final inclusion via `specific_ss.add_all(when: 'CONFIG_LINUX_USER', if_true: linux_user_ss)` makes this the top-level aggregator for linux-user sources.
- **Risks:** Feature gating errors can silently drop architecture support or plugin hooks; generator/toolchain issues can break VDSO-related generated sources.
- **Study notes:** Arch-specific syscall/vdso generation logic lives in the subdirs listed here; this file is the entry map for linux-user code ownership.

### `sources/virtualization-containers/qemu/linux-user/mmap.c`
- **Purpose:** Core guest memory mapping layer for linux-user, translating guest mmap/mprotect/munmap/mremap/shm/madvise semantics onto host mappings.
- **Important symbols/config:** `mmap_lock()`/`mmap_unlock()` (recursive per-thread lock count), `reserved_va`, `task_unmapped_base`, `mmap_next_start`, `validate_prot_to_pageflags()`, `target_to_host_prot()`, `mmap_h_eq_g`/`mmap_h_lt_g`/`mmap_h_gt_g`.
- **Dependencies:** Page metadata APIs (`page_set_flags`, `page_get_flags`, `page_check_range*`), address translation (`g2h_untagged`, `h2g`), interval tree for shm tracking, host syscalls (`mmap`, `mprotect`, `mremap`, `shmat`, `madvise`), tracing/logging.
- **Integration role:** Central path used by syscall emulation (`mmap`, `munmap`, `mremap`, `mprotect`, `shmat/shmdt`), and updates page flags that TCG/signal/permission logic depend on.
- **Risks:** Host-vs-target page-size mismatch paths are complex and fragile; partial-page/file-end handling can diverge from kernel behavior; known FIXME around SIGBUS-safe fragment handling; some `madvise` semantics are intentionally imperfect.
- **Study notes:** Read in order: lock model -> prot validation -> `target_mmap__locked` dispatch by page-size relation -> shm attach/detach paths; this file is key for correctness bugs that appear as random SIGSEGV/SIGBUS.

### `sources/virtualization-containers/qemu/linux-user/plugin-api.c`
- **Purpose:** linux-user-specific plugin API glue.
- **Important symbols/config:** Includes `common-user/plugin-api.c.inc`; compiled only when Meson `plugins` option is enabled.
- **Dependencies:** `qemu.h`, `loader.h`, shared plugin API include file.
- **Integration role:** Provides linux-user mode entry points expected by QEMU plugin infrastructure.
- **Risks:** Very thin wrapper; breakage usually comes from interface drift in included shared API or build gating.
- **Study notes:** Real behavior is mostly in `plugins/api-user` and included `.inc`, not in this wrapper.

### `sources/virtualization-containers/qemu/linux-user/qemu.h`
- **Purpose:** Primary internal header for linux-user runtime state, guest-memory helpers, and syscall/signal-facing data structures.
- **Important symbols/config:** `struct image_info`, `struct TaskState`, `SIGSET_T_SIZE`, uaccess macros (`get_user`, `put_user`, `lock_user*`), `access_ok*`, target-conditional fields (ARM/RISCV/i386/AArch64/MIPS/etc.).
- **Dependencies:** CPU/TCG headers, target syscall defs, guest-host translation, page protection APIs.
- **Integration role:** Shared contract across loader, syscall, signal, mmap, and tracing code; most linux-user C files include this for task/process state.
- **Risks:** Macro-heavy user access code is easy to misuse (size/type/endianness/locking mistakes); architecture conditionals can cause subtle ABI differences.
- **Study notes:** For debugging user-memory faults, start with `lock_user`/`access_ok`/`get_user` paths and `TaskState.signal_*` fields.

### `sources/virtualization-containers/qemu/linux-user/semihost.c`
- **Purpose:** Implements ARM-compatible semihosting console I/O for linux-user (notably ARM and RISC-V usage).
- **Important symbols/config:** `qemu_semihosting_console_read`, `qemu_semihosting_console_write`; termios canonical/echo toggling.
- **Dependencies:** `semihosting/console.h`, `qemu.h`, `user-internals.h`, host `termios`.
- **Integration role:** Backend for semihosting console ops in linux-user execution mode.
- **Risks:** Temporary terminal mode changes can behave poorly if interrupted/crashed mid-call; intentionally slow path.
- **Study notes:** Behavior is explicitly blocking and latency-tolerant; correctness/UX favored over performance.

### `sources/virtualization-containers/qemu/linux-user/signal-common.h`
- **Purpose:** Shared declarations/utilities for linux-user signal emulation across architecture-specific signal code.
- **Important symbols/config:** VDSO/sigtramp globals, `is_vdso_sigreturn`, signal mask conversion APIs, `block_signals`, `process_sigsuspend_mask`, `finish_sigsuspend_mask`, `MAKE_SIGNAL_LIST`.
- **Dependencies:** `special-errno.h`, target signal types and task state access from broader linux-user headers.
- **Integration role:** Common interface boundary between generic signal engine and arch-specific frame setup/return handlers.
- **Risks:** Signal table/list mismatches or incorrect mask conversions can cause lost signals/restart loops.
- **Study notes:** The comments around `block_signals` and sigsuspend flow are essential for understanding race-avoidance design.

### `sources/virtualization-containers/qemu/linux-user/signal.c`
- **Purpose:** Full linux-user signal emulation engine: host↔target mapping, delivery queueing, altstack, handlers, and fatal/core-dump behavior.
- **Important symbols/config:** `sigact_table`, `host_to_target_signal_table`, `target_to_host_signal_table`, `host_interrupt_signal`, `queue_signal`, `process_pending_signals`, `do_sigaction`, `do_sigaltstack`, `host_signal_handler`.
- **Dependencies:** Host sigaction/ucontext APIs, TCG CPU loop exits, page protection helpers, gdbstub integration, strace signal logging, safe-syscall helpers.
- **Integration role:** Mediates async/sync signal flow between host kernel and emulated task state; tightly coupled with execution loop and memory fault handling.
- **Risks:** Extremely race-sensitive; special SIGSEGV/SIGBUS handling must distinguish host bug vs guest fault; RT signal remapping and SIGABRT remap logic are fragile if host RT space is tight.
- **Study notes:** Follow flow as: init tables -> host handler -> queue/pending bits -> `process_pending_signals` -> frame setup; this path explains many hard-to-reproduce crashes.

### `sources/virtualization-containers/qemu/linux-user/socket.h`
- **Purpose:** Defines default target socket type constants/flags when arch does not override them.
- **Important symbols/config:** `enum sock_type` (`TARGET_SOCK_*`), `TARGET_SOCK_TYPE_MASK`, `TARGET_SOCK_CLOEXEC`, `TARGET_SOCK_NONBLOCK`.
- **Dependencies:** `sockbits.h` and target open-flag definitions.
- **Integration role:** Used by syscall translation/strace/socket emulation to decode and forward socket types consistently.
- **Risks:** Constant mismatch with target ABI causes incorrect socket behavior/decoding.
- **Study notes:** Small but foundational ABI mapping header; check here first when socket type decoding looks wrong.

### `sources/virtualization-containers/qemu/linux-user/strace.c`
- **Purpose:** Built-in syscall/signal tracer for linux-user (`-strace` style output), including argument and return-value pretty printers.
- **Important symbols/config:** `struct syscallname`, `scnames[]` from `strace.list`, `print_syscall`, `print_syscall_ret`, `print_taken_signal`, large sets of `flags`/`enums` tables and syscall-specific `print_*` helpers.
- **Dependencies:** `qemu_log` subsystem, guest memory access helpers (`lock_user`, `get_user`), signal constants from `signal-common.h`, ioctl thunk metadata, target ABI constants from many headers.
- **Integration role:** Observability/debug layer around syscall emulation; decodes target ABI values into readable logs without changing syscall behavior.
- **Risks:** Easy for decoders to drift from evolving kernel/target constants; partial decoding or wrong endian handling can mislead debugging; heavy tracing impacts performance.
- **Study notes:** Extend by adding/adjusting per-syscall printers and tables, then wiring entries in `strace.list`; keep conversions (`tswap*`, target flags) strict.

### `sources/virtualization-containers/qemu/linux-user/strace.h`
- **Purpose:** Public interface for linux-user builtin strace functions.
- **Important symbols/config:** `print_syscall`, `print_syscall_ret`, `print_taken_signal`.
- **Dependencies:** Uses linux-user types (`CPUArchState`, `abi_long`, `target_siginfo_t`) via includers.
- **Integration role:** Header contract used by syscall/signal paths that emit trace lines.
- **Risks:** Minimal; interface changes require coordinated updates in all callers.
- **Study notes:** Keep signatures aligned with `strace.c`; signal tracing contract documents expected output shape.

