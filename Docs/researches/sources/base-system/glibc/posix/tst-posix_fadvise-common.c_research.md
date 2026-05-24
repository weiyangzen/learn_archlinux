# Research: sources/base-system/glibc/posix/tst-posix_fadvise-common.c

Source group: `group-002549-a54e94cba5bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/posix/tst-boost.c`
- Purpose/integration: data-driven regex conformance runner that parses one test file line-by-line and validates `regcomp`/`regexec` capture offsets.
- Key symbols/config: `frob_escapes` normalizes escapes differently for pattern vs input; supports runtime flag lines (`REG_BASIC`, `REG_EXTENDED`, `REG_ICASE`, `REG_NEWLINE`, `REG_NOTBOL`, `REG_NOTEOL`); `!` marks expected compile failure.
- Dependencies: POSIX regex API, `getline`, `mtrace` leak tracing.
- Risks/study notes: ad-hoc parser is whitespace/quoting sensitive; fixed `rm[20]` cap can hide larger-group behavior; useful for understanding expected file format semantics.

### `sources/base-system/glibc/posix/tst-chmod.c`
- Purpose/integration: end-to-end permission test for `chmod`/`fchmod` on dirs/files, path edge cases, and `errno` correctness.
- Key symbols/config: `test_sleep` busy-waits on `CLOCK_PROCESS_CPUTIME_ID` to stabilize ctime checks; tests `ENOENT`, `EACCES`, `ENOTDIR`, sticky/setuid/setgid bits, traversal with `..` and redundant slashes.
- Dependencies: filesystem syscalls, `stat64` family, glibc `test-skeleton`/`xchdir`.
- Risks/study notes: behavior differs for root (`getuid()==0` branches); timing/ctime assertions can still be environment-sensitive.

### `sources/base-system/glibc/posix/tst-cpucount.c`
- Purpose/integration: minimal sanity test for `CPU_COUNT` on static `cpu_set_t`.
- Key symbols/config: loops up to `MIN(CPU_SETSIZE,130)`, checks count before each `CPU_SET`.
- Dependencies: `<sched.h>` CPU macros, `test-skeleton`.
- Risks/study notes: narrow scope (count only); complements broader cpuset tests.

### `sources/base-system/glibc/posix/tst-cpuset-dynamic.c`
- Purpose/integration: dynamic-size cpuset test instantiation via shared skeleton.
- Key symbols/config: sets `LOCAL_NUM_CPUS=2048`; maps skeleton operations to `_S` macros (`CPU_SET_S`, etc.); uses fault-adjacent allocations before/after mapping to catch OOB access.
- Dependencies: `support_next_to_fault`, `CPU_ALLOC`/`CPU_ALLOC_SIZE`.
- Risks/study notes: designed to detect signed-index boundary bugs; depends on page-protection support.

### `sources/base-system/glibc/posix/tst-cpuset-skeleton.c`
- Purpose/integration: reusable core logic validating `CPU_*` semantics, bounds handling, set algebra, and count/equality behavior.
- Key symbols/config: checks `CPU_ALLOC_SIZE` edge cases; exercises negative and out-of-range CPU indices; validates `AND/OR/XOR/CLR/ZERO/EQUAL`.
- Dependencies: abstraction macros supplied by including test (`LOCAL_CPU_*`, `PREPARE_*`, `CLEAN_*`), `support/check.h`.
- Risks/study notes: correctness relies on includer-provided macro mapping; good reference for expected contract of both static/dynamic APIs.

### `sources/base-system/glibc/posix/tst-cpuset-static.c`
- Purpose/integration: static-size cpuset variant of skeleton tests.
- Key symbols/config: `LOCAL_NUM_CPUS=CPU_SETSIZE`; maps to non-`_S` macros (`CPU_SET`, `CPU_COUNT`, etc.); stack/static `cpu_set_t` plus fault-adjacent buffers for boundary checks.
- Dependencies: `support_next_to_fault`, skeleton include.
- Risks/study notes: static API coverage for same semantics as dynamic test.

