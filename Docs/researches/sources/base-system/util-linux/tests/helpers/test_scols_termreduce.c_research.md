# Research: sources/base-system/util-linux/tests/helpers/test_scols_termreduce.c

Source group: `group-009391-1bd8378ee5bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/helpers/Makemodule.am`
- **Purpose:** Automake fragment that registers helper test binaries under `check_PROGRAMS`.
- **Important symbols/config:** Conditional gates `!OSS_FUZZ`, `LINUX`, `HAVE_CAP_NG`; per-target `_SOURCES` and `_LDADD`.
- **Dependencies:** Links against util-linux internal libs (`libcommon.la`, `libsmartcols.la`) and feature libs (`$(MQ_LIBS)`, `$(CAP_NG_LIBS)`, `$(PTHREAD_LIBS)`).
- **Integration role:** Central wiring point that decides which helper tools are built on a given platform/configure result.
- **Risks:** Feature-gated helpers silently absent if configure macros are off, which can reduce test coverage unexpectedly.
- **Study notes:** Start here when a helper test “doesn’t exist” in CI artifacts.

### `sources/base-system/util-linux/tests/helpers/test_byteswap.c`
- **Purpose:** Validates `swab16/32/64` byte-swap behavior using fixed input/output pairs.
- **Important symbols/config:** `ary16/ary32/ary64` pair tables; terminator `0x0000...`; `errors` return code.
- **Dependencies:** `bitops.h` for `swab*` macros/functions; standard C I/O.
- **Integration role:** Sanity helper for low-level endian/bitops routines used across util-linux.
- **Risks:** Sentinel value `0` cannot be used as a normal test vector endpoint; output formatting for 32-bit error lines uses `%04` width (cosmetic inconsistency).
- **Study notes:** Good minimal repro target when porting to new architectures/toolchains.

### `sources/base-system/util-linux/tests/helpers/test_cap.c`
- **Purpose:** Checks whether current process has a named Linux capability in effective set.
- **Important symbols/config:** `capng_name_to_capability`, `capng_get_caps_process`, `capng_have_capability(CAPNG_EFFECTIVE, cap)`.
- **Dependencies:** `libcap-ng` (`<cap-ng.h>`), built only under `HAVE_CAP_NG`.
- **Integration role:** Helper used by tests that need capability-aware branching.
- **Risks:** Strict argument contract (`argc == 2`), no usage text; depends on runtime privilege model and ambient caps.
- **Study notes:** Exit code is the API: success means capability present.

### `sources/base-system/util-linux/tests/helpers/test_child_create.c`
- **Purpose:** Spawns one child after optional delay, sets child `PDEATHSIG`, waits for exit.
- **Important symbols/config:** `--delay`, optional `<sleep time>`, defaults `1s/2s`; `prctl(PR_SET_PDEATHSIG, SIGTERM)`.
- **Dependencies:** util-linux `strutils.h` (`strtou16_or_err`), POSIX process APIs.
- **Integration role:** Process-lifecycle helper for tests around child creation and parent/child behavior.
- **Risks:** Linux-specific `prctl`; race-sensitive timing in slow CI; `waitpid` tolerates `ECHILD` which may mask unexpected reaping by external actor.
- **Study notes:** Prints parent/child PIDs for orchestration scripts.

### `sources/base-system/util-linux/tests/helpers/test_enosys.c`
- **Purpose:** Exercises syscall/library paths to observe behavior (especially `ENOSYS` vs other errors).
- **Important symbols/config:** Modes: `fallocate`, `exec`, `ioctl`; uses `errx(EXIT_SUCCESS, ...)` for report-style exits.
- **Dependencies:** libc syscall wrappers, `ioctl`, `execve`.
- **Integration role:** Capability/feature-probing helper used by higher-level tests.
- **Risks:** Non-intuitive success path via `errx(EXIT_SUCCESS, ...)`; `exec` mode replaces process image and only fails path is reported.
- **Study notes:** Output includes both return value and decoded `errno` string for assertions.

