# Research: sources/base-system/coreutils/tests/truncate/truncate-no-create-missing.sh

Source group: `group-001233-8dee18563629`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/truncate/multiple-files.sh`
- **Purpose:** Verifies `truncate` continues processing multiple path operands even when one operand (`.`) fails.
- **Important symbols/config:** `returns_ 1` expects overall exit failure; checks `a` and `b` existence; `compare /dev/null out` enforces no stdout; `compare /dev/null err && fail=1` enforces non-empty stderr.
- **Dependencies:** `tests/init.sh` helpers (`path_prepend_`, `print_ver_`, `getlimits_`, `returns_`, `compare`, `Exit`), local `./src/truncate`.
- **Integration role:** Guards multi-argument error-handling semantics: partial failures should not stop subsequent file handling.
- **Risks:** Assumes stderr is emitted for the failing operand but does not validate exact diagnostic content; relies on harness behavior for exit-code checks.
- **Study notes:** Good specimen for “process all operands” contract and side-effect assertions under mixed-success inputs.

### `sources/base-system/coreutils/tests/truncate/truncate-dangling-symlink.sh`
- **Purpose:** Ensures truncating via a dangling symlink can create the target file.
- **Important symbols/config:** `ln -s truncate-target t-symlink`; `truncate -s0 t-symlink`; `test -f truncate-target`.
- **Dependencies:** `tests/init.sh` helpers and `truncate`.
- **Integration role:** Confirms path resolution/open-create behavior through symlinks, preventing regressions in `O_CREAT`-style handling.
- **Risks:** Only checks file creation, not symlink metadata or resulting size explicitly (size is implied by `-s0`).
- **Study notes:** Narrow behavioral test for symlink + create path.

### `sources/base-system/coreutils/tests/truncate/truncate-dir-fail.sh`
- **Purpose:** Confirms truncating a directory fails.
- **Important symbols/config:** `returns_ 1 truncate -s+0 .`.
- **Dependencies:** `tests/init.sh`, `truncate`.
- **Integration role:** Validates rejection of invalid file type targets (directory) for truncation.
- **Risks:** Checks exit status only; no diagnostic message validation.
- **Study notes:** Minimal negative test; complements more detailed diagnostic tests elsewhere.

### `sources/base-system/coreutils/tests/truncate/truncate-fail-diag.sh`
- **Purpose:** Validates diagnostics for path/open failures.
- **Important symbols/config:** `skip_if_root_`; `d1=no`; first case asserts exact `ENOENT` message for `no/such-dir`; second case (`no/`) runs and intentionally tolerates platform variance (`Not a directory` vs `Is a directory`) without strict compare.
- **Dependencies:** `tests/init.sh` helpers (`skip_if_root_`, `compare`), `truncate`.
- **Integration role:** Pins user-facing error text for a key missing-path case while documenting kernel/libc variance for trailing-slash behavior.
- **Risks:** Second scenario lacks strict assertion, so some diagnostic regressions there may pass unnoticed.
- **Study notes:** Comments explain syscall-level rationale for differing errno outcomes; useful for portability understanding.

### `sources/base-system/coreutils/tests/truncate/truncate-fifo.sh`
- **Purpose:** Ensures `truncate` on FIFO does not hang.
- **Important symbols/config:** `mkfifo_or_skip_ fifo`; `timeout 10 truncate -s0 fifo`; fail if exit `124` (timeout).
- **Dependencies:** `tests/init.sh`, `timeout`, FIFO support.
- **Integration role:** Regression guard for blocking behavior when operating on special files.
- **Risks:** Timeout-based test can be sensitive to environment/tooling availability and timing flakiness.
- **Study notes:** Focus is liveness (non-hang), not output/size semantics.

### `sources/base-system/coreutils/tests/truncate/truncate-no-create-missing.sh`
- **Purpose:** Confirms `truncate -c` on a missing file succeeds (no create, no error).
- **Important symbols/config:** `truncate -s0 -c no-such-file || fail=1`.
- **Dependencies:** `tests/init.sh`, `truncate`.
- **Integration role:** Protects `--no-create` contract for absent operands.
- **Risks:** Does not explicitly assert file remains absent after command.
- **Study notes:** Simple option semantics check; pairs with creation-oriented tests.

### `sources/base-system/coreutils/tests/truncate/truncate-overflow.sh`
- **Purpose:** Validates overflow handling in size computations.
- **Important symbols/config:** `getlimits_` provides `OFF_T_OFLOW`, `OFF_T_MAX`; tests signed overflow (`-s$OFF_T_OFLOW`), relative overflow (`-s+$OFF_T_MAX`), and `--io-blocks` multiplication overflow via `IO_BLOCK_OFLOW=$(expr $OFF_T_MAX / $(stat -f -c%s .) + 1)`.
- **Dependencies:** `tests/init.sh`, `truncate`, `expr`, `stat`.
- **Integration role:** Critical arithmetic-safety regression suite for parsing and applying size expressions.
- **Risks:** Filesystem block-size query (`stat -f -c%s .`) may vary by platform; depends on harness portability handling.
- **Study notes:** Demonstrates multiple overflow surfaces: parse-time numeric range and runtime computed-size math.

### `sources/base-system/coreutils/tests/truncate/truncate-owned-by-other.sh`
- **Purpose:** Demonstrates truncation permission model: writable file can be truncated even if owned by another user.
- **Important symbols/config:** `require_root_`; sets group ownership to non-root gid (`chgrp +$NON_ROOT_GID`), grants group write/search (`chmod g+w`, `chmod g+x .`), executes `truncate` as non-root via `chroot --skip-chdir --user=$NON_ROOT_USERNAME / env PATH="$PATH"`.
- **Dependencies:** `tests/init.sh` (non-root identity vars/helpers), `chroot`, permission-changing tools.
- **Integration role:** Exercises real UID/GID permission path and ownership-independent write semantics.
- **Risks:** Privileged/environment-heavy test; may be fragile where `chroot --user` behavior differs.
- **Study notes:** Valuable for security/permission regression coverage beyond single-user test environments.

### `sources/base-system/coreutils/tests/truncate/truncate-parameters.sh`
- **Purpose:** Validates option/argument combinations, parser edge cases, and selected state transitions.
- **Important symbols/config:** Negative checks for missing file/size, illegal `--size` + `--reference`, invalid `--io-blocks` usage, invalid numbers; whitespace parsing in `--size`; relative size with reference; reference-only copy; `-s -1` separated argument parsing; size assertions via `stat --format %s`.
- **Dependencies:** `tests/init.sh`, `truncate`, `stat`.
- **Integration role:** Broad CLI contract test for parser correctness and option interaction semantics.
- **Risks:** Dense multi-assert script can obscure which subcase failed without detailed logs.
- **Study notes:** High-value map of accepted vs rejected syntax and expected file-size evolution.

### `sources/base-system/coreutils/tests/truncate/truncate-relative.sh`
- **Purpose:** Checks invalid relative-size expressions are rejected.
- **Important symbols/config:** rejects mixed modifiers (`"+>0"`, `">+0"`), division/modulo by zero (`"/0"`, `"%0"`), each via `returns_ 1`.
- **Dependencies:** `tests/init.sh`, `truncate`.
- **Integration role:** Parser/validator guardrails for relative arithmetic syntax.
- **Risks:** Exit-status-only checks; diagnostics not validated.
- **Study notes:** Complements `truncate-parameters.sh` by focusing strictly on malformed relative operators.

