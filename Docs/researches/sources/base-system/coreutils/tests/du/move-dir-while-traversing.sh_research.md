# Research: sources/base-system/coreutils/tests/du/move-dir-while-traversing.sh

Source group: `group-001185-5e420815e50a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/du/2g.sh`
- **Purpose:** Regression test that `du` handles a 2 GiB file (2^31 bytes) without overflow in block accounting.
- **Important symbols/config:** `very_expensive_`; free-space gate via `df -k --output=avail`; `min_kb=3000000`; fallback file creation loop if `fallocate` fails; `sync $big`; output normalization with `sed`.
- **Dependencies:** `tests/init.sh` helpers, `du`, `df`, `fallocate` (optional), `seq`, `printf`, `sync`, `sed`.
- **Integration role:** Validates large-file size math and filesystem allocation reporting in `du -k`.
- **Risks:** Expensive disk/time; async allocation behavior (e.g., BTRFS) can cause flakiness without `sync`; remote FS avoided explicitly.
- **Study notes:** Test accepts approximate 2M KB range, not exact blocks, to stay portable across filesystems.

### `sources/base-system/coreutils/tests/du/8gb.sh`
- **Purpose:** Confirms `du` uses wide types for large sizes/sums (8 GiB sparse file).
- **Important symbols/config:** `require_sparse_support_`; `timeout 10 dd bs=1 seek=8G`; explicit skip for 32-bit offset FS; sanity check for buggy `ftruncate` returning size 0.
- **Dependencies:** `dd`, `ls -gG`, `du -ab`, test harness helpers.
- **Integration role:** Guards against regressions where large sparse file reports as zero or truncates.
- **Risks:** Platform-specific `dd`/NFS behavior; relies on sparse support and large-file offsets.
- **Study notes:** Expected output is exact apparent bytes `8589934592	big`.

### `sources/base-system/coreutils/tests/du/apparent.sh`
- **Purpose:** Verifies equivalence of `-b`, `-A -B 1`, and `--apparent-size --block-size 1`.
- **Important symbols/config:** Builds `d/1..100` small files; compares sum of separate-file output vs aggregate directory output via `$AWK`.
- **Dependencies:** `seq`, `du`, `awk`.
- **Integration role:** Ensures option alias consistency and correct apparent-size summation semantics.
- **Risks:** Minimal; depends on stable arithmetic parsing by AWK.
- **Study notes:** Checks arithmetic equivalence, not exact per-file block values.

### `sources/base-system/coreutils/tests/du/basic.sh`
- **Purpose:** Baseline accounting checks for `du -a`, `-S`, `-s` against `stat`-derived block totals.
- **Important symbols/config:** Uses `B=$(stat --format=%B ...)` and `%b` block counts; computes expected totals with `expr`; second phase guarded by local FS and non-ZFS.
- **Dependencies:** `stat`, `expr`, `sort`, `df -T -t zfs`, harness helpers.
- **Integration role:** Core correctness validation for recursive/summarized/separate-dir behavior.
- **Risks:** FS-dependent allocation quirks; explicitly skips known intermittent ZFS/local+remote mismatches.
- **Study notes:** Good reference for how `du` counts directory entries plus children under different flags.

### `sources/base-system/coreutils/tests/du/bigtime.sh`
- **Purpose:** Exercises `du --time` with extreme timestamp (`2^63-1`).
- **Important symbols/config:** `bignum=9223372036854775807`; probes multiple FS roots (`./`, `/tmp`, `/dev/shm`); normalizes size field to `0`; expects specific out-of-range warning.
- **Dependencies:** `touch -d @...`, `ls -l`, `du --time`, locale/timezone forced to `C`/`UTC0`.
- **Integration role:** Validates robust timestamp formatting/error behavior at time_t boundaries.
- **Risks:** Highly platform/FS/localtime dependent; has multiple warning paths.
- **Study notes:** Output contract includes both data line and diagnostic line.