### `sources/base-system/util-linux/tests/helpers/test_kill_pidfdino.c`
- **Purpose:** Opens a `pidfd` for a PID and prints its inode number.
- **Important symbols/config:** `strtopid_or_err`, `pidfd_open`, `fstat(...).st_ino`, `err_nosys`.
- **Dependencies:** util-linux helpers (`c.h`, `strutils.h`, `pidfd-utils.h`, `exitcodes.h`).
- **Integration role:** Lets tests correlate pidfds via inode identity (useful for kill/pidfd behavior checks).
- **Risks:** Requires kernel support for `pidfd_open`; target process may exit before open.
- **Study notes:** Single numeric stdout line is the machine-consumable result.

### `sources/base-system/util-linux/tests/helpers/test_mbsencode.c`
- **Purpose:** Encodes argv strings with util-linux multibyte-safe encoders and prints display width.
- **Important symbols/config:** `--safe` vs `--invalid`; `setlocale(LC_ALL, "")`; output format `<width> <encoded>`.
- **Dependencies:** `mbsalign.h` (`mbs_safe_encode`, `mbs_invalid_encode`), locale subsystem.
- **Integration role:** Helper for locale/encoding-related CLI output tests.
- **Risks:** Results vary with locale environment; no output for zero payload args.
- **Study notes:** Use stable locale in test harness for deterministic expectations.

### `sources/base-system/util-linux/tests/helpers/test_md5.c`
- **Purpose:** Reads stdin, computes MD5 digest, prints hex.
- **Important symbols/config:** `UL_MD5Context`, `ul_MD5Init/Update/Final`; reopens stdin to `/dev/null` before finalization.
- **Dependencies:** util-linux MD5 implementation (`md5.h`, linked `lib/md5.c` in build file).
- **Integration role:** Hash verification helper for fixture streams.
- **Risks:** `freopen("/dev/null")` is unusual but intentional for post-read stdin state; MD5 is legacy/weak cryptographically (fine for test utility).
- **Study notes:** Behavior mirrors classic checksum helpers: one digest line, newline-terminated.

### `sources/base-system/util-linux/tests/helpers/test_mkfds.c`
- **Purpose:** Large descriptor-factory harness that creates many FD types, optionally reports metadata, then waits.
- **Important symbols/config:** Core structs `factory`, `parameter`, `ptype_class`, `fdesc`; registry `factories[]`; multiplexers (`pselect`, `select`, `poll`, `ppoll`); CLI options `-l/-I/-O/-a/-w/-c/-X`.
- **Dependencies:** Heavy Linux syscall surface (pidfd, netns, signalfd, timerfd, BPF, tun, mqueue, epoll, raw sockets, namespaces, netlink) plus util-linux infra (`c.h`, `xalloc.h`, `pidfd-utils.h`, etc.).
- **Integration role:** Foundational helper for many util-linux tests that need controlled live descriptors of specific kernel object classes.
- **Risks:** High environment sensitivity (kernel config, privileges, namespaces, available devices/modules). Root-only factories enforce `getuid()==0`. Several code paths are complex and typo-prone; e.g. in `make_unix_stream_core`, `ibacklog` is initialized from `path` arg (`ARG_INTEGER(path)`) rather than `backlog`, which appears to be a defect. Also some index arithmetic in `make_some_pipes` looks suspicious and merits targeted validation.
- **Study notes:** Treat this as a mini framework: first list factories (`-l`), inspect params (`-I factory`), inspect extra outputs (`-O factory`), then run one factory in isolation.

### `sources/base-system/util-linux/tests/helpers/test_mkfds.h`
- **Purpose:** Shared declarations/macros for `test_mkfds` multiplexing and FD descriptor model.
- **Important symbols/config:** `enum multiplexing_mode`, `struct fdesc`, macro `DEFUN_WAIT_EVENT_POLL(...)`, optional `wait_event_ppoll` prototype.
- **Dependencies:** Kernel syscall numbers (`<asm/unistd.h>`), poll/event types.
- **Integration role:** Enables generating poll/ppoll wait helpers consistently across translation units.
- **Risks:** Macro-generated code can hide subtle API mismatches; requires callers to provide `xcalloc`, `errno`, `err`.
- **Study notes:** Understand this macro before editing wait-path behavior in `test_mkfds.c`.

