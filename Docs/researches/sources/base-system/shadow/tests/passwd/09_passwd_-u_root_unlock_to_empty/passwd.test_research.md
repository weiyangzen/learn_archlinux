# Research: sources/base-system/shadow/tests/passwd/09_passwd_-u_root_unlock_to_empty/passwd.test

Source group: `group-006859-a786c56e92ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/09_passwd_-u_root_unlock_to_empty/passwd.test`

**Purpose**
- Regression/behavior test for `passwd -u`: verifies unlock operation is rejected when it would result in a passwordless account.
- Confirms both API behavior (exit status + stderr) and system state safety (no account database mutations).

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failures.
- `cd $(dirname $0)`: runs relative to test directory.
- Sources shared helpers:
  - `../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../common/log.sh` (`log_start`, `log_status`)
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default exit handler to mark failure and rollback.
- Core assertion flow:
  - `passwd -u foo 2> tmp/passwd.err && exit 1 || status=$?`  
    (expects failure; success is forced to fail test)
  - `test "$status" = "3"`: required exit code.
  - `diff -au data/passwd.err tmp/passwd.err`: exact stderr match.
- Integrity checks:
  - `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*`.

**Dependencies**
- Runtime tools: `passwd`, `diff`, `cat`, POSIX shell.
- Test infra scripts: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixture files: `data/passwd.err`, `config/etc/*`.
- Writable `tmp/` directory.

**Integration role**
- Part of shadow’s passwd test matrix validating secure failure semantics.
- Acts as a guard that failed unlock attempts do not alter account databases.

**Risks / fragility**
- Exact stderr diff is sensitive to localization/version text changes.
- Hard-coded exit code `3` may vary across implementations.
- Directory name references `root`, but command targets `foo`; can confuse intent unless fixture setup explains it.

**Study notes**
- Uses a classic shell pattern to assert command failure while capturing status.
- Ensures transactional behavior: explicit rollback on failure path, explicit success log + rollback + trap clear on pass.