### `sources/base-system/coreutils/tests/du/bind-mount-dir-cycle-v2.sh`
- **Purpose:** Ensures `du` handles nested bind-mount directory cycles.
- **Important symbols/config:** `require_root_`; `mount --bind a a/b/c`; cleanup unmount; strips numeric column before compare.
- **Dependencies:** Root privileges, Linux `mount --bind`, `umount`.
- **Integration role:** Cycle detection/regression coverage beyond simple self-bind.
- **Risks:** Privileged + mount namespace/environment sensitive.
- **Study notes:** Expected traversal emits only `a/b/c` and `a/b` (no infinite recursion, no errors).

### `sources/base-system/coreutils/tests/du/bind-mount-dir-cycle.sh`
- **Purpose:** Validates `du` on simple bind-mount-induced cycle (`a` bound into `a/b`).
- **Important symbols/config:** `require_root_`; bind mount setup/teardown; compare output path-only after `sed`.
- **Dependencies:** Root + bind mount support.
- **Integration role:** Baseline cycle-handling regression test.
- **Risks:** Same privilege/environment constraints as v2.
- **Study notes:** Expected output only root path `a`.

### `sources/base-system/coreutils/tests/du/deref-args.sh`
- **Purpose:** Confirms `-D/--dereference-args` follows symlink arguments with correct displayed names.
- **Important symbols/config:** Tests `slink` and `slink/`; tests non-directory symlink with `--apparent-size --block-size=1K`; fixed `64` expectation.
- **Dependencies:** symlink support, `du`, `sed`.
- **Integration role:** Covers naming semantics and dereference behavior for command-line symlinks.
- **Risks:** Without apparent-size there would be FS-specific block variance.
- **Study notes:** Explicitly preserves trailing slash semantics in expected output.

### `sources/base-system/coreutils/tests/du/deref.sh`
- **Purpose:** Regression suite for `-D` and `-L` symlink traversal correctness.
- **Important symbols/config:** `du -sD slink b` should succeed; `returns_ 1 du -L dangle`; compares `du -L`, `du -lL`, and `du --exclude=dotdot`.
- **Dependencies:** symlinks, harness helper `returns_`.
- **Integration role:** Ensures logical traversal does not count symlink inode itself and handles dangling links with failure.
- **Risks:** Symlink-loop/parent-link structures can vary in edge behavior by implementation.
- **Study notes:** Uses output equality across variants instead of hardcoded numeric values.

### `sources/base-system/coreutils/tests/du/exclude.sh`
- **Purpose:** Tests `--exclude` and `--exclude-from` matching behavior.
- **Important symbols/config:** Hierarchy `a/{b,c,x,y,u,v}`; exclusion by basename, by file list, by full component path; includes whole-tree exclusion (`--exclude=a`).
- **Dependencies:** `du`, `sort`, `sed`.
- **Integration role:** Validates filter semantics across path-depth and multi-pattern cases.
- **Risks:** Pattern interpretation differences would break expected path sets.
- **Study notes:** Historical regression mention for multi-component excludes (pre-5.3.0).

### `sources/base-system/coreutils/tests/du/fd-leak.sh`
- **Purpose:** Detects file descriptor leak under many command-line operands.
- **Important symbols/config:** `expensive_`; generates 1296 filenames (`36^2`) and runs one large `du` invocation.
- **Dependencies:** shell loops, `touch`, `du`.
- **Integration role:** Stress test for descriptor/resource management in argument processing.
- **Risks:** Command-line length limits can fail setup on some systems.
- **Study notes:** No output assertions; pass criterion is successful completion.

### `sources/base-system/coreutils/tests/du/files0-from-dir.sh`
- **Purpose:** Ensures `du` and `wc` reject directory input for `--files0-from`.
- **Important symbols/config:** precheck `cat dir` behavior; canonicalizes error detail to `prog: dir:` before compare.
- **Dependencies:** `du`, `wc`, `cat`, `sed`.
- **Integration role:** Shared behavior test for utilities consuming NUL-delimited name lists.
- **Risks:** Systems where reading directories via `cat` succeeds are skipped to avoid garbage interpretation.
- **Study notes:** Accepts errno/message variance by truncating diagnostic tail.