### `sources/base-system/glibc/posix/tst-dir.c`
- Purpose/integration: comprehensive directory API regression test (`chdir/fchdir/getcwd/opendir/readdir/fstat/mkdir/symlink` and `errno` behavior).
- Key symbols/config: compares inode/dev identities across path variants; uses deprecated `readdir64_r` intentionally (diagnostic suppression) for compatibility coverage.
- Dependencies: filesystem, `dirent64/stat64`, `libc-diag.h` macros, runtime args for source/object/common object dirs.
- Risks/study notes: heavy environment/path assumptions; large procedural flow makes failure triage noisy but broad.

### `sources/base-system/glibc/posix/tst-exec-static.c`
- Purpose/integration: static-build variant entrypoint for exec CLOEXEC inheritance test.
- Key symbols/config: only `#include "tst-exec.c"`.
- Dependencies: inherits all of `tst-exec.c`.
- Risks/study notes: behavior parity depends on shared source; useful for static-link regression coverage.

### `sources/base-system/glibc/posix/tst-exec.c`
- Purpose/integration: verifies `FD_CLOEXEC` semantics across `fork+exec` re-exec path.
- Key symbols/config: `--restart` mode checks closed/open descriptors; `do_prepare` creates temp files; child `execl` path handles both direct and loader-invoked test harness forms.
- Dependencies: `fcntl`, `waitpid`, glibc `test-skeleton` helpers (`create_temp_file`, cmdline option plumbing).
- Risks/study notes: argument-count logic is brittle to harness invocation form; strong canonical test for descriptor inheritance contract.

### `sources/base-system/glibc/posix/tst-execl1.c`
- Purpose/integration: `execl` ENOENT negative-path test.
- Key symbols/config: attempts `execl("does-not-exist", ...)`, expects `errno==ENOENT`.
- Dependencies: `test-skeleton`.
- Risks/study notes: simple smoke test, no PATH search semantics involved.

### `sources/base-system/glibc/posix/tst-execl2.c`
- Purpose/integration: `execl` EACCES test for non-executable file.
- Key symbols/config: `prepare` copies self via `system("cp ...")`, `chmod 0666`, then `execl(copy,...)` expecting `EACCES`.
- Dependencies: `xasprintf`, shell `cp`, `add_temp_file`.
- Risks/study notes: external `cp`/shell dependency; pattern reused across many exec tests.

### `sources/base-system/glibc/posix/tst-execle1.c`
- Purpose/integration: `execle` ENOENT path.
- Key symbols/config: passes explicit env array; expects `ENOENT`.
- Dependencies: `test-skeleton`.
- Risks/study notes: validates env-form API wrapper behavior.

### `sources/base-system/glibc/posix/tst-execle2.c`
- Purpose/integration: `execle` EACCES on non-executable copy.
- Key symbols/config: same copy/chmod pattern as `tst-execl2.c`, with explicit env argument.
- Dependencies: `system`, `xasprintf`, `test-skeleton`.
- Risks/study notes: same shell dependency; mirrors API-specific entrypoint.

### `sources/base-system/glibc/posix/tst-execlp1.c`
- Purpose/integration: `execlp` ENOENT search-path failure.
- Key symbols/config: sets `PATH` to current dir to constrain lookup; executes nonexistent basename.
- Dependencies: environment manipulation, `test-skeleton`.
- Risks/study notes: relies on cwd not containing conflicting binary.

### `sources/base-system/glibc/posix/tst-execlp2.c`
- Purpose/integration: `execlp` returns `EACCES` when located file exists but is non-executable.
- Key symbols/config: constructs PATH with target dir first; uses `basename(copy)` for lookup.
- Dependencies: `dirname/basename`, `canonicalize_file_name`, shell copy helper.
- Risks/study notes: path canonicalization failure handled; same external-copy dependency.

### `sources/base-system/glibc/posix/tst-execv1.c`
- Purpose/integration: `execv` ENOENT smoke test.
- Key symbols/config: `argv[]={"does-not-exist",NULL}`; expects `ENOENT`.
- Dependencies: `test-skeleton`.
- Risks/study notes: minimal API wrapper coverage.

