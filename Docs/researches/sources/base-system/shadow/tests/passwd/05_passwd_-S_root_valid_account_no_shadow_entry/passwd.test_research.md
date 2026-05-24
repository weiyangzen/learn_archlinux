# Research: sources/base-system/shadow/tests/passwd/05_passwd_-S_root_valid_account_no_shadow_entry/passwd.test

Source group: `group-006847-3043a0098369`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/05_passwd_-S_root_valid_account_no_shadow_entry/passwd.test`

**Purpose**
- Validates `passwd -S foo` behavior when run as root for a valid account that has no shadow entry.
- Confirms output matches a golden file and that account databases are not modified by the status query.

**Important Symbols / Configuration**
- `set -e`: fail fast on any command error.
- `log_start`, `log_status` (from `../../common/log.sh`): structured test lifecycle logging.
- `save_config`, `change_config`, `restore_config` (from `../../common/config.sh`): snapshot/prepare/restore system auth files for isolated test state.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: default exit trap to mark failure and restore config unless explicitly cleared.
- Expected output fixture: `data/passwd.out`.
- Runtime output artifact: `tmp/passwd.out`.

**Dependencies**
- Shell helpers: `../../common/config.sh`, `../../common/log.sh`.
- Perl comparator: `../../common/compare_file.pl`.
- System tools: `passwd`, `diff`, `cat`, `rm`.
- Test fixtures under `config/etc/*` and `data/passwd.out`.

**Integration Role**
- Part of Shadow’s `passwd` test matrix, specifically the `-S` status-report path.
- Serves as a regression guard for read-only account status queries and ensures no side effects on `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Uses shared harness conventions (logging, config mutation, cleanup), so it fits into broader repository test orchestration.

**Risks / Fragility**
- Exact output diff is locale/version-sensitive; formatting or wording changes in `passwd` can fail test despite correct semantics.
- Assumes presence and correctness of user `foo` in the prepared config; fixture drift can cause misleading failures.
- Uses relative paths and `cd $(dirname $0)`; execution context assumptions may break in unusual runners.
- Exit trap logic depends on reaching explicit success path (`trap '' 0`); abrupt termination still relies on shell trap behavior.

**Study Notes**
- This is a read-only verification pattern: run command, compare output, then assert all auth DB files unchanged.
- The test demonstrates strong cleanup discipline: save, mutate, verify, restore.
- For debugging failures, first inspect `tmp/passwd.out` vs `data/passwd.out`, then verify `change_config` created expected account state.

