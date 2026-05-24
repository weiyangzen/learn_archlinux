# Research: sources/base-system/coreutils/tests/touch/now-owned-by-other.sh

Source group: `group-001231-2a8340867ebb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/touch/60-seconds.sh`
- **Purpose:** Regression test for `touch -t` parsing of `SS=60` (leap-second-style input) that previously failed as “invalid date format”.
- **Important symbols/config:** `TZ=UTC0`; timestamp input `197001010000.60`; expected epoch output `60.000000000`; `stat --p='%.9Y\n'` for nanosecond-precision epoch verification.
- **Dependencies:** test harness from `tests/init.sh` (`path_prepend_`, `print_ver_`, `compare`, `framework_failure_`, `Exit`), `touch`, `stat`.
- **Integration role:** Validates date parser behavior in `touch` and protects historical fix (pre-7.7 failure).
- **Risks/study notes:** Precision/format of `stat` output is platform-sensitive; forcing UTC avoids timezone ambiguity.

### `sources/base-system/coreutils/tests/touch/dangling-symlink.sh`
- **Purpose:** Ensures `touch` on a dangling symlink creates the target file and does not loop/hang.
- **Important symbols/config:** `ln -s touch-target t-symlink`; `touch t-symlink`; kernel-specific skip for Linux `2.3.9x`.
- **Dependencies:** `ln`, `touch`, `test`, `uname`, harness helpers.
- **Integration role:** Covers symlink resolution path and regression from old 4.0 test releases.
- **Risks/study notes:** Contains legacy kernel exception logic; behavior can differ by kernel/filesystem semantics.

### `sources/base-system/coreutils/tests/touch/dir-1.sh`
- **Purpose:** Minimal check that `touch` can operate on a directory path (`.`).
- **Important symbols/config:** single operation `touch .`.
- **Dependencies:** harness + `touch`.
- **Integration role:** Smoke test for directory timestamp updates.
- **Risks/study notes:** Very narrow coverage (doesn’t assert exact timestamp change).

### `sources/base-system/coreutils/tests/touch/empty-file.sh`
- **Purpose:** Verifies mtime updates on empty files, including stdin operand `-`, with timing separation.
- **Important symbols/config:** `SLEEP_SECONDS` env override (default `2`); `TOUCH_DIR_LIST` loop; ordering checks via `ls -t`; warning block for NFS clock skew.
- **Dependencies:** `sleep`, `ls`, shell redirection, `touch`, harness.
- **Integration role:** Broad regression for timestamp advancement semantics on empty files and potentially remote mounts.
- **Risks/study notes:** Time-based tests are flaky under coarse timestamp resolution or unsynchronized NFS clocks; designed with tunable delay.

### `sources/base-system/coreutils/tests/touch/fail-diag.sh`
- **Purpose:** Confirms user-facing diagnostic text for missing parent directory errors.
- **Important symbols/config:** `skip_if_root_`; target `/no-such-dir/file`; compares full stderr line.
- **Dependencies:** harness compare utilities, `touch`.
- **Integration role:** Locks down error messaging quality/consistency.
- **Risks/study notes:** String-exact diagnostics can be locale/message-format sensitive if environment differs.

### `sources/base-system/coreutils/tests/touch/fifo.sh`
- **Purpose:** Ensures `touch` works on FIFOs without blocking.
- **Important symbols/config:** `mkfifo_or_skip_ fifo`; `touch fifo`.
- **Dependencies:** FIFO support, harness helper.
- **Integration role:** Protects non-regular-file handling path.
- **Risks/study notes:** Mostly behavioral smoke test; no timestamp assertion.

### `sources/base-system/coreutils/tests/touch/no-create-missing.sh`
- **Purpose:** Verifies `touch -c` variants succeed on nonexistent files (no creation, no failure).
- **Important symbols/config:** tests `-c`, `-cm`, `-ca`; conditional block testing `touch ... -` with closed stdout (`>&-`) if supported.
- **Dependencies:** shell fd semantics, `/dev/stdout`, `env test`, harness.
- **Integration role:** Covers `--no-create` semantics and stdin-name edge case.
- **Risks/study notes:** Portability branch documents HP-UX `>&-` limitations; effectiveness depends on `/dev/stdout`.

### `sources/base-system/coreutils/tests/touch/no-dereference.sh`
- **Purpose:** Validates `touch -h` (operate on symlink itself), including interactions with `-c`, `-r`, `-d`, and `-`.
- **Important symbols/config:** checks warnings/exit codes with `returns_`; probes `HAVE_UTIMENSAT`/`HAVE_LUTIMES` from `CONFIG_HEADER`; ENOSYS skip path; timestamp checks via `stat`.
- **Dependencies:** symlink support, `grep`, `stat`, config header macros, harness.
- **Integration role:** Core coverage for symlink timestamp semantics and platform capability gating.
- **Risks/study notes:** Highly platform-dependent; kernel/libc mismatch (function declared but unsupported) explicitly handled.