### `sources/base-system/glibc/posix/tst-execv2.c`
- Purpose/integration: `execv` EACCES on non-executable file.
- Key symbols/config: self-copy + `chmod 0666` then `execv(copy, argv)`.
- Dependencies: helper pattern shared with other exec tests.
- Risks/study notes: mostly validates errno mapping path.

### `sources/base-system/glibc/posix/tst-execve1.c`
- Purpose/integration: `execve` ENOENT with explicit `envp`.
- Key symbols/config: nonexistent path call, expects `ENOENT`.
- Dependencies: `test-skeleton`.
- Risks/study notes: baseline for direct syscall-style API wrapper.

### `sources/base-system/glibc/posix/tst-execve2.c`
- Purpose/integration: `execve` EACCES on non-executable target.
- Key symbols/config: self-copy + non-executable mode + explicit `envp`.
- Dependencies: same prep helper stack.
- Risks/study notes: duplicates pattern for API matrix completeness.

### `sources/base-system/glibc/posix/tst-execveat.c`
- Purpose/integration: corner-case matrix for `execveat` (`dirfd` rules, absolute vs relative path, `AT_EMPTY_PATH`, symlink/file descriptors, EBADF/ENOTDIR/ENOENT/ENOSYS).
- Key symbols/config: `call_execveat` forks and checks child exit behavior (`exit $FOO` expects 3 on success).
- Dependencies: many `support/x*` wrappers, temp dirs/files, optional `O_PATH`.
- Risks/study notes: Linux-kernel/feature dependent (`execveat`, `O_PATH`); robust line-number tagging eases debugging.

### `sources/base-system/glibc/posix/tst-execvp1.c`
- Purpose/integration: `execvp` ENOENT with constrained `PATH`.
- Key symbols/config: macro `EXECVP` defaults to `execvp` (for reuse by execvpe tests).
- Dependencies: environment + `test-skeleton`.
- Risks/study notes: shared-source template.

### `sources/base-system/glibc/posix/tst-execvp2.c`
- Purpose/integration: `execvp` EACCES for found-but-non-executable file.
- Key symbols/config: templated via `EXECVP` macro; PATH prep with canonical directory.
- Dependencies: same copy/chmod helper pattern.
- Risks/study notes: also reused by execvpe variant via macro redefine.

### `sources/base-system/glibc/posix/tst-execvp3.c`
- Purpose/integration: verifies script fallback behavior (no shebang) for `execvp`-style calls.
- Key symbols/config: creates executable script `echo foo`; sets `PATH=test_dir`; `EXECVP(basename(fname), ...)` expected to replace process.
- Dependencies: temp-file helpers, shell execution path.
- Risks/study notes: if `execvp` fails test returns 1; no explicit output check here.

### `sources/base-system/glibc/posix/tst-execvp4.c`
- Purpose/integration: regression around nonexistent binary lookup with unset `PATH`.
- Key symbols/config: builds guaranteed-missing name via `mktemp` probing; calls `EXECVP` and returns 0 regardless (test is “must not misbehave/crash” style).
- Dependencies: `stat64`, environment.
- Risks/study notes: weak assertion pattern (no errno check) but guards a specific historical failure mode.

### `sources/base-system/glibc/posix/tst-execvpe1.c`
- Purpose/integration: `execvpe` ENOENT test by reusing `tst-execvp1.c`.
- Key symbols/config: `#define EXECVP(file,argv) execvpe(file,argv,NULL)`.
- Dependencies: include-based reuse.
- Risks/study notes: `envp=NULL` behavior is explicitly part of coverage.

### `sources/base-system/glibc/posix/tst-execvpe2.c`
- Purpose/integration: `execvpe` EACCES test via `tst-execvp2.c` reuse.
- Key symbols/config: same `EXECVP` macro override.
- Dependencies: reused prep/logic.
- Risks/study notes: inherits shell dependency from base test.

### `sources/base-system/glibc/posix/tst-execvpe3.c`
- Purpose/integration: script-without-shebang execution path for `execvpe`.
- Key symbols/config: macro redirect into `tst-execvp3.c`.
- Dependencies: include template.
- Risks/study notes: validates parity with `execvp` fallback semantics.

