# Research: sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/groupadd.test

Source group: `group-006054-68b5d6ce9d92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config.txt`

**Purpose**
- Defines the fixture state for this test case: expected account/group relationships before running `groupadd` with an invalid negative GID.

**Important Symbols / Configuration**
- Commented credential hints for test environment users (`root`, `myuser`).
- User/group mapping notes for `foo`, including intentionally asymmetric membership between `/etc/group` and `/etc/gshadow` (e.g., `users` only in group, `tty` only in gshadow).
- These asymmetries appear intentional to validate that test setup preserves nuanced file states.

**Dependencies**
- Consumed indirectly by shared test harness functions (`change_config`, `save_config`, `restore_config`) from `../../../common/config.sh`.
- Works with snapshot files under `config/etc/*` used later for file integrity comparisons.

**Integration Role**
- Serves as declarative setup context for this single negative-GID `groupadd` scenario.
- Helps ensure post-test comparisons detect unintended side effects across passwd/group/shadow/gshadow.

**Risks**
- If fixture and expected snapshots diverge, test may fail for environment drift rather than `groupadd` behavior.
- Asymmetric group/gshadow entries may be fragile if upstream tooling “normalizes” these files.

**Study Notes**
- Treat this as a state-description artifact, not executable logic.
- Cross-check with `config/etc/*` and `data/groupadd.err` when debugging failures.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/groupadd.test`

**Purpose**
- Verifies `groupadd` rejects a negative GID (`-1002`) as invalid numeric input.

**Important Symbols / Configuration**
- `set -e`: aborts on unexpected command failures.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup-on-exit.
- Core assertions:
  - `groupadd -g -1002 foo` must fail.
  - Captured exit code must equal `3`.
  - stderr must match golden file `data/groupadd.err` via `diff -au`.
  - System files must remain unchanged via `compare_file.pl` against `config/etc/{passwd,group,shadow,gshadow}`.

**Dependencies**
- Runtime tools: `groupadd`, `diff`, shell utilities, Perl script `../../../common/compare_file.pl`.
- Test data paths: `tmp/groupadd.err`, `data/groupadd.err`, `config/etc/*`.
- Relies on shared test framework behavior in `common/`.

**Integration Role**
- Negative-input validation case within Shadow’s grouptools test matrix.
- Confirms both error signaling (status/message) and transactional safety (no file mutations).

**Risks**
- Exit code `3` is implementation-specific; upstream behavior changes could break test even if rejection still occurs.
- Exact stderr diff is locale/text-sensitive.
- Trap usage with `set -e` can mask root cause if cleanup/logging fails.
- Requires writable/controlled test environment touching real `/etc/*` paths (likely sandboxed by harness).

**Study Notes**
- Failure triage order: check status mismatch, then stderr diff, then file mutation diffs.
- If porting across distros/versions, verify expected error text and exit-code contract first.