### `sources/base-system/coreutils/tests/touch/no-rights.sh`
- **Purpose:** Ensures owner can update timestamps on a file with mode `000` (no read/write perms).
- **Important symbols/config:** fixed dates for ordering checks; `touch -d ... -c t1`; follow-up `touch -a --no-create`.
- **Dependencies:** `chmod`, `ls -t`, `touch`, harness.
- **Integration role:** Validates permission model for timestamp mutation independent of file readability/writability.
- **Risks/study notes:** Relies on timestamp ordering via `ls -t`; assumes deterministic timezone-independent date parsing.

### `sources/base-system/coreutils/tests/touch/not-owner.sh`
- **Purpose:** Checks diagnostics when touching `/` without ownership/write access, avoiding misleading “creating '/'” style errors.
- **Important symbols/config:** skips if writable/owned root dir or running as root; accepts one of `$EACCES/$EPERM/$EROFS` messages.
- **Dependencies:** `getlimits_` (for errno strings), `env test`, `cmp`, harness.
- **Integration role:** Error-path correctness under permission/readonly filesystem conditions.
- **Risks/study notes:** Environment-sensitive (container/rootfs mounts, ownership of `/`); message matching constrained to known errno variants.

### `sources/base-system/coreutils/tests/touch/now-owned-by-other.sh`
- **Purpose:** Demonstrates `touch -d now` works for writable file owned by another user.
- **Important symbols/config:** `require_root_`; creates root-owned file, group-writable by `$NON_ROOT_GID`; runs `touch` as `$NON_ROOT_USERNAME` via `chroot --skip-chdir --user=...`.
- **Dependencies:** user/group test harness vars, `chroot` supporting `--user`, permission bits.
- **Integration role:** Validates ownership vs write-permission behavior in explicit-date mode.
- **Risks/study notes:** Requires privileged environment and specific `chroot` feature set; likely skipped/fails in restricted CI.

### `sources/base-system/coreutils/tests/touch/obsolescent.sh`
- **Purpose:** Tests POSIX obsolescent 8/10-digit timestamp operand parsing modes.
- **Important symbols/config:** sets `_POSIX2_VERSION=199209` and `POSIXLY_CORRECT=1`; exercises ambiguous operand combinations with/without `--`; special Y2K-like case `0101000000`.
- **Dependencies:** parser behavior under POSIX compatibility env vars, harness.
- **Integration role:** Guards legacy CLI-compat parsing path.
- **Risks/study notes:** Intentionally relies on old standards behavior; ambiguity handling is the main regression surface.

### `sources/base-system/coreutils/tests/touch/read-only.sh`
- **Purpose:** Ensures `touch` updates timestamps on read-only file (non-root context).
- **Important symbols/config:** `skip_if_root_`; `chmod 444 read-only`; extra check `touch -` with stdin from file does not create literal `-`.
- **Dependencies:** permissions model, shell redirection, harness.
- **Integration role:** Confirms timestamp update path does not require write permission to file content.
- **Risks/study notes:** Root bypasses permissions, hence explicit skip.

### `sources/base-system/coreutils/tests/touch/relative.sh`
- **Purpose:** Demonstrates `--reference` + relative `--date` to shift timestamps backward.
- **Important symbols/config:** seed date `2004-01-16 12:00 +0000` in UTC; apply `--date='-5 days'`; extract date via `ls --time-style=+%Y-%m-%d` and `sed`.
- **Dependencies:** GNU `touch` relative date parser, `ls` formatting, `sed`, harness.
- **Integration role:** Covers nontrivial date arithmetic anchored to file reference time.
- **Risks/study notes:** Timezone fixed with `TZ=UTC0` to avoid local offset drift.

### `sources/base-system/coreutils/tests/touch/trailing-slash.sh`
- **Purpose:** Validates trailing-slash semantics across regular files, directories, dangling/loop symlinks, and `-c`/`-h` interactions.
- **Important symbols/config:** setup of `dangling`, `loop`, `link1` (to file), `link2` (to dir); exit-status checks with `returns_`; Darwin compatibility guard (`ls link1/`); dereference test with `touch -d ... -h link2/` and `-r link2/`.
- **Dependencies:** symlink resolution behavior, `ls`, `stat`, harness.
- **Integration role:** High-value edge-case coverage for pathname normalization and symlink dereference rules.
- **Risks/study notes:** OS-specific path handling differences are explicitly encoded; subtle semantics around trailing slash + `-h` are regression-prone.

