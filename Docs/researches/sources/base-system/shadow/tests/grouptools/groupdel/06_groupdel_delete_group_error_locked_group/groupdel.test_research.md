# Research: sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/groupdel.test

Source group: `group-006137-a85633647a9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/config.txt`

**Purpose**
- Defines the test fixture state for the `groupdel` locked-group-file error scenario.

**Important symbols / configuration**
- Comments document known credentials for the test environment (`root`, `myuser`), but they are metadata, not executable test logic.
- Declares `user foo, in group users`; this supplies a valid target context so `groupdel foo` is meaningful in the paired test.

**Dependencies**
- Consumed indirectly by the common test harness (`save_config` / `change_config` / `restore_config`) in `groupdel.test`.
- Relies on generated `config/etc/*` snapshots (referenced later by file-compare checks).

**Integration role**
- Acts as baseline identity/account data to verify that a lock failure does **not** mutate `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Risks**
- Human-readable fixture line (`user foo, in group users`) depends on parser behavior outside this file; format drift could silently alter setup.
- Password comments can become stale and mislead debugging if environment defaults change.

**Study notes**
- This file is setup-only; behavioral assertions are entirely in `groupdel.test`.

---

## `groupdel.test` — `sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/groupdel.test`

**Purpose**
- Verifies `groupdel` fails correctly when `/etc/group` is locked (`/etc/group.lock` exists).

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior.
- `trap '... restore_config; rm -f /etc/group.lock' 0`: cleanup + failure logging on exit.
- `touch /etc/group.lock`: injects lock condition.
- `groupdel foo 2>tmp/groupdel.err && exit 1 || { status=$?; }`: captures nonzero exit status while preserving test flow.
- `test "$status" = "10"`: asserts expected error code for lock-related failure.
- `diff -au data/groupdel.err tmp/groupdel.err`: asserts stderr text matches golden output.
- `compare_file.pl ... /etc/{passwd,group,shadow,gshadow}`: asserts no account DB mutation.

**Dependencies**
- `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`).
- `../../../common/log.sh` (`log_start`, `log_status`).
- `../../../common/compare_file.pl`.
- External command under test: `groupdel`.
- Expected stderr fixture: `data/groupdel.err`.

**Integration role**
- Negative-path regression test in shadow’s grouptools suite, ensuring lock handling is safe, deterministic, and non-destructive.

**Risks**
- Hardcoded status `10` may be implementation/version-specific; could break on semantic changes.
- Exact stderr diff is locale/message-fragile.
- Uses real `/etc/*` paths; safety depends completely on harness isolation/chroot/container guarantees.

**Study notes**
- Good example of three-layer assertion pattern: exit code + message + filesystem invariants.
- The lock file is explicitly removed before post-checks, isolating cleanup from behavior assertions.