### `sources/base-system/glibc/posix/tst-execvpe4.c`
- Purpose/integration: nonexistent binary handling for `execvpe` via `tst-execvp4.c`.
- Key symbols/config: macro-based reuse.
- Dependencies: include template.
- Risks/study notes: same low-assertion caveat as base file.

### `sources/base-system/glibc/posix/tst-execvpe5.c`
- Purpose/integration: dedicated `execvpe` environment passing test.
- Key symbols/config: restart mode asserts child env has exactly one variable `EXECVPE_ENV=execvpe_test`; handles direct/loader arg forms.
- Dependencies: `fork/execvpe/waitpid`, `test-skeleton`.
- Risks/study notes: verifies env isolation strongly; contains minor typo/comments but logic clear.

### `sources/base-system/glibc/posix/tst-execvpe6.c`
- Purpose/integration: checks script argument propagation in `execvpe`.
- Key symbols/config: prepares two scripts writing to logfile; `run_script` forks/execvpe; `check_output` compares exact lines including empty-argv case (`args[] = {NULL}`).
- Dependencies: temp files, shell command execution through scripts.
- Risks/study notes: good edge-case coverage for argv handling semantics.

### `sources/base-system/glibc/posix/tst-execvpe7.c`
- Purpose/integration: regression for long `PATH` components (`BZ #33626`), ensuring `execvpe` skips `ENAMETOOLONG` components instead of failing overall.
- Key symbols/config: constructs `PATH` with one oversized component + valid `test_dir`, runs in captured subprocess and checks stdout `foo\n`.
- Dependencies: `support_capture_subprocess`, `NAME_MAX`, temp script.
- Risks/study notes: kernel-dependent motivation documented (Linux 6.17 behavior).

### `sources/base-system/glibc/posix/tst-fexecve.c`
- Purpose/integration: validates `fexecve` using fd to `/bin/sh`, including optional `O_PATH` fd execution.
- Key symbols/config: child executes `/bin/sh -c true`; parent checks exit/errno mapping, treats `ENOSYS` as UNSUPPORTED.
- Dependencies: `fork/waitpid`, `support/check`.
- Risks/study notes: requires accessible `/bin/sh`; useful for fd-exec feature parity.

### `sources/base-system/glibc/posix/tst-fnmatch.c`
- Purpose/integration: parser-driven `fnmatch` conformance harness consuming stdin case lines (locale, input, pattern, expected, flags).
- Key symbols/config: helpers `next_input`, `convert_flags`, `flag_output`, `escape`; supports quoted escapes/octal, symbolic flag sets (`PATHNAME|PERIOD|...`).
- Dependencies: locale switching (`LC_COLLATE`, `LC_CTYPE`), `fnmatch`, `mtrace`.
- Risks/study notes: locale availability strongly impacts outcomes; parser robustness is central for interpreting `tst-fnmatch.input`.

### `sources/base-system/glibc/posix/tst-fnmatch.input`
- Purpose/integration: large declarative corpus for `tst-fnmatch.c`, including POSIX-derived, GNU-extension (`LEADING_DIR`, `EXTMATCH`), locale-specific, and bug-regression cases.
- Key symbols/config: includes `C`, `C.UTF-8`, `de_DE.*`, `en_US.UTF-8` scenarios; expected values `0`/`NOMATCH`; optional flag field.
- Dependencies: locale databases and fnmatch extension support.
- Risks/study notes: many tests are locale-sensitive/non-portable by design; comments explain historical collation controversies and bug references.

### `sources/base-system/glibc/posix/tst-fnmatch2.c`
- Purpose/integration: targeted `fnmatch` regressions for long wildcard chains and basic bracket/pathname-period behavior.
- Key symbols/config: mutates pattern to switch expected match state; explicit `FNM_PATHNAME|FNM_PERIOD` checks.
- Dependencies: `fnmatch`, `test-skeleton`.
- Risks/study notes: compact sanity suite complementing large corpus.

### `sources/base-system/glibc/posix/tst-fnmatch3.c`
- Purpose/integration: memory-safety regression (no over-read past pattern end), incl. `BZ 18036`.
- Key symbols/config: guard-page mmap pattern buffer; malformed extmatch/bracket patterns with embedded NUL.
- Dependencies: `mmap/mprotect`, `fnmatch`, `test-skeleton`.
- Risks/study notes: catches parser overrun classes; platform must support anonymous mmap/protection.

