# Research: sources/base-system/glibc/misc/tst-mkstemp-fuse-parallel.c

Source group: `group-002470-895c9a05a3b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/misc/sysexits.h`
- **Purpose:** Defines standardized process exit codes (`EX_*`) for system tools (BSD-origin contract).
- **Key symbols/config:** `EX_OK`, `EX__BASE` (64), `EX_USAGE`..`EX_CONFIG`, `EX__MAX`.
- **Integration/risks/study notes:** Shared semantic vocabulary across userland tools; risk is misuse/overloading non-matching codes in scripts and service supervisors.

### `sources/base-system/glibc/misc/syslog.c`
- **Purpose:** glibc implementation of `syslog`, `vsyslog`, `openlog`, `closelog`, `setlogmask`.
- **Key symbols/config:** Global state (`LogType`, `LogFile`, `LogTag`, `LogFacility`, `LogMask`), `syslog_lock`, fortify entry points (`___syslog_chk`), dynamic buffer fallback, AF_UNIX `_PATH_LOG`.
- **Dependencies/integration:** Uses libc internals for locking/cancellation/time formatting/socket I/O; retries DGRAM/STREAM on `EPROTOTYPE`; optional console fallback via `_PATH_CONSOLE`.
- **Risks/study notes:** Sensitive path for formatting and buffer sizing (historical overflow class); global mutable state + cancellation points require careful lock discipline; message parsing compatibility depends on exact header formatting.

### `sources/base-system/glibc/misc/syslog.h`
- **Purpose:** Compatibility wrapper.
- **Key symbols/config:** Just includes `<sys/syslog.h>`.
- **Integration/risks/study notes:** Keeps historical include path stable; minimal direct risk.

### `sources/base-system/glibc/misc/truncate.c`
- **Purpose:** Stub for `truncate`.
- **Key symbols/config:** `__truncate` returns `-1` with `errno=ENOSYS`; weak alias `truncate`; `stub_warning`.
- **Integration/risks/study notes:** Used on targets lacking implementation; callers must handle `ENOSYS`.

### `sources/base-system/glibc/misc/truncate64.c`
- **Purpose:** `truncate64` compatibility entry.
- **Key symbols/config:** Validates `off64_t` fits `off_t` or returns `EINVAL`; delegates to `__truncate`.
- **Integration/risks/study notes:** Bridges LFS and native off_t ABI; behavior depends on base `truncate` availability.

### `sources/base-system/glibc/misc/tsearch.c`
- **Purpose:** Full red-black tree implementation for `tsearch` family.
- **Key symbols/config:** Node color stored in low pointer bit (`USE_MALLOC_LOW_BIT`), core ops `__tsearch/__tfind/__tdelete/__twalk/__twalk_r/__tdestroy`, rotation/split helpers.
- **Dependencies/integration:** Implements `<search.h>` APIs with weak aliases; used broadly in libc/user apps needing ordered dynamic sets.
- **Risks/study notes:** Complex deletion rebalancing and pointer-tagging assumptions are high-risk areas; correctness depends on allocator alignment contract and comparator consistency.

### `sources/base-system/glibc/misc/tst-allocate_once.c`
- **Purpose:** Validates `allocate_once` semantics (single initialization + race loser cleanup).
- **Key symbols/config:** Custom alloc/dealloc callbacks, fake-race hooks, `function_called` counters.
- **Integration/risks/study notes:** Guards lock-free one-time allocation behavior; tests both explicit deallocator and default `free` path.

### `sources/base-system/glibc/misc/tst-atomic-long.c`
- **Purpose:** Instantiates atomic macro tests for `atomic_t = long`.
- **Key symbols/config:** `TEST_ATOMIC64` enabled on 64-bit word size; includes shared `tst-atomic.c`.
- **Integration/risks/study notes:** Template-style coverage for ABI-width-dependent atomic operations.