### `sources/base-system/util-linux/tests/helpers/test_mkfds_ppoll.c`
- **Purpose:** Implements direct `ppoll(2)` multiplexer variant without glibc wrapper type translation.
- **Important symbols/config:** Rationale comment about glibc `sigset_t` vs kernel expectations; uses `<linux/poll.h>` and `<asm/signal.h>`; defines local `xcalloc`.
- **Dependencies:** Direct `syscall(__NR_ppoll, ...)`.
- **Integration role:** Complements `test_mkfds` to validate raw syscall polling semantics.
- **Risks:** Arch/header compatibility sensitive; only built when `HAVE_SIGSET_T` and `__NR_ppoll`.
- **Study notes:** This file exists specifically to avoid mixed glibc/kernel poll header conflicts.

### `sources/base-system/util-linux/tests/helpers/test_open_twice.c`
- **Purpose:** Opens same path twice with interactive pauses between opens.
- **Important symbols/config:** Prints `PID FD0`, waits on `getchar()`, then prints `FD1`, waits again.
- **Dependencies:** Basic POSIX file APIs.
- **Integration role:** Test orchestrator can mutate filesystem/mount state between first and second open.
- **Risks:** Interactive blocking requires harness-driven stdin; behavior intentionally timing-dependent.
- **Study notes:** Useful for mount namespace and pathname-rebinding experiments.

### `sources/base-system/util-linux/tests/helpers/test_pathnames.c`
- **Purpose:** Prints compile-time `_PATH_*` constants from `pathnames.h`.
- **Important symbols/config:** `paths[]` table with `DEF_HLPPATH`; supports listing all or querying one symbol.
- **Dependencies:** util-linux `pathnames.h`.
- **Integration role:** Validates/install-checks path macro values across platforms/distros.
- **Risks:** Only reflects compile-time constants, not runtime filesystem reality.
- **Study notes:** `-h/--help` prints valid keys for selective lookup.

### `sources/base-system/util-linux/tests/helpers/test_scols_termreduce.c`
- **Purpose:** Regression helper ensuring `scols_table_reduce_termwidth()` is not cumulatively applied across repeated prints.
- **Important symbols/config:** Fixed width `40`, reduce `4`, prints table 3 times; `SCOLS_FL_TRUNC`.
- **Dependencies:** `libsmartcols` APIs.
- **Integration role:** Guards against stateful width-shrinking bug in repeated render calls.
- **Risks:** Assumes deterministic formatter behavior under forced terminal mode.
- **Study notes:** Expected outputs across iterations must be byte-identical.

### `sources/base-system/util-linux/tests/helpers/test_sha1.c`
- **Purpose:** Reads stdin, computes SHA1 digest, prints hex.
- **Important symbols/config:** `UL_SHA1_CTX`, `ul_SHA1Init/Update/Final`; same stdin-to-`/dev/null` pattern as MD5 helper.
- **Dependencies:** util-linux SHA1 implementation (`sha1.h`, linked `lib/sha1.c`).
- **Integration role:** Hashing helper for test vectors and stream handling.
- **Risks:** SHA1 is weak cryptographically but acceptable for non-security test assertions.
- **Study notes:** Output contract is one lowercase hex line.

### `sources/base-system/util-linux/tests/helpers/test_sigreceive.c`
- **Purpose:** Waits for signals and exits with signal number or queued payload.
- **Important symbols/config:** Optional `--setuid`; SA_SIGINFO handler `exiter`; installs many signal handlers; readiness convention uses `SIGHUP` installed last.
- **Dependencies:** util-linux `pwdutils.h` (`ul_getuserpw_str`), signal APIs, `setuid`.
- **Integration role:** Signal-delivery test endpoint for scripts validating kill/sigqueue semantics and privilege changes.
- **Risks:** Uses `select(0, ...)` with `FD_SET(STDIN_FILENO)` (nonstandard/quirky, mostly timeout-based). Runtime sensitive to UID switching permissions.
- **Study notes:** Exit code can come from `sigqueue` payload (`sival_int`) when nonzero.

