# Research: sources/base-system/coreutils/tests/dd/fail-ftruncate-fstat.sh

Source group: `group-001183-03909dbbded9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `ascii.sh`
- **Purpose:** Verifies `dd conv=ascii` EBCDIC→ASCII translation, including fixed-length record handling (`cbs=4`) and trailing-space trimming behavior.
- **Important symbols/config:** Builds `in` from explicit octal bytes plus `0..255`; builds `exp` as exact expected converted stream; runs `dd if=in of=out conv=ascii cbs=4`.
- **Dependencies:** `tests/init.sh` helpers (`framework_failure_`, `compare`, `Exit`), `printf`, `seq`, `od`.
- **Integration role:** Regression guard for conversion table correctness and record conversion semantics.
- **Risks:** Highly byte-exact; locale/`printf`/shell octal handling differences could break expectations; failure dump relies on `od`.
- **Study notes:** Useful as canonical expected mapping fixture for `conv=ascii` behavior.

## `bytes.sh`
- **Purpose:** Tests byte-suffixed operands and byte-mode flags (`count_bytes`, `skip_bytes`, `seek_bytes`) plus numeric multiplier parsing.
- **Important symbols/config:** Loops over equivalent syntaxes (`count=14B` vs `count=14 iflag=count_bytes`, etc.); validates output patterns and truncation side effects.
- **Dependencies:** `dd`, `truncate`, `returns_`, shell `case`, `ulimit`.
- **Integration role:** Ensures parser and operand semantics stay consistent across legacy/new spellings.
- **Risks:** Stack-limit test (`ulimit -s 256`) and extreme multiplier chains can be platform-dependent.
- **Study notes:** Good map of accepted/rejected integer grammar (`1Bx8` valid; `1x`, `B1`, `1xx1` invalid).

## `conv-case.sh`
- **Purpose:** Validates `conv=lcase`/`conv=ucase` for ASCII and (conditionally) ISO-8859-1 single-byte locale.
- **Important symbols/config:** Uses `LC_ALL=en_US.iso8859-1`; verifies both no-op case and actual conversion, including `é/É`.
- **Dependencies:** `locale charmap`, `sed`, `cmp`, test harness.
- **Integration role:** Coverage for locale-aware case conversion in `dd`.
- **Risks:** Locale availability varies; test intentionally gates behavior if ISO-8859-1 not active.
- **Study notes:** Confirms conversion is not ASCII-only when single-byte locale tables are available.

## `direct.sh`
- **Purpose:** Exercises `iflag=direct` and `oflag=direct` operation on aligned and non-aligned sizes.
- **Important symbols/config:** Probes support via 8192-byte file; then tests 511/8191/8193-byte inputs with direct I/O.
- **Dependencies:** `truncate`, `dd`, `skip_`.
- **Integration role:** Validates O_DIRECT integration and fallback skip on unsupported filesystems.
- **Risks:** O_DIRECT constraints differ by FS/kernel; expected skip is common.
- **Study notes:** Confirms `dd` handles edge-size direct reads/writes without crashing.

## `fail-ftruncate-fstat.sh`
- **Purpose:** Regression test that `dd` aborts when `ftruncate`/`fstat` fail, instead of continuing copy.
- **Important symbols/config:** Builds preload shim (`k.so`) overriding `ftruncate`/`fstat` to return `EPERM`; checks error text and unchanged output file.
- **Dependencies:** `require_gcc_shared_`, `LD_PRELOAD`, `gcc_shared_`, `yes/head/tr`.
- **Integration role:** Guards a documented bug window (coreutils 9.1–9.9 continuation after failure).
- **Risks:** Preload mechanics can fail in constrained envs; test self-detects via marker files `x`,`y`.
- **Study notes:** Strong negative-path test for write-path error propagation and exit code correctness.

## `misc.sh`
- **Purpose:** Broad behavioral matrix for option parsing (`--`), `status=` precedence, multiple flags, warnings, and device edge cases.
- **Important symbols/config:** Tests `iflag/oflag` variants (`nofollow`, `directory`, `noatime`, `nolinks`), `iflag=fullblock`, ambiguous `0x` multiplier warning, `/dev/tty` write.
- **Dependencies:** `ls --full-time`, `sleep`, `returns_`, `compare`, system special files.
- **Integration role:** Catch-all regression suite for miscellaneous semantics not isolated elsewhere.
- **Risks:** OS/filesystem behavior differs (noatime ignored silently, device node semantics); includes warning-path (`warn=77`) not hard fail.
- **Study notes:** Useful for understanding precedence rules (later `status=` wins) and legacy numeric parsing diagnostics.

## `no-allocate.sh`
- **Purpose:** Ensures `dd` avoids unnecessary allocations and fails cleanly under constrained virtual memory.
- **Important symbols/config:** Measures baseline VM need (`get_min_ulimit_v_`), applies `ulimit -v`, tests huge `bs`, overflow, and `count=0` no-allocation paths.
- **Dependencies:** `getlimits_`, `timeout`, FIFO (`mkfifo`) tests, `SSIZE_MAX`, `SIZE_OFLOW`.
- **Integration role:** Performance/safety guard against pathological allocation behavior.
- **Risks:** Sensitive to ASAN, shell `ulimit`, timing/FIFO interactions.
- **Study notes:** `check_dd_seek_alloc` captures nuanced rule: non-seekable direction may require buffer to emulate seek.

## `nocache.sh`
- **Purpose:** Validates `iflag/oflag=nocache` semantics and documented usage patterns.
- **Important symbols/config:** Asserts invalid combinations (`nocache,direct`), pipe misuse failure, whole-file and partial cache-drop paths.
- **Dependencies:** `posix_fadvise` support on FS, `warn_`/`skip` gating, `conv=fdatasync`.
- **Integration role:** Functional coverage for cache-dropping feature and argument validation.
- **Risks:** FS support variability; test intentionally skips partial suite when advisory calls unsupported.
- **Study notes:** Distinguishes “should not call fadvise” null-I/O case from active file operations.

## `nocache_eof.sh`
- **Purpose:** Checks when `dd` issues `POSIX_FADV_DONTNEED` to EOF (`len=0`) versus bounded ranges.
- **Important symbols/config:** Uses `strace -e fadvise64,fadvise64_64`; helper `advised_to_eof` greps `', 0, POSIX_FADV_DONTNEED'`.
- **Dependencies:** `require_strace_`, FS support for `posix_fadvise`, optional O_DIRECT behavior.
- **Integration role:** Behavioral regression around advisory offset/length calculations.
- **Risks:** Syscall naming/format differs by platform; page-size and FS/O_DIRECT constraints cause skips/warnings.
- **Study notes:** Includes sub-page offset case (`oseek=512B`) to verify page-aligned advisory behavior.

## `nocache_fail.sh`
- **Purpose:** Verifies `dd` treats `posix_fadvise` failure return codes as hard errors.
- **Important symbols/config:** LD_PRELOAD shim returns `ENOTSUP` from `posix_fadvise`; expects diagnostic and exit status 1.
- **Dependencies:** Shared-library build support, preload support.
- **Integration role:** Regression for pre-v9.7 bug where return value checking was incorrect.
- **Risks:** Preload unsupported environments; test checks marker file to avoid false failures.
- **Study notes:** Focuses on non-`errno` style API contract (function return value carries error).

## `not-rewound.sh`
- **Purpose:** Ensures sequential `dd` invocations sharing stdin FD consume from current offset, not rewound state.
- **Important symbols/config:** `(dd skip=1 count=1 bs=1; dd skip=1 bs=1) < in` expects `bde`.
- **Dependencies:** Basic shell redirection/pipe semantics.
- **Integration role:** Guards FD-position correctness across multiple `dd` reads.
- **Risks:** Minimal; mostly shell/stdio behavior.
- **Study notes:** Compact demonstration of skip semantics relative to existing file position.

## `partial-write.sh`
- **Purpose:** Confirms partial write conditions are diagnosed correctly under file-size limits.
- **Important symbols/config:** Uses `ulimit -f 1024`, ignores `SIGXFSZ`, writes two 768K blocks, expects `+1 records out` when partial write occurs.
- **Dependencies:** Shell `ulimit`, signal trapping, FS enforcement of RLIMIT_FSIZE.
- **Integration role:** Error-reporting and accounting regression for partial-output scenarios.
- **Risks:** Some systems disallow all writes or don’t enforce limit as expected; script skips accordingly.
- **Study notes:** Distinguishes pass/fail/skip via return code and observed file contents.

## `reblock.sh`
- **Purpose:** Tests reblocking behavior (`ibs`/`obs`) versus `bs=` override.
- **Important symbols/config:** FIFO + delayed producer to force short reads; compares status lines for reblocked vs non-reblocked outcomes.
- **Dependencies:** `mkfifo_or_skip_`, `retry_delay_`, `sed`.
- **Integration role:** Validates nuanced buffering/record accounting logic in data path.
- **Risks:** Timing-sensitive; mitigated with retries and delays.
- **Study notes:** Demonstrates rule: explicit `bs=N` supersedes separate `ibs`/`obs` settings.

## `skip-seek-past-dev.sh`
- **Purpose:** Ensures immediate diagnostics when skipping/seeking past block device bounds.
- **Important symbols/config:** Requires root/local dir; computes device size via `blockdev --getsize64`; tests `skip` on input device and `seek` on output device with `count=0`.
- **Dependencies:** `require_root_`, `require_local_dir_`, `df`, `blockdev`, `expr`, `timeout`.
- **Integration role:** Boundary-check regression for device-backed I/O.
- **Risks:** Device topology/tool availability differ; privileged test.
- **Study notes:** Verifies both error text and final stats lines are emitted.

## `skip-seek-past-file.sh`
- **Purpose:** Tests diagnostics for excessive `skip` on files/pipes and large-offset overflow handling.
- **Important symbols/config:** Uses small file fixture, checks warning text for over-skip, tests `OFF_T_OFLOW`, and platform-dependent `lseek(>max)` behavior.
- **Dependencies:** `require_sparse_support_`, `getlimits_`, `truncate`, locale forced to `C`.
- **Integration role:** Cross-platform guard for skip/seek boundary and integer parsing semantics.
- **Risks:** Kernel/FS differences around max file size and `lseek` error model.
- **Study notes:** Separates “invalid number” parse failures from runtime “cannot skip” failures.

## `skip-seek.pl`
- **Purpose:** Perl harness-driven functional tests for `skip`/`seek`/`iseek`/`oseek`, `conv=notrunc`, and block/sync interactions.
- **Important symbols/config:** Declarative `@Tests` with input fixtures, expected stdout/stderr, and post-write file comparisons.
- **Dependencies:** Coreutils Perl test framework `run_tests`, C locale env.
- **Integration role:** Table-driven regression coverage for combined option interactions.
- **Risks:** Depends on harness behavior (`@AUX@`, redirection token parsing).
- **Study notes:** Includes historical bug references that explain why each case exists.

## `skip-seek2.sh`
- **Purpose:** Demonstrates sub-block skipping pattern (initial byte skip command then larger-block copy).
- **Important symbols/config:** Two pipelines using `(dd bs=1 skip=3 count=0 && dd bs=5 [count=2])`.
- **Dependencies:** Shell grouping and redirected stdin.
- **Integration role:** Practical regression/example for chained `dd` usage with preserved FD offsets.
- **Risks:** Minimal; mostly behavioral documentation encoded as test.
- **Study notes:** Clear example of combining fine-grained seek with throughput-oriented block size.

## `sparse.sh`
- **Purpose:** Validates `conv=sparse` correctness, interactions (`append`, `notrunc`), fallback path, and block-size sensitivity.
- **Important symbols/config:** Uses `stat`, `du`, `sync`, controlled 3MiB fixture with 1MiB zero region; checks allocation thresholds.
- **Dependencies:** Sparse-file support, local FS behavior, potential `very_expensive_` gate.
- **Integration role:** Ensures sparse optimization doesn’t corrupt content and behaves predictably across modes.
- **Risks:** Allocation reporting flaky on NFS/BTRFS/ZFS and delayed metadata updates; includes guards.
- **Study notes:** Highlights output-block-size-driven hole creation rule, not just input zero detection.

## `stats.sh`
- **Purpose:** Tests progress/stat output on `SIGINFO`/`SIGUSR1` and `status=progress`.
- **Important symbols/config:** Chooses signal dynamically, installs trap to avoid race, uses FIFO to exercise open-blocking case, floods signals, verifies final byte-count line.
- **Dependencies:** `require_trap_signame_`, `kill`, `mkfifo`, `retry_delay_`.
- **Integration role:** Regression for async status reporting and signal-handler robustness.
- **Risks:** Timing/race sensitive; mitigated by traps, loops, and retries.
- **Study notes:** Also checks that progress line uses singular wording (“byte copied”) while final summary uses plural form.

## `stderr.sh`
- **Purpose:** Ensures `dd` detects stderr write failures and returns failure when diagnostics cannot be written.
- **Important symbols/config:** Closed `stderr` and `/dev/full` scenarios; control case `dd --help` should succeed with closed stderr since no diagnostic output.
- **Dependencies:** Writable `/dev/stderr` and `/dev/full` checks, `returns_`.
- **Integration role:** Robustness for error-reporting channel failures.
- **Risks:** Some systems’ `2>&-` semantics or special devices differ; tests are conditional.
- **Study notes:** Regression target includes historical 6.11–7.5 behavior.

## `unblock-sync.sh`
- **Purpose:** Verifies `conv=unblock,sync` record conversion behavior.
- **Important symbols/config:** `cbs=4 ibs=4 conv=unblock,sync` on `000100020003xx`; expected newline-separated output with padded handling.
- **Dependencies:** `printf`, `compare`.
- **Integration role:** Focused conversion-mode regression.
- **Risks:** Low; deterministic transformation.
- **Study notes:** Good minimal specimen for unblock+sync combined semantics.

## `unblock.pl`
- **Purpose:** Table-driven exercise of `conv=unblock` whitespace/newline edge cases.
- **Important symbols/config:** Shared args (`cbs=3 conv=unblock status=noxfer`), multiple tiny input/output pairs, stderr normalization via regex substitution.
- **Dependencies:** Perl `run_tests` harness, forced C locale.
- **Integration role:** Fine-grained behavioral spec for trimming/padding/newline conversion.
- **Risks:** Harness regex assumptions; otherwise deterministic.
- **Study notes:** Compact corpus for understanding subtle trailing-space handling in unblock mode.

