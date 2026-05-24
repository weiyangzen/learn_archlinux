# Research: sources/base-system/util-linux/tests/ts/misc/canonicalize

Source group: `group-009475-aaeb41bcb454`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/misc/boilerplate`
- **Purpose**: Smoke-test the `TS_HELPER_BOILERPLATE` helper for normal execution and `--help` behavior.
- **Important symbols/config**: `TS_TOPDIR`, `TS_DESC="Documentation/boilerplate"`, `TS_HELPER_BOILERPLATE`, `TS_OUTPUT`, `TS_ERRLOG`; subtests: `exec`, `help`; explicit `ret=$?` capture.
- **Dependencies**: `functions.sh` test harness (`ts_init`, `ts_check_test_command`, `ts_init_subtest`, `ts_finalize_subtest`, `ts_finalize`).
- **Integration role**: Validates documentation/example boilerplate helper remains runnable and exposes help text in CI.
- **Risks**: Only records return code/output; no strict semantic assertions here, so subtle regressions may pass if golden output is broad.
- **Study notes**: Good reference for minimal TS subtest pattern and return-code logging convention.

## `sources/base-system/util-linux/tests/ts/misc/canonicalize`
- **Purpose**: Verify canonicalization behavior across privilege contexts (root vs dropped privileges), including symlink traversal with restricted directories.
- **Important symbols/config**: `ts_skip_nonroot`; required tools `getent`, `mount`, `umount`, `setpriv`, `TS_HELPER_CANONICALIZE`; tmpfs mount at `TS_MOUNTPOINT`; SUID setup via `chmod u+s`; subtests `root-user`, `non-root-user`.
- **Dependencies**: Linux `/proc/filesystems`, tmpfs support, root permissions, existence of `nobody`, `setpriv`, POSIX file perms/symlinks.
- **Integration role**: Exercises security-sensitive path canonicalization behavior under real filesystem and privilege transitions.
- **Risks**: Environment-sensitive (missing `nobody`, mount/SUID restrictions, container policies) can cause skips; test primarily output-driven via helper and `sed` path normalization.
- **Study notes**: Useful for understanding expected behavior when canonicalizing paths that cross symlinks into unreadable directories as non-root.

## `sources/base-system/util-linux/tests/ts/misc/colors`
- **Purpose**: Ensure color-name handling works for all entries in util-linux color table.
- **Important symbols/config**: `SRC="${top_srcdir}/lib/color-names.c"`; AWK parser extracts names from `basic_schemes[]`; helper invocation `--mode always --color "$color"`.
- **Dependencies**: `TS_HELPER_COLORS`, `awk`, source layout containing `lib/color-names.c`.
- **Integration role**: Couples runtime color helper coverage to compile-time color-name list, reducing drift between definitions and parser behavior.
- **Risks**: Fragile against structural refactors of `color-names.c` array formatting; test validates execution, not necessarily exact ANSI sequence correctness.
- **Study notes**: Demonstrates pattern of deriving test vectors directly from source metadata.

## `sources/base-system/util-linux/tests/ts/misc/configs`
- **Purpose**: Validate config file discovery/precedence/masking/sorting across `/etc`, `/run`, `/usr`-style roots and optional project subdir.
- **Important symbols/config**: `TS_HELPER_CONFIGS`; synthetic roots under `$TS_OUTDIR`; subtests: `main-etc`, `main-usr`, `dropin-etc`, `dropin-usr`, `combined`, `masking`, `no-project`, `sorting`; path redaction with `sed s|$TESTDIR|@TESTDIR@|g`.
- **Dependencies**: `TS_HELPER_SYSINFO scandirat-ok`, `find`, filesystem operations.
- **Integration role**: Broad behavioral contract test for config resolution logic (main file fallback, drop-in layering, same-basename masking, lexical ordering).
- **Risks**: Assertions rely on expected output snapshots elsewhere; if ordering semantics change intentionally, many subtests will churn; dependent on scandirat capability.
- **Study notes**: Strong map of intended precedence rules; especially `combined`, `masking`, and `sorting` encode policy details worth consulting before modifying config loader code.

## `sources/base-system/util-linux/tests/ts/misc/mbsencode`
- **Purpose**: Test multibyte-string encoding/sanitization for ASCII, Unicode, and invalid byte sequences under different locale and widechar support.
- **Important symbols/config**: `TS_KNOWN_FAIL="yes"`; `STRINGS` corpus includes valid/invalid UTF-8-ish bytes; widechar detection via `config.h` `HAVE_WIDECHAR`; subtests `safe-ascii`, `invalid-ascii`, `safe-utf8`, `invalid-utf8`; locale override `LC_ALL=C.UTF-8`.
- **Dependencies**: `TS_HELPER_MBSENCODE`, `grep`, build-time `config.h`, locale availability.
- **Integration role**: Guards libc/locale-sensitive string sanitation paths and documents expected instability across platforms.
- **Risks**: Marked known-fail and platform-sensitive, so signal quality can be weaker; locale differences may hide or trigger behavior changes.
- **Study notes**: Key file for portability analysis around wide-char and locale handling in string utilities.

## `sources/base-system/util-linux/tests/ts/misc/optstr`
- **Purpose**: Exercise option-string parsing for commas, quoted values, empty segments, and keys containing path-like commas.
- **Important symbols/config**: Single call to `TS_HELPER_STRUTILS --optstr` with dense edge-case payload.
- **Dependencies**: `TS_HELPER_STRUTILS`, harness basics.
- **Integration role**: Compact regression case for parser tokenization/quoting edge behavior.
- **Risks**: Single-vector test may miss broader grammar regressions; depends on golden output strictness for value.
- **Study notes**: Good seed input when expanding parser fuzz/coverage.

## `sources/base-system/util-linux/tests/ts/misc/strtobool`
- **Purpose**: Validate boolean string conversion across accepted true/false aliases and case-insensitive variants.
- **Important symbols/config**: `TS_HELPER_STRUTILS --strtobool`; true set includes `1,y,t,yes,true,on,enable`; false set includes `0,no,not,false,off,disable`; mixed-case checks (`YES`, `True`, `OFF`, etc.).
- **Dependencies**: `TS_HELPER_STRUTILS`.
- **Integration role**: Defines accepted lexical contract for bool parsing in strutils helpers.
- **Risks**: No explicit negative/invalid-input cases here, so rejection behavior for unknown tokens is not covered in this script.
- **Study notes**: Presence of `not` as false alias is notable and may surprise callers; keep compatibility in mind when changing parser rules.

## `sources/base-system/util-linux/tests/ts/misc/strtosize`
- **Purpose**: Test size-string parsing over numeric bounds, binary/decimal suffixes, whitespace anomalies, empty input, and hex values.
- **Important symbols/config**: `TS_HELPER_STRUTILS --size`; includes `-1`, max `18446744073709551615`, suffixes (`K`, `KiB`, `KB`, ... `EiB`), blank/space-prefixed/suffixed strings, and hex (`0x0a`, `0xff00`, `0x80000000`).
- **Dependencies**: `TS_HELPER_STRUTILS`.
- **Integration role**: Regression net for conversion edge cases likely shared by size-parsing consumers across util-linux.
- **Risks**: Behavior around overflow/sign/whitespace can be libc or implementation sensitive; script logs outputs but internal errno/path validation depends on expected-output harness.
- **Study notes**: High-value file when altering numeric parsing because it captures both accepted syntax breadth and boundary stress.

## `sources/base-system/util-linux/tests/ts/misc/time_t`
- **Purpose**: Check runtime `time_t` size policy, skipping when 32-bit time is explicitly allowed.
- **Important symbols/config**: `TS_DESC="time_t size"`, `TS_HELPER_SYSINFO 'sz(time_t)'`, guard `UL_ALLOW_32BIT_TIME`.
- **Dependencies**: `TS_HELPER_SYSINFO`, environment variable policy toggle.
- **Integration role**: Lightweight ABI/portability guard related to Y2038 readiness expectations.
- **Risks**: Purely observational in this script; pass/fail semantics rely on external expected output and env policy.
- **Study notes**: Indicates test suite supports intentional 32-bit-time environments via opt-out variable rather than hard failure.

