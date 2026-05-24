# Research: sources/base-system/findutils/tests/find/operators-wrong-with-dash.sh

Source group: `group-002094-5dbdf17aabde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/findutils/tests/find/arg-nan.sh`
- **Purpose:** Verifies numeric time/age predicates reject `NaN` with a specific diagnostic.
- **Important symbols/config:** Loops over `used amin cmin mmin atime ctime mtime`; expects empty stdout; matches stderr substring `invalid not-a-number argument`.
- **Dependencies:** Test harness (`init.sh`, `compare`, `framework_failure_`), `grep`.
- **Integration role:** Regression guard for argument parsing consistency across multiple numeric predicates.
- **Risks:** String-match is message-text sensitive (localization/wording changes can break test).
- **Study notes:** Good compact pattern for table-driven error checks.

## `sources/base-system/findutils/tests/find/debug-missing-arg.sh`
- **Purpose:** Ensures `find -D` without argument fails cleanly (historical crash regression).
- **Important symbols/config:** `returns_ 1 find -D`; expects exact diagnostic text.
- **Dependencies:** Harness helpers, `grep`.
- **Integration role:** CLI option parser hardening for debug option path.
- **Risks:** Exact English diagnostic dependency.
- **Study notes:** Directly tied to Savannah bug #52220.

## `sources/base-system/findutils/tests/find/depth-unreadable-dir.sh`
- **Purpose:** Confirms `-depth` still reports unreadable directory entry and emits permission error.
- **Important symbols/config:** `skip_if_root_`; creates `tmp/dir` with mode `0311`; expects stdout `tmp/dir` and stderr permission denied.
- **Dependencies:** `chmod`, filesystem permission semantics.
- **Integration role:** Regression for FTS traversal behavior (pre-4.7.0 bug).
- **Risks:** Error text/path quoting can vary by platform.
- **Study notes:** Strong example of stdout+stderr dual assertion.

## `sources/base-system/findutils/tests/find/exec-plus-last-file.sh`
- **Purpose:** Tests `-exec ... {} +` still invokes command for final singleton batch.
- **Important symbols/config:** Builds many files (3719) with controlled names; helper command `tstcmd` echoes args; sorts output before compare.
- **Dependencies:** `seq`, `xargs`, `sort`, shell PATH manipulation.
- **Integration role:** Regression for batching edge case in `-exec +` scheduler.
- **Risks:** Heavy setup; requires `seq`; depends on lexical sort stability (`LC_ALL=C` handled).
- **Study notes:** Also validates command-name/filename-length-triggered historical bug condition.

## `sources/base-system/findutils/tests/find/execdir-fd-leak.sh`
- **Purpose:** Checks `-execdir` does not leak directory FDs under low `ulimit -n`.
- **Important symbols/config:** Custom `test_ulimit`; opens many descriptors to validate shell limit behavior; then runs `find . -execdir cat '{}' \;` under `ulimit -n 30`.
- **Dependencies:** Functional `ulimit`, `cat`, ability to create many files.
- **Integration role:** Resource-leak regression for execution subsystem.
- **Risks:** Platform/shell-specific `ulimit` quirks; skips if limit semantics unreliable.
- **Study notes:** Good preflight checks reduce false positives.

## `sources/base-system/findutils/tests/find/files0-from.sh`
- **Purpose:** Broad conformance/regression suite for `-files0-from`.
- **Important symbols/config:** Covers missing arg, operand conflict, stdin interactions with `-ok/-okdir`, same-file stdin detection (direct/symlink `/dev/stdin`), ENOENT, unreadable file, directory read errors, empty input, invalid expression edge (`')'`), reserved-looking names (`-print` etc.), zero-length entries, non-existing listed path, repeated option precedence (last wins), recursion semantics, and large input scaling.
- **Dependencies:** `grep`, `printf`, `tr`, `tee`, `wc`, `yes`, `head`, `/dev/stdin` availability varies.
- **Integration role:** Primary behavioral safety net for option introduced in newer findutils; validates parser + traversal + IO edge behavior.
- **Risks:** Many platform-conditional branches; error-message regex sensitivity; large-input test may be slower in constrained CI.
- **Study notes:** This is one of the highest-value tests for CLI/data-path interaction correctness.

