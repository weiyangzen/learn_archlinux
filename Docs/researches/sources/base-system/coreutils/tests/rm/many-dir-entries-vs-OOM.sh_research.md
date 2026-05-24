# Research: sources/base-system/coreutils/tests/rm/many-dir-entries-vs-OOM.sh

Source group: `group-001216-cd05b10e2937`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cycle.sh`
- **Purpose:** Regression test for duplicate-argument recursive removal (`rm -rf a a`) where older rm misreported a cycle.
- **Key symbols/config:** `skip_if_root_`; unwritable `a/b` (`chmod ug-w`) to force predictable failure; `sed 's/:[^:]*$//'` strips errno text.
- **Dependencies:** `tests/init.sh` helpers (`path_prepend_`, `compare`, `Exit`), local `rm` from `./src`.
- **Integration/risk/study:** Confirms two diagnostics for the same blocked file (one per CLI arg). Sensitive to exact stderr wording and locale normalization.

### `d-1.sh`
- **Purpose:** Validate `rm --dir --verbose` on empty dir + regular file.
- **Key symbols/config:** Creates `a` dir and `b` file; expects `removed directory 'a'` then `removed 'b'`.
- **Dependencies:** Standard shell harness and `compare`.
- **Integration/risk/study:** Guards `--dir` semantics and verbose message classes; ordering is part of contract here.

### `d-2.sh`
- **Purpose:** Check failure diagnostic for `rm -d` on non-empty directory.
- **Key symbols/config:** Uses `getlimits_`; normalizes `$EEXIST` to `$ENOTEMPTY` via `sed`.
- **Dependencies:** errno tokens from harness.
- **Integration/risk/study:** Portability-focused errno normalization; verifies non-recursive remove gives clear error.

### `d-3.sh`
- **Purpose:** Ensure `rm -d -i --verbose` prompts then removes empty dir on affirmative input.
- **Key symbols/config:** Piped `y`; compares prompt in stderr and verbose removal in stdout.
- **Dependencies:** interactive behavior via stdin pipe.
- **Integration/risk/study:** Separates prompt/output streams; fragile if prompt text changes.

### `dangling-symlink.sh`
- **Purpose:** Ensure no prompt/hang when removing symlinks (dangling and non-dangling).
- **Key symbols/config:** `rm ---presume-input-tty dangle symlink &`; `retry_delay_` polls for deletion.
- **Dependencies:** background process control, harness retry helper.
- **Integration/risk/study:** Targets old blocking bug; timing-based polling can be flaky on overloaded systems.

### `dash-hint.sh`
- **Purpose:** Test user hint when operand looks like option (e.g., `-foo`) and matching file exists.
- **Key symbols/config:** `returns_ 1`; expects advisory lines; verifies shell-escaped hint for newline-containing filename.
- **Dependencies:** `tail -n 2` to ignore getopt noise.
- **Integration/risk/study:** Covers UX diagnostics and safe copy-paste escaping; brittle to message formatting changes.

### `deep-1.sh`
- **Purpose:** Stress deep-path recursive removal.
- **Key symbols/config:** Constructs very deep `k/...` path (`k20`, `k200`, `k_deep`), then `rm -r t`.
- **Dependencies:** filesystem path-length behavior.
- **Integration/risk/study:** Torture/perf + correctness for deep traversal; may vary by platform limits.

### `deep-2.sh`
- **Purpose:** Ensure `rm -r` does not spuriously prompt with extremely long relative names.
- **Key symbols/config:** `require_perl_`; `skip_if_root_`; Perl builds 52-level tree with 200-char components; runs with `---presume-input-tty` and input `n`.
- **Dependencies:** `stat -f -c %l` for `NAME_MAX`, Perl runtime.
- **Integration/risk/study:** Validates write-protection/access checks on long names; strong portability guards reduce false failures.

### `dir-no-w.sh`
- **Purpose:** Non-recursive `rm` on directory must fail without prompting, even if dir unwritable.
- **Key symbols/config:** `mkdir --mode=0500`; `---presume-input-tty`; stderr normalization (`remove directory` → `remove`).
- **Dependencies:** prompt simulation + sed normalization.
- **Integration/risk/study:** Protects against accidental prompt/regression in directory handling path.

### `dir-nonrecur.sh`
- **Purpose:** Verify plain `rm d` reports “Is a directory”.
- **Key symbols/config:** simple fail-path check and exact stderr compare.
- **Dependencies:** harness compare.
- **Integration/risk/study:** Baseline POSIX-ish non-recursive directory rejection; historically Solaris-sensitive.

### `dot-rel.sh`
- **Purpose:** Regression for removing two dot-relative non-empty dirs with `rm -r`.
- **Key symbols/config:** creates `a/f`, `b/f`; runs `rm -r a b`.
- **Dependencies:** minimal harness only.
- **Integration/risk/study:** Ensures multi-arg recursion state isn’t corrupted across siblings.

### `empty-immutable-skip.sh`
- **Purpose:** Ensure `rm -rf` continues processing after hitting immutable empty dir.
- **Key symbols/config:** `require_root_`; probes whether `chattr +i` actually works; sets immutable on `empty`; removes `empty x y`.
- **Dependencies:** Linux `chattr`, compatible fs (ext/xfs).
- **Integration/risk/study:** Filesystem-feature dependent; carefully self-skips if immutable attribute unsupported.

### `empty-inacc.sh`
- **Purpose:** Validate removing empty inaccessible/unreadable dirs with `-rf` and `-d`, including interactive `-di`.
- **Key symbols/config:** `skip_if_root_`; mode `0`/`a-r`; prompt expectation for inaccessible directory.
- **Dependencies:** tty simulation `---presume-input-tty`, exact prompt text.
- **Integration/risk/study:** Covers several historical regressions and new interactive path; permission-model sensitive.

### `empty-name.pl`
- **Purpose:** Perl harness regression for `rm ... ''` (empty operand) safety.
- **Key symbols/config:** `@Tests` table (`empty-name-1/2`), expected exit 1 + “No such file”; `PRE/POST` hooks.
- **Dependencies:** harness-provided `run_tests`; locale forced to `C`.
- **Integration/risk/study:** Ensures empty operand does not cause unintended removals; table-driven reusable pattern.

### `ext3-perf.sh`
- **Purpose:** Performance guard: `rm -rf` on huge dir should not be O(N²).
- **Key symbols/config:** `very_expensive_`; `n=400000`; ext3/ext4-only check; `timeout ${threshold_seconds}s`.
- **Dependencies:** `df`, `stat`, many inodes, `timeout`.
- **Integration/risk/study:** Non-deterministic on slow/loaded CI; threshold adapts to setup time to reduce false positives.

### `f-1.sh`
- **Purpose:** Confirm `rm -f` succeeds on nonexistent file.
- **Key symbols/config:** removes `d/no-such-file`.
- **Dependencies:** none beyond harness.
- **Integration/risk/study:** Basic `-f` contract sentinel.

### `fail-2eperm.sh`
- **Purpose:** Diagnostic correctness when sticky-bit dir prevents non-owner deletion.
- **Key symbols/config:** `require_root_`, `chroot --user=$NON_ROOT_USERNAME`; `chmod 1777`; checks direct and recursive path variants.
- **Dependencies:** chroot user switching, errno vars (`$EPERM/$EACCES`) normalization.
- **Integration/risk/study:** High environment complexity; skips if test binary not reachable as target user.

### `fail-eacces.sh`
- **Purpose:** Ensure `rm -rf` reports `EACCES` (not misleading `ELOOP`) for blocked file/symlink cases.
- **Key symbols/config:** unwritable parent dirs, regular file `d/f`, symlink `e/slink`.
- **Dependencies:** non-root execution + `getlimits_`.
- **Integration/risk/study:** Distinguishes path-resolution error mapping in traversal code.

### `hash.sh`
- **Purpose:** Expensive stress test for historical hash/assertion/segfault issue.
- **Key symbols/config:** `expensive_`; builds 78 deep trees (`depth 153`) then `rm -r t`.
- **Dependencies:** heavy mkdir workload.
- **Integration/risk/study:** Runtime-heavy; mostly catches rare traversal/state corruption.

### `i-1.sh`
- **Purpose:** Basic `rm -i` prompt acceptance/decline behavior.
- **Key symbols/config:** feeds `n` then `y`; checks file persists then is removed.
- **Dependencies:** stdin redirection.
- **Integration/risk/study:** Small sanity test for interactive single-file path.

### `i-never.sh`
- **Purpose:** `--interactive=never` must suppress prompts even for unwritable file.
- **Key symbols/config:** `skip_if_root_`; `chmod 0 f`; expects empty stdout.
- **Dependencies:** permission semantics for non-root.
- **Integration/risk/study:** Guards option precedence and non-interactive behavior.

### `i-no-r.sh`
- **Purpose:** `rm -i DIR` without `-r` must fail and not recurse.
- **Key symbols/config:** `returns_ 1 rm -i dir < y`.
- **Dependencies:** none beyond harness.
- **Integration/risk/study:** Prevents dangerous accidental recursion regression.

### `ignorable.sh`
- **Purpose:** `rm -f existing-non-dir/anything` should still exit success.
- **Key symbols/config:** target path component under regular file.
- **Dependencies:** non-root path.
- **Integration/risk/study:** Covers ignorable diagnostics/exit-status handling with `-f`.

### `inaccessible.sh`
- **Purpose:** Ensure rm works with absolute targets even when CWD is inaccessible.
- **Key symbols/config:** `require_openat_support_`; inside `no-access` (`chmod 0 .`) tries deleting absolute dirs plus failing relative `rel`.
- **Dependencies:** openat or `/proc/self/fd` emulation support.
- **Integration/risk/study:** Validates fd-based cwd restoration/path handling under severe permission constraints.

### `interactive-always.sh`
- **Purpose:** Comprehensive matrix for `--interactive[=WHEN]` and `-f` precedence.
- **Key symbols/config:** scenarios: default `--interactive`, `never`, `once`, `always`, override ordering with `-f`; prompt transcript in `err`.
- **Dependencies:** stdin scripted answers; exact prompt wording.
- **Integration/risk/study:** High-value behavioral spec for interaction policy and option precedence.

### `interactive-once.sh`
- **Purpose:** Validate `-I` (prompt once for many/recursive removals) across multiple cases.
- **Key symbols/config:** files/dirs count thresholds; read-only subcases; optional `/dev/stdin` branches; assembled expected stderr with dynamic write-protect prompts.
- **Dependencies:** tty simulation via `---presume-input-tty`, root/non-root differences.
- **Integration/risk/study:** Complex but comprehensive; branches avoid false positives on platforms lacking `/dev/stdin`.

### `ir-1.sh`
- **Purpose:** Legacy `rm -ir` interactive recursive behavior with partial acceptance.
- **Key symbols/config:** fixed input stream; expects only one of `a/b/c` remains due to entry-order variability.
- **Dependencies:** filesystem directory iteration order.
- **Integration/risk/study:** Intentionally order-agnostic assertion (one subtree survives), useful for nondeterministic traversal order.

### `isatty.sh`
- **Purpose:** Verify prompt occurs for write-protected file when tty is presumed.
- **Key symbols/config:** background `rm ---presume-input-tty f`; waits to ensure file not auto-removed; compares prompt text.
- **Dependencies:** `/dev/stdin`, process control.
- **Integration/risk/study:** Detects isatty/prompt regression; timing-based but simple.

### `many-dir-entries-vs-OOM.sh`
- **Purpose:** Memory regression test for large single-directory traversal (rm/du/chmod).
- **Key symbols/config:** `expensive_`; builds 200k files; `get_min_ulimit_v_` baseline then +35MiB headroom under `ulimit -v`.
- **Dependencies:** shell `ulimit`, enough inode/disk.
- **Integration/risk/study:** Protects algorithmic memory use; may skip under ASAN/shell limitations.

### `no-give-up.sh`
- **Purpose:** Ensure `rm -rf` continues removing children even when top-level removal ultimately fails.
- **Key symbols/config:** root required; run as non-root via `chroot --user`; parent `.` intentionally unwritable.
- **Dependencies:** user switching/chroot.
- **Integration/risk/study:** Confirms partial progress semantics under permission failure.

### `one-file-system.sh`
- **Purpose:** Validate `--one-file-system` skip behavior on bind-mounted subtree and interaction with `--preserve-root=all`.
- **Key symbols/config:** `require_root_`; sources `tests/other-fs-tmpdir`; bind mount to `a/b`; expected skip diagnostics.
- **Dependencies:** mount/umount support, separate tmp fs helper.
- **Integration/risk/study:** Integration with device-boundary logic; cleanup critical to avoid leaked mounts.

### `one-file-system2.sh`
- **Purpose:** Sanity check that `--one-file-system` does not block normal same-fs recursive deletion.
- **Key symbols/config:** remove local `a/b`.
- **Dependencies:** none special.
- **Integration/risk/study:** Complements previous test by verifying non-overblocking.

### `r-1.sh`
- **Purpose:** Basic `rm -r --verbose` output and deletion correctness.
- **Key symbols/config:** expects post-order directory messages then file message.
- **Dependencies:** stdout comparison.
- **Integration/risk/study:** Checks both behavior and user-visible verbose format.

### `r-2.sh`
- **Purpose:** Recursive verbose output with order-insensitive comparison.
- **Key symbols/config:** sorts expected and actual lines because directory entry order may vary.
- **Dependencies:** `sort`, `cmp`.
- **Integration/risk/study:** Good model for nondeterministic traversal output tests.

### `r-3.sh`
- **Purpose:** Regression for removing directories with many entries (>254).
- **Key symbols/config:** creates 500 files using nested loops; `rm -rf t`.
- **Dependencies:** none beyond filesystem capacity.
- **Integration/risk/study:** Targets historic boundary/count bug in directory handling.

### `r-4.sh`
- **Purpose:** Ensure recursive rm refuses operands resolving to `.`/`..`.
- **Key symbols/config:** regex `exp` for refusal diagnostic; tests multiple syntactic variants (`d/.`, `d/..`, slashes).
- **Dependencies:** grep pattern matching.
- **Integration/risk/study:** Safety-critical guard against catastrophic traversal mistakes.

### `r-root.sh`
- **Purpose:** High-safety test suite for `/` protection logic (`--preserve-root`, `--no-preserve-root`, synonyms).
- **Key symbols/config:** non-root only; `require_gcc_shared_`; LD_PRELOAD `unlinkat` interceptor (`k.so`); optional gdb breakpoint in `src/remove.c:excise`; helper `exercise_rm_r_root`.
- **Dependencies:** gcc shared build, LD_PRELOAD support, often gdb, sed normalization, symlink variants.
- **Integration/risk/study:** Most security-sensitive rm test; layered safeguards prevent real deletion while still exercising dangerous code paths.

### `read-only.sh`
- **Purpose:** Ensure `rm -f` on nonexistent path in read-only fs succeeds silently, but existing file removal fails.
- **Key symbols/config:** root-only loop-mounted ext2 image; remount read-only; compares diagnostics presence/absence.
- **Dependencies:** `dd`, `mkfs`, loop mount support.
- **Integration/risk/study:** Filesystem-state-sensitive; cleanup unmount is essential.

### `readdir-bug.sh`
- **Purpose:** Regression for Darwin/MacOS directory-entry iteration bug causing partial deletion.
- **Key symbols/config:** creates 250 long-named files then `rm -rf b`.
- **Dependencies:** none special.
- **Integration/risk/study:** Stresses readdir/entry-buffer corner cases with name-length + count combination.

### `rm-readdir-fail.sh`
- **Purpose:** Simulate `readdir` failure paths and verify rm diagnostics/traversal failure handling.
- **Key symbols/config:** builds LD_PRELOAD shim overriding `readdir`; modes for immediate vs partial failure (`READDIR_PARTIAL`); checks consolidated stderr.
- **Dependencies:** `require_gcc_shared_`, dynamic linker behavior, 64-bit assumption check.
- **Integration/risk/study:** Fault-injection test for robustness; message normalization strips errno suffix variability.

### `rm1.sh`
- **Purpose:** Exercise permission-failure traversal path where one subtree is inaccessible but siblings should still be removed.
- **Key symbols/config:** non-root, `getlimits_`; unwritable `b/a`; expects EACCES on `b/a/p`; allows directory-wording variant.
- **Dependencies:** errno constants, platform-dependent diagnostics.
- **Integration/risk/study:** Verifies continued progress + acceptable diagnostic variants.

### `rm2.sh`
- **Purpose:** Additional permission-path coverage for inaccessible subdir and inaccessible top dir.
- **Key symbols/config:** `chmod u-x a/1 b`; expects either generic or Solaris-style deeper-path EACCES messages.
- **Dependencies:** non-root, diagnostic variation handling.
- **Integration/risk/study:** Confirms partial deletions occur while blocked components remain.

### `rm3.sh`
- **Purpose:** Broad interactive recursive prompt coverage (files, symlinks, dirs, write-protected nodes).
- **Key symbols/config:** `rm -ir z < in`; transforms prompt stream (`tr '?' '\n' ... | sort`) before compare.
- **Dependencies:** prompt formatting assumptions; sort to avoid order sensitivity.
- **Integration/risk/study:** Good behavioral spec for prompt taxonomy; text processing is somewhat fragile.

### `rm4.sh`
- **Purpose:** Ensure `rm dir` fails without recursion.
- **Key symbols/config:** `returns_ 1 rm dir`; verifies `dir` still exists.
- **Dependencies:** minimal harness.
- **Integration/risk/study:** Simple invariant test for non-recursive safety.

### `rm5.sh`
- **Purpose:** Basic `rm -ri` interactive directory deletion flow.
- **Key symbols/config:** scripted `y` answers; normalizes prompt stream into newline-delimited records; expects three prompts.
- **Dependencies:** prompt parsing via `tr/head/sed`.
- **Integration/risk/study:** Regression for interactive recursive UX and actual deletion.

### `sunos-1.sh`
- **Purpose:** Shell-level guard that `rm -r ''` fails.
- **Key symbols/config:** single `returns_ 1` check.
- **Dependencies:** minimal.
- **Integration/risk/study:** Companion to Perl empty-name coverage; keeps historic SunOS hazard protected.

### `unread2.sh`
- **Purpose:** Permission denial path when unreadable parent dir blocks recursive remove.
- **Key symbols/config:** `chmod u-r a`; expects `rm: cannot remove 'a': $EACCES`.
- **Dependencies:** non-root + errno mapping.
- **Integration/risk/study:** Focused check for unreadable-directory handling and message clarity.

### `unread3.sh`
- **Purpose:** Ensure rm can operate from unreadable CWD using absolute paths.
- **Key symbols/config:** enters `c`, removes read perms on `.`; removes absolute targets in two batches.
- **Dependencies:** non-root permission semantics.
- **Integration/risk/study:** Regression for cwd recovery/assertion failures in old versions.

### `unreadable.pl`
- **Purpose:** Perl table-driven tests for unreadable/unwritable directory removal behavior.
- **Key symbols/config:** `getlimits`, uid-sensitive expected exit/error, `PRE` setup closures.
- **Dependencies:** harness-provided `run_tests` and limits.
- **Integration/risk/study:** Encodes root vs non-root divergence cleanly; complements shell tests with concise matrix style.

### `v-slash.sh`
- **Purpose:** Ensure verbose output avoids pathological extra slashes normalization issues.
- **Key symbols/config:** remove `a///`; expects file path normalized (`a/x`) and directory shown as `a/`.
- **Dependencies:** exact verbose text comparison.
- **Integration/risk/study:** Protects user-facing output formatting for slash-canonicalization edge cases.