### `sources/base-system/glibc/posix/tst-fnmatch4.c`
- Purpose/integration: verifies collating-element matching (`[[.ch.]]`) in Czech locales.
- Key symbols/config: `do_test_locale` sets locale and expects match on `"ch"`.
- Dependencies: locale availability (`cs_CZ.ISO-8859-2`, `cs_CZ.UTF-8`), support check macros.
- Risks/study notes: fails/unsupported if locales missing in test environment.

### `sources/base-system/glibc/posix/tst-fnmatch5.c`
- Purpose/integration: stress test for very large collating-element token handling (20M chars).
- Key symbols/config: constructs gigantic pattern `[[.aaaa... .]]`; expects non-match, primarily to ensure bounded processing.
- Dependencies: large static memory, UTF-8 locale setup.
- Risks/study notes: heavy memory footprint; aimed at performance/safety regressions, not semantics breadth.

### `sources/base-system/glibc/posix/tst-fnmatch6.c`
- Purpose/integration: regression for collating symbol handling (`bug 26620`).
- Key symbols/config: tests multi-char collating element `L·` (`L\xc2\xb7`) behavior in `[[. ... .]]`.
- Dependencies: UTF-8 locale and collation tables.
- Risks/study notes: byte-sequence correctness matters; locale-dependent.

### `sources/base-system/glibc/posix/tst-fnmatch7.c`
- Purpose/integration: regression for unterminated bracket expression handling (`bug 28792`).
- Key symbols/config: ensures fallback rescanning treats `[` as literal when bracket expression is not properly terminated.
- Dependencies: `fnmatch`, support checks.
- Risks/study notes: parser-edge-case coverage for literal/escape interplay.

### `sources/base-system/glibc/posix/tst-fork.c`
- Purpose/integration: verifies `fork` semantics for PID/PPID and shared open-file description state (offset + data visibility).
- Key symbols/config: child rewrites file contents and offset; parent confirms changed file position/content after wait.
- Dependencies: temp file creation (`mkstemp`), `fork/waitpid`, `error`.
- Risks/study notes: strong behavioral test for shared fd state across fork.

### `sources/base-system/glibc/posix/tst-gai_strerror.c`
- Purpose/integration: checks stable C-locale strings from `gai_strerror`.
- Key symbols/config: unsets `LANGUAGE`, sets locale to `C`, asserts outputs for `1`, `0`, and `EAI_OVERFLOW`.
- Dependencies: `netdb`, `support/check`.
- Risks/study notes: string expectations are locale-sensitive; forced C locale mitigates.

### `sources/base-system/glibc/posix/tst-getconf-limits.py`
- Purpose/integration: cross-validates `_POSIX*` macro constants from `<limits.h>` against `getconf -a`.
- Key symbols/config: `glibcextract.compute_macro_consts` with regex filters; `parse_getconf`; exits nonzero on mismatches/missing symbols.
- Dependencies: Python3, `glibcextract`, compiler invocation via `--cc`, external `getconf`.
- Risks/study notes: parsing assumes two-field getconf lines; toolchain/env differences can impact comparisons.

### `sources/base-system/glibc/posix/tst-getconf.sh`
- Purpose/integration: shell smoke/regression suite for many `getconf` names (system-wide and path-scoped).
- Key symbols/config: iterates large constant lists, logs output/errors to `tst-getconf.out`, tracks overall `result`.
- Dependencies: runnable `getconf` wrapper argument, POSIX shell, filesystem path `/`.
- Risks/study notes: broad but shallow (exit-code centric); local editor footer preserves executable bit.

### `sources/base-system/glibc/posix/tst-getopt-cancel.c`
- Purpose/integration: verifies `getopt`/`getopt_long` are not cancellation points even when printing errors via `fprintf`.
- Key symbols/config: macro-generated threaded drivers; issue pending cancellation before parse loop; assert loop completes then cancellation occurs at `pthread_testcancel`.
- Dependencies: pthreads, temp stderr redirection, GNU `getopt.h` first include requirement.
- Risks/study notes: careful optstring uses `+/-` to avoid argv permutation on read-only vectors.