### `sources/base-system/glibc/misc/tst-atomic.c`
- **Purpose:** Functional smoke tests for `atomic.h` macro contracts.
- **Key symbols/config:** CAS variants, decrement-if-positive, C11-like load/store/exchange/fetch ops, fences.
- **Integration/risks/study notes:** Single-threaded correctness checks of return/value semantics; cannot validate memory-order effects under contention.

### `sources/base-system/glibc/misc/tst-dbl-efgcvt.c`
- **Purpose:** Double-precision instantiation of `*cvt` test template.
- **Key symbols/config:** Maps template macros to `ecvt/fcvt` + reentrant variants; extra subnormal tests when `DBL_MANT_DIG==53`.
- **Integration/risks/study notes:** Ensures double-specific conversion edge behavior.

### `sources/base-system/glibc/misc/tst-dirname.c`
- **Purpose:** Regression test for `dirname` XPG behavior and path corner cases.
- **Key symbols/config:** `test(input, expected)` helper and many slash-pattern cases.
- **Integration/risks/study notes:** Protects portability semantics (`//`, trailing slashes, relative paths).

### `sources/base-system/glibc/misc/tst-efgcvt-template.c`
- **Purpose:** Shared test harness for `ecvt/fcvt` and `_r` forms across float types.
- **Key symbols/config:** Macro-parameterized function names/type/printf format; case tables + special NAN/INF/large ndigit checks.
- **Integration/risks/study notes:** Centralizes conversion regression logic; sentinel-based tables and expected strings must match exact libc formatting policy.

### `sources/base-system/glibc/misc/tst-empty.c`
- **Purpose:** Minimal always-pass harness sanity test.
- **Key symbols/config:** `do_test` returns 0.
- **Integration/risks/study notes:** Useful as baseline runner health check.

### `sources/base-system/glibc/misc/tst-error1.c`
- **Purpose:** Exercises `error()` output on wide-oriented `stderr` and very large generated format strings.
- **Key symbols/config:** `mtrace`, `xfreopen`, large repeated buffer, format-security diagnostic suppression for generated format.
- **Integration/risks/study notes:** Targets formatting/orientation robustness and allocation behavior in error-reporting path.

### `sources/base-system/glibc/misc/tst-fd_to_filename.c`
- **Purpose:** Tests `/proc/self/fd`/`/dev/fd` name construction helper.
- **Key symbols/config:** `__fd_to_filename`, prefix macro `FD_TO_FILENAME_PREFIX`, exhaustive range generation, alias-open validation via pipes.
- **Integration/risks/study notes:** Confirms string formation and practical usability for reopened descriptors.

### `sources/base-system/glibc/misc/tst-fdset.c`
- **Purpose:** Verifies `FD_ZERO/FD_SET/FD_CLR/FD_ISSET` macro behavior across `FD_SETSIZE`.
- **Key symbols/config:** Iterative set/check/clear loop.
- **Integration/risks/study notes:** Broad macro sanity check; noisy output but catches bitset layout regressions.

### `sources/base-system/glibc/misc/tst-gethostid.c`
- **Purpose:** Basic `gethostid` behavior checks outside and inside chroot with NSS variations.
- **Key symbols/config:** Namespace/chroot helpers, `__nss_configure_lookup("hosts","files")`, preloading `libnss_files`.
- **Integration/risks/study notes:** Exercises host lookup fallback/error tolerance across isolated filesystem contexts.

### `sources/base-system/glibc/misc/tst-getusershell.c`
- **Purpose:** Tests `getusershell/setusershell/endusershell` parsing and fallback defaults.
- **Key symbols/config:** Chroot setup, custom `/etc/shells`, post-delete fallback to `/bin/sh` and `/bin/csh`.
- **Integration/risks/study notes:** Validates parser state reset and default shell list behavior.

### `sources/base-system/glibc/misc/tst-getusershell.shells`
- **Purpose:** Fixture file for shell parser tests.
- **Key symbols/config:** Includes comments, indentation, inline comments, malformed prefix tokens.
- **Integration/risks/study notes:** Ensures parser trims/ignores non-entry syntax correctly.

