# Research: sources/base-system/shadow/tests/grouptools/groupadd/08_groupadd_locked_group/groupadd.test

Source group: `group-006038-5656fffb0909`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — Scenario Fixture Description (`08_groupadd_locked_group`)
- **Purpose**
  - Documents the pre-test account/group topology and test passwords for this case directory.
  - Acts as human-readable fixture notes, not executable test logic.
- **Important symbols / configuration**
  - Declares known passwords for `root` and `myuser`.
  - Describes `foo` with intentionally mixed membership/admin state across `/etc/group` vs `/etc/gshadow`:
    - membership only in one file for some groups (`users`, `tty`)
    - both admin/member combinations (`fax`, `cdrom`)
    - admin-only (`disk`)
- **Dependencies**
  - Indirectly depends on fixture files under `config/etc/*` being consistent with this narrative.
  - Used by maintainers/test readers; no direct runtime dependency in `groupadd.test`.
- **Integration role**
  - Provides context for why post-test file integrity checks matter: the dataset is non-trivial and includes split-brain group/gshadow states.
- **Risks**
  - If this description drifts from real fixture files, debugging becomes misleading.
  - Plaintext password notes are acceptable in test fixtures but should never be mistaken for production practices.
- **Study notes**
  - Verify whether every line here is reflected in `config/etc/group` and `config/etc/gshadow` for this case.
  - Check whether other grouptools tests use the same fixture pattern for consistency.

### `groupadd.test` — Locked `/etc/group` Behavior Test
- **Purpose**
  - Validates `groupadd` fails cleanly when `/etc/group` is locked (`/etc/group.lock` exists).
  - Ensures no account database files are modified on failure.
- **Important symbols / configuration**
  - `set -e`: fail-fast shell behavior.
  - Sources shared helpers:
    - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
    - `../../../common/log.sh` (`log_start`, `log_status`)
  - Trap on exit: logs failure, restores fixture, removes lock file unless success path clears trap.
  - Core assertions:
    - `groupadd foo` must fail.
    - exit status must be `10`.
    - stderr must match `data/groupadd.err`.
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match fixture baselines.
- **Dependencies**
  - External command behavior: `groupadd`, `diff`, `touch`, `cat`, `rm`, shell builtins.
  - Test harness scripts and `compare_file.pl`.
  - Writable test environment affecting real `/etc/*` (likely isolated by harness/container/chroot).
- **Integration role**
  - Negative-path regression guard for file-lock handling in shadow’s group management tools.
  - Confirms both user-visible diagnostics and transactional safety (no partial writes).
- **Risks**
  - Hardcoded expected status `10` can break if upstream error-code mapping changes.
  - Exact stderr diff is locale/message-text sensitive.
  - Direct manipulation of `/etc/*` is dangerous outside controlled test isolation.
- **Study notes**
  - Inspect `data/groupadd.err` to capture exact expected diagnostic contract.
  - Cross-check other lock-related tests (`useradd`, `groupmod`, etc.) for consistent status-code policy.
  - Confirm whether lock-file semantics are only path-existence based or include lock ownership checks elsewhere.