### `sources/base-system/glibc/posix/tst-getopt_long1.c`
- Purpose/integration: checks exact ambiguity diagnostic for abbreviated long option `--on`.
- Key symbols/config: redirects `stderr` to temp file, expects `'?'` return and specific message listing candidates.
- Dependencies: `getopt_long`, temp file helper, `test-skeleton`.
- Risks/study notes: string-match is strict and locale/message-format sensitive.

### `sources/base-system/glibc/posix/tst-glob-bz30635.c`
- Purpose/integration: regression against stack overflow in `glob` with slash-heavy patterns (`BZ #30635`, `BZ #33537`).
- Key symbols/config: limits stack via `setrlimit`; tests long all-slash and `/*...sh` patterns.
- Dependencies: `glob`, `setrlimit`, support check macros.
- Risks/study notes: stack limit manipulation is platform-dependent; specifically guards recursion/stack-growth bugs.

### `sources/base-system/glibc/posix/tst-glob-tilde.c`
- Purpose/integration: fuzz-like heap safety coverage for `GLOB_TILDE` with varied sizes/flags (bugs 22320/22325/22332).
- Key symbols/config: nested loops over `GLOB_ONLYDIR/NOCHECK/MARK/NOESCAPE`, username lengths up to ~500k, size skew ±16.
- Dependencies: NSS setup (`__nss_configure_lookup`), `mtrace`, `glob`.
- Risks/study notes: high runtime/memory; intentionally broad to trigger overflow/leak edges in tilde expansion paths.

### `sources/base-system/glibc/posix/tst-glob_lstat_compat.c`
- Purpose/integration: verifies old `glob` compat symbol does not invoke `gl_lstat` under `GLOB_ALTDIRFUNC` (legacy binary compatibility).
- Key symbols/config: custom in-memory filesystem callbacks; compat symbol reference differs on alpha (`GLIBC_2_1`) vs others (`GLIBC_2_0`); asserts `stat_called=true`, `lstat_called=false`.
- Dependencies: `shlib-compat.h`, support checks.
- Risks/study notes: subtle ABI-compat test; good example of versioned-symbol validation.

### `sources/base-system/glibc/posix/tst-glob_symlinks.c`
- Purpose/integration: ensures `glob` matches valid and dangling symlinks correctly (`BZ #866`).
- Key symbols/config: prepares valid link, dangling file link, dangling dir link; tests exact/wildcard matching semantics.
- Dependencies: temp files/dirs, symlink ops, support checks.
- Risks/study notes: filesystem symlink semantics required; verifies dangling links treated as path entries, not traversal targets.

### `sources/base-system/glibc/posix/tst-gnuglob-skeleton.c`
- Purpose/integration: reusable synthetic-filesystem test template for GNU `GLOB_ALTDIRFUNC` across glob variants.
- Key symbols/config: includer must define `GLOB_FUNC/GLOB_TYPE/GLOBFREE_FUNC/DIRENT_STRUCT/STAT_STRUCT`; provides fake FS, callback ops, result comparator macro `test(...)`.
- Dependencies: glob API with alternate directory functions, support driver.
- Risks/study notes: central harness; understanding `find_file` and expected result tables is key for related tests.

### `sources/base-system/glibc/posix/tst-gnuglob.c`
- Purpose/integration: instantiates skeleton for standard `glob`/`glob_t`.
- Key symbols/config: macro bindings to non-64 interfaces.
- Dependencies: skeleton.
- Risks/study notes: pure wrapper; behavior lives in skeleton.

### `sources/base-system/glibc/posix/tst-gnuglob64-time64.c`
- Purpose/integration: additional instantiation (time64 configuration path) using `glob`/`glob_t`.
- Key symbols/config: same macro mapping as `tst-gnuglob.c`.
- Dependencies: skeleton and build-time time64 setup.
- Risks/study notes: mainly build-matrix coverage.

### `sources/base-system/glibc/posix/tst-gnuglob64.c`
- Purpose/integration: instantiates skeleton for `glob64`/`glob64_t`.
- Key symbols/config: binds to `glob64`, `globfree64`, `dirent64`, `stat64`.
- Dependencies: large-file interfaces.
- Risks/study notes: validates parity between 32/64 glob entrypoints.