### `sources/base-system/glibc/misc/tst-hsearch.c`
- **Purpose:** Basic `hcreate/hsearch` behavior test for duplicate `ENTER`.
- **Key symbols/config:** Inserts key `"one"` twice with different data and checks first value retained.
- **Integration/risks/study notes:** Confirms no overwrite-on-duplicate semantics.

### `sources/base-system/glibc/misc/tst-insremque.c`
- **Purpose:** Tests `insque/remque` pointer-link integrity for linear and circular queues.
- **Key symbols/config:** `CHECK` macro over expected `q_forw/q_back` topology.
- **Integration/risks/study notes:** Catches subtle link rewiring regressions.

### `sources/base-system/glibc/misc/tst-ioctl-time64.c`
- **Purpose:** Time64-variant build wrapper.
- **Key symbols/config:** Includes `tst-ioctl.c`.
- **Integration/risks/study notes:** Reuses same logic under alternate ABI configuration.

### `sources/base-system/glibc/misc/tst-ioctl.c`
- **Purpose:** Smoke test for `ioctl(FIONREAD)` on socketpair.
- **Key symbols/config:** Writes known payload, checks readable byte counts on each endpoint.
- **Integration/risks/study notes:** Verifies ioctl wrapper plumbing and basic kernel interaction.

### `sources/base-system/glibc/misc/tst-ldbl-efgcvt.c`
- **Purpose:** Long-double instantiation of `*cvt` template.
- **Key symbols/config:** Maps to `qecvt/qfcvt` and reentrant forms.
- **Integration/risks/study notes:** Covers long-double conversion ABI path.

### `sources/base-system/glibc/misc/tst-ldbl-error.c`
- **Purpose:** Validates `%Lf` handling in `err*/error*` APIs.
- **Key symbols/config:** Subprocess capture, callback table, output normalization by stripping program prefix.
- **Integration/risks/study notes:** Guards long-double formatting and varargs plumbing in diagnostics APIs.

