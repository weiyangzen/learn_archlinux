# Research: sources/base-system/e2fsprogs/e2fsck/sigcatcher.c

Source group: `group-001512-3bd5d0f4c26b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/e2fsck/sigcatcher.c`
- **Purpose:** Installs fatal-signal handlers that print decoded signal context (signal name, `si_code`, fault address) and optionally a backtrace, then exits with `FSCK_ERROR`.
- **Important symbols/config:** `sig_table` and per-signal `*_code_table` maps; `lookup_table()`/`lookup_table_fallback()`; `die_signal_handler()`; `sigcatcher_setup()` registering `SIGFPE/SIGILL/SIGBUS/SIGSEGV/SIGABRT`; backtrace gated by `HAVE_BACKTRACE` and `!DISABLE_BACKTRACE`.
- **Dependencies:** POSIX signals (`sigaction`, `siginfo_t`), optional `execinfo.h` backtrace APIs, `e2fsck.h` constants/macros.
- **Integration role:** Called very early in `unix.c:main()` to improve crash diagnostics during fsck passes.
- **Risks:** Handler uses non-async-signal-safe functions (`fprintf`, `snprintf`, `backtrace*`, `exit`), so diagnostics can deadlock or be incomplete in some crash states.
- **Study notes:** DEBUG-only test harness at bottom is useful for reproducing handler behavior; two code tables (`TRAP_*`, `POLL_*`) are present but intentionally disabled.

## `sources/base-system/e2fsprogs/e2fsck/super.c`
- **Purpose:** Core superblock/group-descriptor validation and repair logic, plus orphan inode/orphan file cleanup and resize-inode consistency checks.
- **Important symbols/config:** `check_super_value()`/`check_super_value64()` for bounded/power-of-two validation; orphan cleanup pipeline (`release_inode_block*`, `release_orphan_inode*`, `process_orphan_file`, `check_init_orphan_file`); `check_resize_inode()`; `check_super_block()` main stage-0 verifier; `check_backup_super_block()` consistency gate for writing backup superblocks.
- **Dependencies:** Heavy libext2fs usage (inode/block iterators, feature flags, checksum helpers), quota subsystem (`quota_*`), problem engine (`fix_problem`, `PR_*` codes), optional UUID support.
- **Integration role:** Invoked from `unix.c` before main pass execution; prepares/repairs fundamental metadata and can set abort/invalid flags that control later phases.
- **Risks:** High complexity and many feature interactions (metadata checksum, 64-bit/extents, orphan file, resize inode); wrong auto-fix acceptance can alter on-disk metadata aggressively; error-path branching (`goto`-heavy) is subtle.
- **Study notes:** Best read as subsystems: (1) scalar superblock sanity, (2) per-group descriptor checks, (3) orphan list/file processing, (4) feature-compat reconciliation.

## `sources/base-system/e2fsprogs/e2fsck/unix.c`
- **Purpose:** Unix front-end and orchestration for `e2fsck`: CLI parsing, policy decisions, FS open/reopen flow, journal/MMP handling, pass execution, and final writeout/exit status.
- **Important symbols/config:** `PRS()` option/config parser; `parse_extended_opts()` (`-E` options); `check_mount()`/`check_if_skip()` policy gates; progress UI (`e2fsck_simple_progress`, `e2fsck_update_progress`, `SIGUSR1/SIGUSR2`); `try_open_fs()`; `e2fsck_check_mmp()`; `e2fsck_setup_tdb()` undo support; `main()` restart state machine.
- **Dependencies:** libext2fs/e2p/com_err/profile/blkid/journal/quota/undo I/O; POSIX signals, tty/ioctl, filesystem probes.
- **Integration role:** Central coordinator that calls `sigcatcher_setup`, `check_super_block`, `check_resize_inode`, `e2fsck_run`, orphan/quota post-processing, bitmap/superblock flush, and stats reporting.
- **Risks:** Very large control-flow surface with restart loops and many mode combinations (`-n/-y/-p`, read-only, mounted/busy, journal recovery); global context + signal interaction can make state transitions fragile.
- **Study notes:** Track execution as phases (parse → open/recover → pre-checks/skip decision → run passes → post-fixes → flush/exit) to reduce cognitive load.

## `sources/base-system/e2fsprogs/e2fsck/util.c`
- **Purpose:** Shared utility layer for fatal exits, logging, prompts, bitmap IO wrappers, inode IO wrappers, backup superblock probing, MMP diagnostics, and resource tracking.
- **Important symbols/config:** `fatal_error()` exit semantics; `ask()`/`ask_yn()` interaction logic (including yes-to-all escalation); `e2fsck_read_bitmaps()`/`e2fsck_write_bitmaps()`; `get_backup_sb()` backup superblock search; `write_all()` robust FD writes; `e2fsck_set_bitmap_type()` profile-driven bitmap backend selection.
- **Dependencies:** libext2fs core APIs, profile settings, termios/conio input paths, Linux proc/module inspection helpers, optional resource/malloc instrumentation.
- **Integration role:** Called throughout other files to standardize IO, user interaction, error handling, and low-level metadata access patterns.
- **Risks:** `fatal_error()` may `longjmp` or `exit` depending on flags (non-local control flow); interactive input path depends on global context and raw terminal mode; backup superblock scan heuristics may miss edge layouts.
- **Study notes:** This file defines many invariants for the whole checker (how errors abort, how prompts resolve, how bitmaps are retried), so understanding it helps interpret behavior elsewhere.