### `sources/base-system/coreutils/tests/du/files0-from.pl`
- **Purpose:** Table-driven Perl regression tests for `du --files0-from`.
- **Important symbols/config:** `@Tests` includes malformed args, missing input, duplicates, stdin `-` prohibition, empty/NUL names, no-final-NUL handling, continued processing after invalid entry.
- **Dependencies:** Perl harness (`getlimits`, `run_tests`), localized output forced to `C`.
- **Integration role:** Comprehensive parser/CLI contract coverage for NUL-separated input mode.
- **Risks:** Must stay synced with `wc` analog test (`FIXME` note).
- **Study notes:** Uses output substitutions (`OUT_SUBST`) to normalize filesystem-dependent size digits.

### `sources/base-system/coreutils/tests/du/hard-link.sh`
- **Purpose:** Verifies hard-link deduping by default and duplicate counting with `--count-links`; also checks excluded dirs.
- **Important symbols/config:** `du -a -L --exclude=sub --count-links`; normalization `sed 's/f[123]/f_/'` due to nondeterministic first-seen hardlink; extra numeric comparison for `du` vs `du -l`.
- **Dependencies:** hardlink/symlink support, `sort`, `cut`.
- **Integration role:** Protects inode-identity accounting and listing semantics.
- **Risks:** Path order nondeterminism handled explicitly; numeric delta check conditional on nonzero baseline.
- **Study notes:** Good example of deterministic normalization for hardlink traversal.

### `sources/base-system/coreutils/tests/du/inacc-dest.sh`
- **Purpose:** Regression for premature exit when encountering inaccessible destination directory (`chmod a-x`).
- **Important symbols/config:** `skip_if_root_`; `getlimits_` for `$EACCES`; expects nonzero `du`; normalizes diagnostic variants (`cannot access` vs `cannot read directory`, `/c/j` vs `/c`).
- **Dependencies:** permissions behavior, `sort -u`, `sed`.
- **Integration role:** Ensures traversal continues and reports stable set even with access failures.
- **Risks:** openat native vs emulated differences; script accounts for known variants only.
- **Study notes:** Explicitly documents expected divergence by platform capabilities.

### `sources/base-system/coreutils/tests/du/inacc-dir.sh`
- **Purpose:** Ensures unreadable subdirectory still contributes to parent size accounting.
- **Important symbols/config:** `skip_if_root_`; compares `du -s` and `du -k` outputs before/after `chmod 0`.
- **Dependencies:** permission changes, `du`.
- **Integration role:** Confirms metadata-based counting remains correct despite read failures.
- **Risks:** Requires non-root semantics; diagnostics intentionally ignored.
- **Study notes:** Tests both summary mode and full mode (including unreadable entry line).

### `sources/base-system/coreutils/tests/du/inaccessible-cwd.sh`
- **Purpose:** Confirms `du` can operate on accessible absolute paths even when current directory is inaccessible.
- **Important symbols/config:** `require_openat_support_`; `skip_if_root_`; makes `no-x` cwd (`chmod 0 .`) then runs `du "$cwd/a"`.
- **Dependencies:** openat or `/proc/self/fd` emulation.
- **Integration role:** Validates cwd-independent traversal robustness in fts/openat path handling.
- **Risks:** Capability-dependent skip; permission model differences.
- **Study notes:** Historical failure before fts-based implementation switch.