### `sources/base-system/glibc/misc/tst-ldbl-errorfptr.c`
- **Purpose:** Ensures function-pointer resolution of `error`/`error_at_line` uses correct long-double redirected symbols.
- **Key symbols/config:** `LDBL_NAME` macro based on ABI mode, `xdlsym` symbol-pointer equality checks.
- **Integration/risks/study notes:** Protects ABI redirection correctness (BZ #29033 class).

### `sources/base-system/glibc/misc/tst-ldbl-warn.c`
- **Purpose:** Tests `%Lf` handling in `warn/warnx/vwarn/vwarnx`.
- **Key symbols/config:** Captures `stderr` via memstream; tests direct and va_list call paths.
- **Integration/risks/study notes:** Detects argument promotion/misalignment issues in mixed `double`/`long double` formatting.

### `sources/base-system/glibc/misc/tst-makedev.c`
- **Purpose:** Round-trip tests for `major/minor/makedev`.
- **Key symbols/config:** Exhaustive 16-bit legacy range + sampled 64-bit expanded range.
- **Integration/risks/study notes:** Validates bit packing/unpacking invariants across compatibility ranges.

### `sources/base-system/glibc/misc/tst-mkstemp-fuse-parallel.c`
- **Purpose:** Parallel/collision-statistics test for `mkstemp` randomness/retry behavior via FUSE.
- **Key symbols/config:** Multi-process barrier sync, records generated suffixes, streak distribution thresholds.
- **Integration/risks/study notes:** Probes concurrency collision behavior; statistical thresholds may be sensitive to RNG/algorithm changes.

### `sources/base-system/glibc/misc/tst-mkstemp-fuse.c`
- **Purpose:** FUSE test for `mkstemp` create flow, `EEXIST` retries, and race handling.
- **Key symbols/config:** Two FUSE handlers (`basic`, `always-exist`), optional simulated create race, expected retry volume.
- **Integration/risks/study notes:** Validates flags/mode correctness and exhaustive retry exhaustion behavior.

### `sources/base-system/glibc/misc/tst-mntent-autofs.c`
- **Purpose:** Tests `getmntent_r` filtering of autofs entries with `ignore` option.
- **Key symbols/config:** Table-driven expected/filtered entries, temp file parse loop.
- **Integration/risks/study notes:** Ensures filtering is scoped to exact autofs + option token semantics.

### `sources/base-system/glibc/misc/tst-mntent-blank-corrupt.c`
- **Purpose:** Regression test for blank-line parsing memory corruption (BZ #18887).
- **Key symbols/config:** Crafted tmpfile content with blank/whitespace lines; `getmntent` then `endmntent`.
- **Integration/risks/study notes:** Crash-only detection; best-effort depending on target behavior.

### `sources/base-system/glibc/misc/tst-mntent-blank-passno.c`
- **Purpose:** Regression test for trailing-whitespace handling and `mnt_passno` parsing (BZ #17273).
- **Key symbols/config:** One entry with escaped spaces and trailing whitespace.
- **Integration/risks/study notes:** Protects parser tokenization edge cases.

### `sources/base-system/glibc/misc/tst-mntent-escape.c`
- **Purpose:** Round-trip test for escaping in `addmntent/getmntent`.
- **Key symbols/config:** Cases for space/tab/backslash; expected serialized lines and parsed fields.
- **Integration/risks/study notes:** Ensures reversible encoding of special characters.

### `sources/base-system/glibc/misc/tst-mntent.c`
- **Purpose:** Basic `mntent` API test (`hasmntopt`, `addmntent`, `getmntent`).
- **Key symbols/config:** Checks raw written line and decoded fields.
- **Integration/risks/study notes:** Core smoke coverage for mount-entry read/write utilities.

### `sources/base-system/glibc/misc/tst-mntent2.c`
- **Purpose:** Option-matching tests for `hasmntopt`.
- **Key symbols/config:** Macro-driven positive/negative option checks against complex option string.
- **Integration/risks/study notes:** Guards against substring false positives.

### `sources/base-system/glibc/misc/tst-mremap1.c`
- **Purpose:** Tests `mremap` with `MREMAP_MAYMOVE`.
- **Key symbols/config:** Expands one-page mapping to two pages; verifies mapped memory usable.
- **Integration/risks/study notes:** Simple syscall wrapper sanity; does not deeply validate content preservation.

### `sources/base-system/glibc/misc/tst-mremap2.c`
- **Purpose:** Tests `mremap` with `MREMAP_FIXED|MREMAP_MAYMOVE`.
- **Key symbols/config:** Prepares fixed target mapping; falls back via `mremap_failure_exit` on expected platform limitations.
- **Integration/risks/study notes:** Covers fixed-address remap semantics and failure normalization.

### `sources/base-system/glibc/misc/tst-preadvwritev-common.c`
- **Purpose:** Shared harness for `preadv/pwritev` family tests.
- **Key symbols/config:** Temp file prep, optional macro overrides (`PREADV/PWRITEV`), tests offset and no-offset behavior.
- **Integration/risks/study notes:** Central reusable logic for v1/v2 and LFS variants; checks both data integrity and file-position semantics.

### `sources/base-system/glibc/misc/tst-preadvwritev.c`
- **Purpose:** Base `preadv/pwritev` test instantiation.
- **Key symbols/config:** Calls `do_test_with_offset(0)` from common harness.
- **Integration/risks/study notes:** Baseline vector I/O offset behavior.

### `sources/base-system/glibc/misc/tst-preadvwritev2-common.c`
- **Purpose:** Shared negative tests for `preadv2/pwritev2`.
- **Key symbols/config:** `RWF_*` capability mask, invalid fd/iov/flags tests, tolerant errno checks (`EBADF` vs `ENOTSUP` etc.).
- **Integration/risks/study notes:** Accounts for kernel-vs-emulation differences; validates fallback error contracts.

### `sources/base-system/glibc/misc/tst-preadvwritev2.c`
- **Purpose:** `preadv2/pwritev2` test instantiation.
- **Key symbols/config:** Overrides macros to call v2 with flags=0, runs common positive+negative suites.
- **Integration/risks/study notes:** Ensures v2 path matches v1 semantics where expected.

### `sources/base-system/glibc/misc/tst-preadvwritev64.c`
- **Purpose:** LFS (`_FILE_OFFSET_BITS=64`) tests for `preadv/pwritev`.
- **Key symbols/config:** Standard offset test + sparse file test past 4GiB boundary.
- **Integration/risks/study notes:** Verifies large-offset correctness and resulting `st_size`.

### `sources/base-system/glibc/misc/tst-preadvwritev64v2.c`
- **Purpose:** LFS + v2 (`preadv2/pwritev2`) combined tests.
- **Key symbols/config:** Uses v2 macros and both common harnesses.
- **Integration/risks/study notes:** Cross-checks v2 behavior in large-file ABI mode.

### `sources/base-system/glibc/misc/tst-pselect-time64.c`
- **Purpose:** Time64 build wrapper.
- **Key symbols/config:** Includes `tst-pselect.c`.
- **Integration/risks/study notes:** Reuses same functional assertions under time64 ABI.

### `sources/base-system/glibc/misc/tst-pselect.c`
- **Purpose:** Tests `pselect` signal-mask semantics, EINTR behavior, and large-timeout handling.
- **Key symbols/config:** Child process signal interruption test, `SIGUSR1` handling, huge timeout with timer.
- **Integration/risks/study notes:** Covers race-sensitive signal interactions and overflow-path errno variance.

### `sources/base-system/glibc/misc/tst-select-time64.c`
- **Purpose:** Time64 wrapper for `select` tests.
- **Key symbols/config:** Includes `tst-select.c`.
- **Integration/risks/study notes:** ABI-variant coverage without duplicated logic.

### `sources/base-system/glibc/misc/tst-select.c`
- **Purpose:** Tests `select` timeout behavior (normal timeout, polling, signal interruption, huge timeout).
- **Key symbols/config:** Subprocess-based child routines, support helpers for timeout normalization/modification quirks.
- **Integration/risks/study notes:** Handles platform differences explicitly; validates readiness after child writes to pipe.

### `sources/base-system/glibc/misc/tst-syscalls.c`
- **Purpose:** Regression test for syscall arg extension on x32 (bug 25810), should pass elsewhere.
- **Key symbols/config:** `struct Array` passed through wrappers to `mmap/munmap/mprotect/read/write`; optimization barriers.
- **Integration/risks/study notes:** Targets ABI calling-convention edge cases where packed values cross register boundaries.

### `sources/base-system/glibc/misc/tst-syslog-long-progname.c`
- **Purpose:** Reproduces/protects against syslog overflow bug with long `__progname` (CVE-2023-6246).
- **Key symbols/config:** Overrides global `__progname` with 2KB string then calls `syslog`.
- **Integration/risks/study notes:** Security regression guard for dynamic-buffer/header sizing path.

### `sources/base-system/glibc/misc/tst-syslog.c`
- **Purpose:** Comprehensive syslog API test suite across UDP/TCP UNIX sockets, `openlog` options, console/perror, large messages.
- **Key symbols/config:** Facility/priority matrices, parser helpers, send/check callbacks, `_PATH_LOG` and `_PATH_CONSOLE` test endpoints.
- **Integration/risks/study notes:** High-value integration test for formatting, transport framing (`\0` in stream mode), and option semantics (`LOG_PID`, `LOG_CONS`, `LOG_PERROR`).

### `sources/base-system/glibc/misc/tst-tsearch.c`
- **Purpose:** Stress/regression test for `tsearch/tfind/tdelete/twalk/twalk_r`.
- **Key symbols/config:** Multiple insertion/deletion orders, repeated passes, dynamic walk trace comparison between `twalk` and `twalk_r`.
- **Integration/risks/study notes:** Detects balancing/correctness issues and stack-alignment invariants; broad randomized coverage.

### `sources/base-system/glibc/misc/tst-warn-wide.c`
- **Purpose:** Tests wide-oriented output for `warn/warnx` and large-string path.
- **Key symbols/config:** `open_wmemstream`, switches `stderr`, checks exact wide-string output including errno text.
- **Integration/risks/study notes:** Guards stdio orientation and wide conversion behavior.

### `sources/base-system/glibc/misc/ttyent.h`
- **Purpose:** Public declarations for `/etc/ttys` parsing interface.
- **Key symbols/config:** `struct ttyent`, flags (`TTY_ON`, `TTY_SECURE`), path/constants, `getttyent/getttynam/setttyent/endttyent`.
- **Integration/risks/study notes:** Legacy BSD interface; consumers must treat returned storage lifetime as library-managed.

### `sources/base-system/glibc/misc/ttyslot.c`
- **Purpose:** Implements `ttyslot()` by matching current tty name against `/etc/ttys` entries.
- **Key symbols/config:** Uses `_SC_TTY_NAME_MAX`, `__ttyname_r` on fds 0..2, `__setttyent/__getttyent/__endttyent`.
- **Integration/risks/study notes:** Depends on `/etc/ttys` availability and naming conventions; returns `0` on no match.

### `sources/base-system/glibc/misc/ualarm.c`
- **Purpose:** Stub `ualarm` implementation.
- **Key symbols/config:** Returns `-1` with `errno=ENOSYS`; `stub_warning`.
- **Integration/risks/study notes:** Signals missing support on some ports.

### `sources/base-system/glibc/misc/unwind-link.c`
- **Purpose:** Dynamically resolves unwinder symbols from `libgcc_s`/`libunwind` for shared libc.
- **Key symbols/config:** Global `unwind_link` table, pointer mangling, double-checked-handle pattern, fork/freeres handlers.
- **Dependencies/integration:** Uses internal `dlopen/dlsym`, libc locks, atomic MO, ABI-conditional symbol sets.
- **Risks/study notes:** Critical for exception/unwind interoperability; locking/initialization paths are subtle and worth close audit (the shown early-failure unlock path is especially suspicious).

### `sources/base-system/glibc/misc/usleep.c`
- **Purpose:** Stub `usleep`.
- **Key symbols/config:** Returns `-1`, sets `ENOSYS`, emits `stub_warning`.
- **Integration/risks/study notes:** Placeholder for unsupported targets.

### `sources/base-system/glibc/misc/ustat.c`
- **Purpose:** Compatibility stub for deprecated `ustat` syscall symbol.
- **Key symbols/config:** Built only under `SHLIB_COMPAT(libc, GLIBC_2_0, GLIBC_2_28)`; `compat_symbol` maps legacy `ustat`.
- **Integration/risks/study notes:** Preserves ABI for old binaries while intentionally nonfunctional (`ENOSYS`).

### `sources/base-system/glibc/misc/utimes.c`
- **Purpose:** Stub `utimes` (`__utimes` + weak alias).
- **Key symbols/config:** Validates non-NULL filename (`EINVAL`), otherwise `ENOSYS`.
- **Integration/risks/study notes:** Separates argument validation from missing backend behavior.

### `sources/base-system/glibc/misc/vhangup.c`
- **Purpose:** Stub `vhangup`.
- **Key symbols/config:** Always fails with `ENOSYS`; `stub_warning`.
- **Integration/risks/study notes:** Unsupported operation on some configurations.

### `sources/base-system/glibc/misc/writev.c`
- **Purpose:** Stub `writev` (`__writev` + weak alias).
- **Key symbols/config:** Always returns `-1`/`ENOSYS`; hidden def for internal symbol.
- **Integration/risks/study notes:** Indicates missing vector-write syscall support path; callers must handle fallback or failure.