### `sources/base-system/glibc/posix/tst-libc-message.c`
- Purpose/integration: internal failure-path test for `__libc_message_impl` argument limit enforcement.
- Key symbols/config: intentionally passes 8 varargs (limit is 7) and expects subprocess abort (`SIGABRT`) with exact `IOVEC_MAX_ERR_MSG` text.
- Dependencies: support subprocess capture/check APIs.
- Risks/study notes: tightly coupled to internal fatal-message contract.

### `sources/base-system/glibc/posix/tst-mmap-offset.c`
- Purpose/integration: regressions for mmap offset correctness and overflow handling (`BZ #18877`, `#21270`, `#24699`).
- Key symbols/config: `do_test_bz18877` maps high offset and writes to mapped area; `do_test_large_offset` checks huge-offset behavior via `mmap64_maximum_offset`.
- Dependencies: `mkstemp64`, `mmap64`, `mmap_info.h`, support checks.
- Risks/study notes: architecture/page-size dependent; distinguishes kernels/syscall ABIs that truncate offsets.

### `sources/base-system/glibc/posix/tst-mmap.c`
- Purpose/integration: functional and errno tests for `mmap/mmap64` alignment rules and mapped-data correctness.
- Key symbols/config: rejects non-page-aligned offsets/addresses (`EINVAL` or `ENOSYS`), then validates content mapping at page offset.
- Dependencies: temp file I/O, `sysconf(_SC_PAGESIZE)`, `test-skeleton`.
- Risks/study notes: includes legacy `ENOSYS` allowances; good baseline for API contract.

### `sources/base-system/glibc/posix/tst-nanosleep.c`
- Purpose/integration: sanity test that `nanosleep` actually delays at least requested duration.
- Key symbols/config: sleeps 1 second with `TEMP_FAILURE_RETRY`, compares `gettimeofday` before/after.
- Dependencies: time syscalls, `test-skeleton`.
- Risks/study notes: coarse timing check; may be sensitive on very abnormal clocks/schedulers.

### `sources/base-system/glibc/posix/tst-nice.c`
- Purpose/integration: regression that `nice` returns updated priority and does not clobber unrelated `errno` (`BZ #18086`).
- Key symbols/config: captures old priority via `nice(0)`, applies increment, checks monotonic increase and `errno` preservation with preset `EBADF`.
- Dependencies: `nice`, `test-skeleton`.
- Risks/study notes: assumes process not already at max nice cap for increase check.

### `sources/base-system/glibc/posix/tst-pathconf.c`
- Purpose/integration: consistency test between `pathconf` and `fpathconf` for directory vs FIFO (`_PC_PIPE_BUF`).
- Key symbols/config: creates temp directory/fifo, compares four queries: dir path/fd and fifo path/fd.
- Dependencies: filesystem creation/open, `test-skeleton` temp dir.
- Risks/study notes: focuses one key (`PIPE_BUF`), not full pathconf matrix.

### `sources/base-system/glibc/posix/tst-pcre.c`
- Purpose/integration: parser-based runner for PCRE-style regex test files using glibc POSIX regex engine.
- Key symbols/config: requires header line `# PCRE`; parses `/pattern/` (optional `i`), indented subject lines, expected captures (`n: text`) or `No match`.
- Dependencies: `regcomp/regexec`, dynamic buffers, `mtrace`.
- Risks/study notes: format-sensitive parser; validates capture text and unset groups, useful for compatibility comparisons.

### `sources/base-system/glibc/posix/tst-posix_fadvise-common.c`
- Purpose/integration: shared setup and baseline validation for `posix_fadvise` tests.
- Key symbols/config: `do_prepare` creates temp file + fifo; `do_test_common` checks `EBADF`, `EINVAL`, `ESPIPE`, and valid zero/nonzero offset-length calls.
- Dependencies: temp file helpers, `mkfifo`, `fsync`, support test driver.
- Risks/study notes: advisory semantics themselves are not performance-validated; this is API/error-path focused.