### `sources/base-system/coreutils/tests/du/inodes.sh`
- **Purpose:** Full functional coverage of `du --inodes` mode.
- **Important symbols/config:** exercises `-l`, `-s`, `-S`, `-a`, `-c`, `-h`, `--si`, `-B`, `--threshold`, warnings for `-b`/`--apparent-size`, and `--help` presence.
- **Dependencies:** hardlinks, `sort`, `grep`, `seq`, `xargs`.
- **Integration role:** Primary spec regression test for inode-counting mode interactions.
- **Risks:** Ordering nondeterminism handled by sort; hardlink name nondeterminism normalized.
- **Study notes:** Captures semantic rule that `--inodes` ignores byte block-size options and warns on ineffective size modes.

### `sources/base-system/coreutils/tests/du/long-from-unreadable.sh`
- **Purpose:** Stress corner case: long relative path (>PATH_MAX) from unreadable `.` with openat emulation constraints.
- **Important symbols/config:** `require_perl_`; `name_max` check; requires `/proc/self/fd`; Perl loop builds deep long-name hierarchy; then `chmod 0 .` and `du -s` absolute path.
- **Dependencies:** Perl, `stat -f -c %l`, `/proc`.
- **Integration role:** Regression guard around fts fallback mode (`FTS_NOCHDIR`) and openat emulation behavior.
- **Risks:** Heavily platform/filesystem dependent; skipped in many environments.
- **Study notes:** Intent is mostly portability behavior, not deterministic output content.

### `sources/base-system/coreutils/tests/du/long-sloop.sh`
- **Purpose:** Ensures `du -L` reports ELOOP on deep symlink chain resolution.
- **Important symbols/config:** constructs 400 linked dirs via `s` symlink chain; checks that direct `cat` fails first; normalizes path-heavy error message to compare generic ELOOP diagnostic.
- **Dependencies:** symlink support, `getlimits_` for `$ELOOP`.
- **Integration role:** Validates logical-traversal error reporting on excessive symlink depth.
- **Risks:** If system allows >400 symlink resolutions, test skips.
- **Study notes:** Normalization strips variable long path from diagnostic for portability.

### `sources/base-system/coreutils/tests/du/max-depth.sh`
- **Purpose:** Tests `--max-depth=N` and `-d N`.
- **Important symbols/config:** deep tree `a/b/c/d/e`; compares only path column (`cut -f2-`), ignoring size.
- **Dependencies:** `du`, `cut`.
- **Integration role:** Confirms depth-pruning semantics independent of FS block details.
- **Risks:** Low; mainly output ordering/path inclusion contract.
- **Study notes:** `--max-depth=2` expects `a/b/c`, `a/b`, `a`; `-d 1` expects `a/b`, `a`.

### `sources/base-system/coreutils/tests/du/move-dir-while-traversing.sh`
- **Purpose:** Reproduces race where directory is moved during traversal; checks graceful failure diagnostic.
- **Important symbols/config:** requires `pyinotify`; generates heavy subtree (`seq 99`) to widen race window; watcher renames `.../a` when `.../a/b` opened; expects `fts_read failed ... No such file or directory`.
- **Dependencies:** Python + `pyinotify`, `timeout`, signal trap support.
- **Integration role:** Concurrency robustness for fts traversal under live tree mutation.
- **Risks:** Inherent race; mitigated but can still be timing-sensitive.
- **Study notes:** Asserts specific post-fix diagnostic instead of crash/assertion.

### `sources/base-system/coreutils/tests/du/no-deref.sh`
- **Purpose:** Ensures default behavior does not dereference command-line symlink.
- **Important symbols/config:** `du slink` should output only `slink` path.
- **Dependencies:** symlink support.
- **Integration role:** Baseline default-link-follow policy test.
- **Risks:** Minimal.
- **Study notes:** Complements `deref*` and `trailing-slash` tests.

### `sources/base-system/coreutils/tests/du/no-x.sh`
- **Purpose:** Checks diagnostic form for readable-but-inaccessible directory.
- **Important symbols/config:** `skip_if_root_`, `getlimits_`; makes `d/no-x` non-executable; normalizes multiple possible diagnostics to canonical `du: 'd/no-x': $EACCES`.
- **Dependencies:** permission semantics, `sed`.
- **Integration role:** Ensures consistent permission-denied reporting across fts backends.
- **Risks:** Backend-dependent message variants; script normalizes known ones.
- **Study notes:** Shared normalization pattern across similar `no-x` tests in suite.

