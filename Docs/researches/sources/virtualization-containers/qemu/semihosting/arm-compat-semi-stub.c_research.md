# Research: sources/virtualization-containers/qemu/semihosting/arm-compat-semi-stub.c

Source group: `group-036645-6300c501bf0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/semihosting/Kconfig`
- **Purpose:** Defines build-time feature gates for semihosting support in this subtree.
- **Important symbols/config:** `SEMIHOSTING` (bool, depends on `TCG`), `ARM_COMPATIBLE_SEMIHOSTING` (bool, selects `SEMIHOSTING`).
- **Dependencies:** Tied to QEMU Kconfig + TCG-only execution path.
- **Integration role:** Controls whether semihosting objects are compiled and whether ARM-compatible syscall ABI handlers are enabled.
- **Risks:** If `ARM_COMPATIBLE_SEMIHOSTING` is enabled unexpectedly, guest ABI behavior changes (Arm/RISC-V “Angel”-style semantics become active).
- **Study notes:** Check this first when semihosting code appears “missing” at link/runtime.

### FILE: `sources/virtualization-containers/qemu/semihosting/arm-compat-semi-stub.c`
- **Purpose:** Stub implementation for non-ARM-compatible builds.
- **Important symbols/config:** `semihosting_arm_compatible()` returns `false`; `semihosting_arm_compatible_init()` aborts via `g_assert_not_reached()`.
- **Dependencies:** `semihosting/semihost.h`, GLib assertions.
- **Integration role:** Lets common code link regardless of config; prevents accidental runtime use when feature is off.
- **Risks:** Any call into `*_init()` in this configuration is a hard bug and abort.
- **Study notes:** Useful for tracing config mismatch crashes.

### FILE: `sources/virtualization-containers/qemu/semihosting/arm-compat-semi.c`
- **Purpose:** Core Arm-compatible semihosting dispatcher and ABI adapter (also used for RISC-V semihosting flavor).
- **Important symbols/config:** `TARGET_SYS_*` opcodes; `do_common_semihosting`; callbacks like `common_semi_cb`, `common_semi_rw_cb`; feature-file constants `:semihosting-features`; `SH_EXT_EXIT_EXTENDED`, `SH_EXT_STDOUT_STDERR`.
- **Dependencies:** `common-semi`, `syscalls`, `guestfd`, console layer, gdbstub syscalls, target memory access helpers; system-mode RAM/ROM layout helpers.
- **Integration role:** Translates guest SWI semihost calls into backend operations (host/gdb/console/static file), shapes return conventions, errno propagation, and exit semantics.
- **Risks:** Memory access fault paths (`GET_ARG`/`SET_ARG`) are subtle; global errno in system mode is non-thread-safe by design; known FIXME for `SYS_WRITEC` endianness; unsupported SWI aborts process.
- **Study notes:** Start with `switch (nr)` in `do_common_semihosting`; track how callbacks normalize return values vs errno.

### FILE: `sources/virtualization-containers/qemu/semihosting/config.c`
- **Purpose:** Parses and stores semihosting runtime configuration for system emulation.
- **Important symbols/config:** `qemu_semihosting_config_opts`; `SemihostingConfig`; options `enable`, `userspace`, `target`, `chardev`, repeated `arg`.
- **Dependencies:** QEMU opts/config APIs, error reporting, chardev lookup, `semihost.h`.
- **Integration role:** Central source of `semihosting_enabled()`, target selection (`native/gdb/auto`), argv/cmdline export, deferred chardev wiring.
- **Risks:** `semihosting_arg_fallback()` tokenizes by spaces only (no shell quoting semantics); bad `chardev` causes fatal exit; invalid `target` returns config error.
- **Study notes:** Distinguish compile-time stubs vs this real config path when debugging CLI behavior.

### FILE: `sources/virtualization-containers/qemu/semihosting/console.c`
- **Purpose:** Implements semihosting console I/O abstraction with optional chardev backend.
- **Important symbols/config:** `SemihostingConsole` state; FIFO (`FIFO_SIZE=1024`); blocking read via halted CPU wakeup list.
- **Dependencies:** chardev frontend APIs, BQL assumptions, CPU halt/kick path, FIFO utility.
- **Integration role:** Backend for `GuestFDConsole` in semihosting syscalls; supports polling/block-until-input semantics for guest reads.
- **Risks:** Must run under BQL; blocking path manipulates CPU halt state directly; no chardev falls back to `stderr` write behavior.
- **Study notes:** Read with `syscalls.c` console handlers to understand end-to-end read/write semantics.