### `sources/base-system/glibc/posix/tst-posix_fadvise.c`
- Purpose/integration: plain-offset build of common `posix_fadvise` tests.
- Key symbols/config: `do_test` delegates directly to `do_test_common`.
- Dependencies: common file include.
- Risks/study notes: no extra coverage beyond shared checks.

### `sources/base-system/glibc/posix/tst-posix_fadvise64.c`
- Purpose/integration: 64-bit-offset extension of common fadvise tests.
- Key symbols/config: `_FILE_OFFSET_BITS 64`; adds negative-length `EINVAL` check and offsets beyond 32-bit range.
- Dependencies: common test + large-file types.
- Risks/study notes: targets compat ABI differences where len type/offset packing can regress.

### `sources/base-system/glibc/posix/tst-posix_spawn-fd.c`
- Purpose/integration: validates `posix_spawn_file_actions_add*` fd validation when limits are large/unbounded.
- Key symbols/config: probes `addopen/adddup2/addclose` with valid, closed-but-positive, negative, and `_SC_OPEN_MAX` boundary FDs; expects `EBADF` only for invalid numeric FDs.
- Dependencies: spawn file-actions API, rlimit/sysconf.
- Risks/study notes: clarifies API only validates descriptor number, not whether fd is open at action creation.

### `sources/base-system/glibc/posix/tst-posix_spawn-setsid.c`
- Purpose/integration: tests `POSIX_SPAWN_SETSID` attribute by respawning self and recording child SID.
- Key symbols/config: restart mode writes `getsid(0)` to pidfile; `do_test_setsid(false/true)` compares child SID to parent SID.
- Dependencies: spawn attributes, waitid, temp file, harness arg forwarding for loader/direct modes.
- Risks/study notes: robustly handles both invocation layouts; requires `POSIX_SPAWN_SETSID` support.

### `sources/base-system/glibc/posix/tst-preadwrite-common.c`
- Purpose/integration: shared helper for pread/pwrite correctness tests.
- Key symbols/config: creates temp file; `do_test_with_offset` writes known segments via `pwrite` then `pread` and `memcmp`s expected window.
- Dependencies: `test-skeleton`, temp file helper, file I/O.
- Risks/study notes: core logic reused by 32/64-bit offset variants.

### `sources/base-system/glibc/posix/tst-preadwrite.c`
- Purpose/integration: baseline `pread/pwrite` test at offset 0.
- Key symbols/config: returns failure iff `do_test_with_offset(0)` reports mismatch.
- Dependencies: common helper include.
- Risks/study notes: short sanity coverage.

### `sources/base-system/glibc/posix/tst-preadwrite64.c`
- Purpose/integration: large-file offset validation for `pread/pwrite` with `_FILE_OFFSET_BITS=64`.
- Key symbols/config: runs common test at 0 and at `UINT32_MAX+2048`, then checks `st_size >= base_offset + bytes_read`.
- Dependencies: common helper, `fstat`, 64-bit offsets.
- Risks/study notes: verifies sparse-file behavior and offset propagation past 4GB boundary.

### `sources/base-system/glibc/posix/tst-regcomp-bracket-free.c`
- Purpose/integration: fault-injection regression for regex bracket parser allocation-failure cleanup (`bug 33185`, prior double-free).
- Key symbols/config: interposes `malloc/calloc/realloc`, shared state controls failing allocation index, runs `regcomp` in isolated subprocess per injection point and expects success or `REG_ESPACE`.
- Dependencies: shared memory helpers, subprocess isolation, support checks.
- Risks/study notes: advanced memory-failure harness; strongly targets exception-safety of compiler internals.

### `sources/base-system/glibc/posix/tst-regcomp-truncated.c`
- Purpose/integration: broad fuzz-like test for truncated/partial regexes to catch over-read crashes (`bug 23578` class).
- Key symbols/config: iterates locales, syntaxes, characters, trailing fragments, embedded NUL placement; places pattern next to fault page via `support_next_to_fault`.
- Dependencies: locale/wchar conversion, GNU regex syntax globals (`re_syntax_options`), test driver utilities.
- Risks/study notes: combinatorial and potentially long-running; excellent for parser memory-safety boundary coverage.