### `sources/base-system/coreutils/tests/du/one-file-system.sh`
- **Purpose:** Regressions for `-x/--one-file-system` behavior with multiple args and symlinks.
- **Important symbols/config:** sources `tests/other-fs-tmpdir`; tests `du -ax b y` multi-root traversal, `du -xL d` skip of other FS target, and `du -x`/`du -xs` on file.
- **Dependencies:** helper to provision different filesystem mount, symlink support.
- **Integration role:** Validates filesystem-boundary pruning and multiple-operand correctness.
- **Risks:** Requires a second filesystem setup; helper/environment sensitive.
- **Study notes:** Covers historical bug where second CLI dir wasn’t traversed due to uninitialized state.

### `sources/base-system/coreutils/tests/du/restore-wd.sh`
- **Purpose:** Ensures traversal restores working directory correctly across multiple args.
- **Important symbols/config:** simple setup `mkdir a b`; run `du a b`.
- **Dependencies:** minimal.
- **Integration role:** Regression for old nftw/FTW_CHDIR cwd-restore bug interactions.
- **Risks:** Low; primarily historical compatibility guard.
- **Study notes:** No output compare; success/failure only.

### `sources/base-system/coreutils/tests/du/slash.sh`
- **Purpose:** Ensures final output for root path preserves `/`.
- **Important symbols/config:** `require_readable_root_`; `du --exclude='[^/]*' -x /`; strip size and expect single `/`.
- **Dependencies:** root readability, regex exclude behavior.
- **Integration role:** Formatting/path-emission regression for root operand.
- **Risks:** Running on `/` depends on environment policy/permissions.
- **Study notes:** Exclusion pattern forces only root line to remain.

### `sources/base-system/coreutils/tests/du/threshold.sh`
- **Purpose:** Extensive behavioral and argument-validation tests for `--threshold`/`-t`.
- **Important symbols/config:** computes exact block and apparent sizes via `stat`; many sanity guards; validates bad args (`SIZE`, `-0`, empty, missing arg); helper `dutest()` runs matrix across `-a`, `-S`, positive/negative thresholds around exact boundary values.
- **Dependencies:** `stat`, `expr`, `xargs`, `cut`, `sort`, robust shell arithmetic.
- **Integration role:** Main spec-level test for threshold filtering semantics and option parser correctness.
- **Risks:** Very sensitive to filesystem allocation assumptions; mitigated with sanity checks/skips.
- **Study notes:** Negative threshold means “at most” style filtering, positive threshold means minimum inclusion; matrix documents nuanced interactions.

### `sources/base-system/coreutils/tests/du/trailing-slash.sh`
- **Purpose:** Verifies symlink operand with trailing slash is handled correctly.
- **Important symbols/config:** `du slink/` expected paths retain slash on directory entries; compares with `du -L slink` behavior.
- **Dependencies:** symlink support.
- **Integration role:** Guards path canonicalization semantics (don’t incorrectly strip single trailing slash).
- **Risks:** Low; path-text expectation focused.
- **Study notes:** Explicitly compares slash-preserving output vs logical-follow output.

### `sources/base-system/coreutils/tests/du/two-args.sh`
- **Purpose:** Ensures multi-argument invocations work (`du d/1 d/2`, `du . t`, `du .. t`).
- **Important symbols/config:** runs from nested `sub` directory to avoid traversing unrelated sibling test dirs.
- **Dependencies:** minimal `du`, directory setup.
- **Integration role:** Regression for old multi-operand traversal failures and cwd-relative path handling.
- **Risks:** Low; isolation step prevents concurrent-test interference.
- **Study notes:** Useful template for making traversal tests concurrency-safe in shared test environments.