### FILE: `sources/virtualization-containers/qemu/semihosting/guestfd.c`
- **Purpose:** Manages guest-visible FD namespace and maps to backend FD types.
- **Important symbols/config:** `guestfd_array` (`GArray`), `alloc_guestfd`, `associate_guestfd`, `staticfile_guestfd`, `get_guestfd`, `dealloc_guestfd`.
- **Dependencies:** GLib arrays, gdb syscall mode selector, ARM-compatible init hook.
- **Integration role:** Central indirection layer used by all semihosting file/syscall operations.
- **Risks:** Pointer invalidation after realloc (`alloc/dealloc`); simple allocator may grow indefinitely in pathological guest usage.
- **Study notes:** Key type split: `GuestFDGDB`, `GuestFDHost`, `GuestFDConsole`, `GuestFDStatic`, `GuestFDUnused`.

### FILE: `sources/virtualization-containers/qemu/semihosting/meson.build`
- **Purpose:** Build wiring for semihosting sources across user/system/stub targets.
- **Important symbols/config:** `CONFIG_SEMIHOSTING`, `CONFIG_ARM_COMPATIBLE_SEMIHOSTING`, `CONFIG_USER_ONLY`; `user_ss/system_ss/stub_ss/specific_ss`.
- **Dependencies:** Meson feature conditions and QEMU subsystem source sets.
- **Integration role:** Selects real implementations vs stubs per target/config matrix.
- **Risks:** Wrong condition combination can silently select stubs, causing “feature exists but no-op” behavior.
- **Study notes:** This file is the quickest way to verify which C units should exist in a given build.

### FILE: `sources/virtualization-containers/qemu/semihosting/stubs-all.c`
- **Purpose:** Global fallback stubs when semihosting is not compiled in.
- **Important symbols/config:** `semihosting_enabled()` always `false`; `semihosting_get_target()` returns `AUTO`.
- **Dependencies:** Minimal `semihost.h`.
- **Integration role:** Provides link-safe defaults for non-semihosting targets.
- **Risks:** Can mask missing feature enablement if caller only checks target, not enabled flag.
- **Study notes:** Pair with `meson.build` to confirm when this object is selected.

### FILE: `sources/virtualization-containers/qemu/semihosting/stubs-system.c`
- **Purpose:** System-emulation-specific no-op semihosting configuration API.
- **Important symbols/config:** Empty `qemu_semihosting_config_opts`; all config/query helpers return inert defaults.
- **Dependencies:** option/error headers and `semihost.h`.
- **Integration role:** Satisfies system-side symbols when semihosting support is absent.
- **Risks:** `qemu_semihosting_config_options()` always fails; callers must handle this path cleanly.
- **Study notes:** Good reference for expected API surface of real `config.c`.

### FILE: `sources/virtualization-containers/qemu/semihosting/syscalls.c`
- **Purpose:** Implements semihosting syscall backend adapters for GDB remote, native host, static feature file, and semihosting console.
- **Important symbols/config:** Input validators (`validate_strlen`, `validate_lock_user_string`), per-backend ops (`gdb_*`, `host_*`, `staticfile_*`, `console_*`), exported `semihost_sys_*` entry points.
- **Dependencies:** gdbstub syscall protocol, guestfd mapping, console API, target memory lock/unlock helpers.
- **Integration role:** Execution core used by `arm-compat-semi.c` and other semihost frontends to perform actual I/O and metadata syscalls.
- **Risks:** Endianness compatibility hacks for `gdb_stat`/`timeval`; some operations rely on host behavior (`system`, file perms); `console_poll_one` timeout support is partial; global callback `gdb_open_complete` is stateful.
- **Study notes:** Follow exported `semihost_sys_*` first, then dive into backend-specific helpers selected by `use_gdb_syscalls()` and `GuestFD.type`.

### FILE: `sources/virtualization-containers/qemu/semihosting/uaccess.c`
- **Purpose:** System-mode target-memory access helpers for semihosting.
- **Important symbols/config:** `uaccess_lock_user`, `uaccess_strlen_user`, `uaccess_lock_user_string`, `uaccess_unlock_user`.
- **Dependencies:** TCG MMU probing, debug memory read/write path, page/TLB flags.
- **Integration role:** Supplies `lock_user`-style behavior where linux-user helpers are unavailable.
- **Risks:** Uses debug memory access path (performance and semantics differ from normal execution); failures surface as generic `EFAULT` upstream.
- **Study notes:** `uaccess_strlen_user` page-walk logic is key for robust string validation across mapped/MMIO pages.

### FILE: `sources/virtualization-containers/qemu/semihosting/user.c`
- **Purpose:** User-mode semihosting defaults.
- **Important symbols/config:** `semihosting_enabled(is_user)` asserts user context and returns `true`; target defaults to `AUTO`.
- **Dependencies:** `semihost.h`.
- **Integration role:** Ensures semihosting is effectively always on in linux-user targets (matching file comments in config module).
- **Risks:** Assertion assumes callers pass correct `is_user` context.
- **Study notes:** Contrast with `stubs-all.c` and system `config.c` to understand mode-specific policy differences.