### `sources/base-system/util-linux/tests/helpers/test_sigstate.c`
- **Purpose:** Establishes specific signal mask/ignore/handler state, then reports PID and waits for `SIGUSR1`/`SIGILL`.
- **Important symbols/config:** Blocks several signals via `sigprocmask`; sets ignores/defaults; handler writes `USR1\n` and reads stdin ack.
- **Dependencies:** util-linux `c.h`, POSIX signal and I/O APIs.
- **Integration role:** Helper for tests inspecting process signal state and handler behavior under IPC.
- **Risks:** Uses hardcoded signals `32` and `33` (platform-specific semantics); blocking behavior depends on stdin availability.
- **Study notes:** Failure message distinguishes write-side vs read-side handler I/O failure.

### `sources/base-system/util-linux/tests/helpers/test_strerror.c`
- **Purpose:** Prints `strerror()` text for a controlled errno symbol set.
- **Important symbols/config:** `errors[]` table maps string names to errno constants.
- **Dependencies:** libc `strerror`, util-linux `ARRAY_SIZE` macro via `c.h`.
- **Integration role:** Portable error-message verification helper for shell tests.
- **Risks:** Message text is locale-dependent; harness should pin locale for stable matching.
- **Study notes:** Returns error for unknown symbol; usage expects exactly one errno token.

### `sources/base-system/util-linux/tests/helpers/test_sysinfo.c`
- **Purpose:** Multi-probe utility reporting platform/kernel/libc capabilities and constants.
- **Important symbols/config:** `hlps[]` dispatch table (word size, endianness, limits, syscall feature checks, namespace ioctls, hostname, FTS check).
- **Dependencies:** Broad set: util-linux helpers (`xalloc.h`, `namespace.h`, `mountutils.h`, `widechar.h`) and optional kernel headers/features (`NS_GET_*`, statmount APIs, FTS).
- **Integration role:** Baseline environment probe for conditionalizing tests and validating expected system behavior.
- **Risks:** Many probes are compile-time and runtime mixed; availability can differ by kernel/container privileges.
- **Study notes:** Run with no args for full report; with tokens for selective probes.

### `sources/base-system/util-linux/tests/helpers/test_threads_create.c`
- **Purpose:** Creates `N` threads, prints process/thread IDs, sleeps, joins all.
- **Important symbols/config:** `DEFAULT_NUM_THREADS=5`, `--sleep`, optional thread count; per-thread `thread_ctl`.
- **Dependencies:** pthreads, util-linux alloc/parse helpers (`xalloc.h`, `strutils.h`).
- **Integration role:** Concurrency helper for tests that need multiple live threads in one process.
- **Risks:** Uses Linux `SYS_gettid` path primarily; unsupported OS branch hard-errors at compile time.
- **Study notes:** Output starts with “Thread 1” as process ID, then spawned thread IDs from 2+.

### `sources/base-system/util-linux/tests/helpers/test_tiocsti.c`
- **Purpose:** Attempts terminal input injection via repeated `ioctl(TIOCSTI)` calls.
- **Important symbols/config:** Injects command string `"id -u -n\n"` into stdin tty.
- **Dependencies:** TTY ioctl support and permission policy.
- **Integration role:** Security/regression helper for TIOCSTI hardening behavior.
- **Risks:** Potentially dangerous on permissive tty setups; often blocked by modern kernel/LSM settings.
- **Study notes:** Exit success means all injections succeeded.

### `sources/base-system/util-linux/tests/helpers/test_uuid_namespace.c`
- **Purpose:** Tests UUID namespace template lookup for known and invalid namespace names.
- **Important symbols/config:** `uuid_get_template`, `uuid_unparse_lower`; probes `dns/url/oid/x500`, plus `NULL`, empty, unknown.
- **Dependencies:** internal `libuuid` headers and linked predefined/unpack/unparse sources.
- **Integration role:** Validates deterministic mapping of namespace keywords to predefined UUID constants.
- **Risks:** Output format string-based; consumers should match exact phrasing carefully.
- **Study notes:** `NULL` template path is explicitly exercised to ensure robust handling.