## `sources/base-system/findutils/tests/find/inode-zero.sh`
- **Purpose:** Ensures inode `0` is treated as valid by `-inum` and `%i`.
- **Important symbols/config:** Requires actual inode-0 file (`/dev/console` on Hurd); tests `-inum 0`, `-inum -1`, non-match case, and `-printf '%i'`.
- **Dependencies:** GNU `stat -c`.
- **Integration role:** Parser/comparator correctness for low-bound numeric inode values.
- **Risks:** Usually skipped on systems without inode 0 files.
- **Study notes:** Good targeted corner-case with graceful skip.

## `sources/base-system/findutils/tests/find/many-dir-entries-vs-OOM.sh`
- **Purpose:** Verifies memory usage remains bounded with very large directories.
- **Important symbols/config:** `expensive_`; creates `NFILES=200000`; checks free inodes first; baseline virtual memory from `get_min_ulimit_v_`; allows +35MiB headroom.
- **Dependencies:** `seq`, `xargs`, `df -i`/`stat -f`, functional `ulimit -v`.
- **Integration role:** Performance/regression guard against OOM-prone directory handling (Savannah #34079).
- **Risks:** Expensive and environment-sensitive (inode count, shell ulimit support).
- **Study notes:** Uses relative-threshold strategy (baseline + margin) instead of absolute memory target.

## `sources/base-system/findutils/tests/find/mount-vs-xdev-bind.sh`
- **Purpose:** Validates `-mount`/`-xdev` behavior on bind mounts (same device ID).
- **Important symbols/config:** `require_root_`; bind-mount directory and regular file; expects both options not to suppress results.
- **Dependencies:** `mount --bind`, `umount`, root privileges.
- **Integration role:** Traversal boundary semantics for mount-point logic vs device-id logic.
- **Risks:** Cleanup reliability critical; mount feature availability varies.
- **Study notes:** Distinguishes “is mount point” from “different st_dev”.

## `sources/base-system/findutils/tests/find/mount-vs-xdev-other-fs.sh`
- **Purpose:** Exercises behavior across truly different filesystem plus bind-mounted file back into cwd FS.
- **Important symbols/config:** Creates ext2 loop image (`dd`, `mkfs`, `mount -oloop`), then checks:
  - `file` inside mounted FS found only without `-mount/-xdev`.
  - bind-mounted `mnt/file -> mntf` found by default and `-xdev`, but skipped by `-mount`.
- **Dependencies:** Root, loop mount support, ext2 tooling.
- **Integration role:** High-signal semantics test for distinction between crossing device boundary and crossing mount boundary.
- **Risks:** Heavy platform assumptions; cleanup function correctness is essential.
- **Study notes:** Complements bind-only test with real foreign filesystem.

## `sources/base-system/findutils/tests/find/mount-vs-xdev.sh`
- **Purpose:** Basic host-mounted-path behavior test for `-mount` vs `-xdev` at `/` depth 1.
- **Important symbols/config:** Requires GNU `df`; discovers candidate mountpoint among `/dev /home /proc /run /tmp`; asserts `-mount` skips mounted entry while `-xdev` prints it.
- **Dependencies:** GNU `df` format, presence of suitable mount layout.
- **Integration role:** Lightweight environment-derived sanity check for option semantics.
- **Risks:** Potential assertion bug: final compare in `-mount -xdev` block compares `out-m` instead of `out-mx`, reducing coverage for combined-options output file.
- **Study notes:** Good candidate for future cleanup to avoid latent false pass.

## `sources/base-system/findutils/tests/find/name-lbracket-literal.sh`
- **Purpose:** Ensures `-name '['` treats `[` literally (no malformed glob-class handling).
- **Important symbols/config:** Creates file named `[` and expects match `./[`.
- **Dependencies:** Filesystem allowing bracket in filenames.
- **Integration role:** Parser/glob edge-case regression (Savannah #32043).
- **Risks:** Minimal; very stable.
- **Study notes:** Tiny but effective historical bug pin.

## `sources/base-system/findutils/tests/find/name-slash.sh`
- **Purpose:** Validates `-name` when pattern contains `/`, including warning behavior and POSIX mode.
- **Important symbols/config:** Uses `find_emits_warnings_`; checks warning in default mode, silence under `POSIXLY_CORRECT=1` and `-nowarn`; special-case `-name '/'` on root with no warning.
- **Dependencies:** Harness warning-detection helper.
- **Integration role:** User-facing diagnostics policy + POSIX-compat behavior.
- **Risks:** Warning text regex can drift.
- **Study notes:** Captures both semantic result (no matches) and warning policy differences.

## `sources/base-system/findutils/tests/find/newer.sh`
- **Purpose:** Tests `-anewer`, `-cnewer`, `-newer`, and `-newerXY` family (excluding birthtime).
- **Important symbols/config:** Creates ordered timestamps via `touch` + `sleep`; expects only `file3` newer than `file2`; optionally tests timestamp-string forms via `stat -c '%y'`.
- **Dependencies:** `sleep`, GNU-like `stat`.
- **Integration role:** Time-comparison predicate correctness across variants.
- **Risks:** Timestamp precision and clock granularity; partial skip if timestamp extraction unavailable.
- **Study notes:** Practical workaround for ctime immutability of `touch -t`.

## `sources/base-system/findutils/tests/find/operators-wrong-with-dash.sh`
- **Purpose:** Confirms deprecated dashed operator forms (`-(`, `-!`, `-,`, `-)`) now emit warnings.
- **Important symbols/config:** Hardcoded expected stderr with four warning lines; runs a composed expression using dashed operators.
- **Dependencies:** Exact warning wording/order.
- **Integration role:** Compatibility/deprecation behavior enforcement (4.11 transition).
- **Risks:** Brittle to warning-text changes and ordering.
- **Study notes:** Useful for controlled migration messaging.

## `sources/base-system/findutils/tests/find/opt-numeric-arg.sh`
- **Purpose:** Verifies missing/non-numeric argument diagnostics for numeric options.
- **Important symbols/config:** Iterates over `-inum -links -uid -gid`; expects exit 1, empty stdout, and corresponding stderr phrases.
- **Dependencies:** Harness + `grep`.
- **Integration role:** Shared numeric-option parser validation.
- **Risks:** Diagnostic text dependency.
- **Study notes:** Compact matrix test; complements `arg-nan.sh` scope.

## `sources/base-system/findutils/tests/find/printf_escape_c.sh`
- **Purpose:** Tests `-printf` `\c` behavior (terminate output from that format).
- **Important symbols/config:** Sequence of `-printf`, `-exec printf`, `-printf` should yield `hello^.^world`.
- **Dependencies:** External `printf` in `-exec`.
- **Integration role:** Formatting engine escape semantics.
- **Risks:** Subtle if implementation changes `\c` semantics.
- **Study notes:** Combines action sequencing to prove truncation effect.

## `sources/base-system/findutils/tests/find/printf_escapechars.sh`
- **Purpose:** Verifies octal and standard escapes in `-printf`, and unknown escape warning.
- **Important symbols/config:** Generates expected `od -t o1` dump; normalizes `od` spacing differences; checks stderr contains normalized `warning: unrecognized escape`.
- **Dependencies:** `od`, `sed`.
- **Integration role:** Output formatter correctness across control characters and diagnostics.
- **Risks:** Cross-platform `od` output differences mitigated but still somewhat format-dependent.
- **Study notes:** Strong binary-level validation approach.

## `sources/base-system/findutils/tests/find/printf_inode.sh`
- **Purpose:** Ensures `find -printf %i` agrees with `ls -i`.
- **Important symbols/config:** `make_canonical` normalizes spacing; compares `ls -i file` vs `find file -printf '%i_%p\n'`.
- **Dependencies:** `ls`, `sed`.
- **Integration role:** Inode formatter consistency and portability normalization.
- **Risks:** Depends on canonicalization assumptions for exotic `ls` output.
- **Study notes:** Good example of compatibility normalization before compare.

## `sources/base-system/findutils/tests/find/readdir_race.sh`
- **Purpose:** Validates `-ignore_readdir_race` suppresses errors during concurrent create/remove races.
- **Important symbols/config:** Background loop `mkdir/rmdir testdir/foo`; runs `find ... -ignore_readdir_race -ls` 1000 times; expects no stderr and enough output lines.
- **Dependencies:** `seq`, job control, cleanup hook.
- **Integration role:** Race-tolerance regression test for directory scanning.
- **Risks:** Timing-sensitive; can be flaky on very slow or unusual FS if race shape differs.
- **Study notes:** High practical value for noisy production environments.

## `sources/base-system/findutils/tests/find/refuse-noop.sh`
- **Purpose:** Ensures internal pseudo-options `-noop`/`---noop` are rejected, not crashed.
- **Important symbols/config:** Loops over `noop` and `--noop`; checks exit 1, empty stdout, `unknown predicate` stderr.
- **Dependencies:** Harness + regex grep.
- **Integration role:** Input hardening against internal/debug artifacts (historical core dump regression).
- **Risks:** Diagnostic text regex sensitivity.
- **Study notes:** Clear regression pin for Savannah #48180.

## `sources/base-system/findutils/tests/find/sv-bug-66365-exec.sh`
- **Purpose:** Confirms `-exec ... +` treats `+` as terminator only when directly after `{}`.
- **Important symbols/config:** `-exec echo x{} + \;` should output literal plus in args (`x. +`), not terminate early.
- **Dependencies:** Shell escaping of `\;`.
- **Integration role:** Parser correctness for `-exec` terminator grammar.
- **Risks:** Very small test, but tightly scoped.
- **Study notes:** Directly captures Savannah #66365 semantics.

## `sources/base-system/findutils/tests/find/type_list.sh`
- **Purpose:** Exhaustive validation of comma-separated lists for `-type/-xtype`, including negative syntax cases and positive matching across file types.
- **Important symbols/config:** Detects supported type letters (`l,p,s,D`); synthesizes test corpus (`reg/dir/blk/chr/fifo/sock/symlinks/dangling`); checks errors for empty/non-separated/unterminated/duplicate lists; validates multi-type matches, `-xtype` semantics, negation, full-list coverage.
- **Dependencies:** `mknod`, optional `mkfifo`, `perl`/`python`/`nc`/`netcat`/`socat` for socket creation, symlink support.
- **Integration role:** Core parser and evaluator coverage for type-list feature, including portability branches.
- **Risks:** Environment variance is high (tools, privileges, supported file types); optional paths may reduce coverage.
- **Study notes:** One of the most comprehensive behavior matrices in this batch.

## `sources/base-system/findutils/tests/find/used.sh`
- **Purpose:** Verifies `-used` day-difference semantics (atime minus ctime) for `<`, exact, and `+` ranges.
- **Important symbols/config:** Finds GNU-like `date` and `stat`; creates files with future atime offsets (10/20/30/40 days), validates offsets numerically, then checks expected match table for many `-used` arguments.
- **Dependencies:** GNU date/stat features (`-d`, `-c %X/%Z`), timestamp behavior allowing future atime.
- **Integration role:** Numeric time predicate correctness across sign/prefix modes.
- **Risks:** Platform/date utility differences; filesystem timestamp semantics may force skip.
- **Study notes:** Very explicit expected matrix; useful reference for interpreting `-used`.

## `sources/base-system/findutils/tests/find/user-group-max.sh`
- **Purpose:** Confirms `-user/-group` accept values up to `uid_t/gid_t` max and reject overflow.
- **Important symbols/config:** Uses `getlimits_` to source `UID_T_MAX`, `GID_T_MAX`, and overflow sentinels; expects success at max, failure with precise invalid-argument diagnostics above max.
- **Dependencies:** Harness limit-detection helper; stderr normalization via `sed`.
- **Integration role:** Numeric parsing boundary test for identity predicates (post-4.9 fix area).
- **Risks:** Depends on helper correctness and message wording.
- **Study notes:** Strong boundary-value test; important for 32-bit/64-bit portability.

