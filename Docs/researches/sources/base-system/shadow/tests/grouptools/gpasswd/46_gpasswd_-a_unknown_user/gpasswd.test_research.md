# Research: sources/base-system/shadow/tests/grouptools/gpasswd/46_gpasswd_-a_unknown_user/gpasswd.test

Source group: `group-005918-90df46cc6023`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/46_gpasswd_-a_unknown_user/config.txt`

### Purpose
Defines the test fixture state for validating `gpasswd -a` behavior when adding a non-existent user.

### Important symbols / configuration
- Commented credential hints:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Group/user relationship matrix for `foo`, including intentionally split membership/admin data across `/etc/group` and `/etc/gshadow`:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - regular membership in `floppy`
  - admin in `disk`
  - admin+member in `fax`
  - admin+member in `cdrom` only in `/etc/gshadow`

### Dependencies
- Consumed by test harness setup (`change_config` / config materialization from `config/etc/*` in this case directory).
- Relies on shadow test framework conventions for parsing fixture descriptors.

### Integration role
Provides a mixed-consistency baseline to ensure failed `gpasswd -a` does not mutate any account/group databases, even when `/etc/group` and `/etc/gshadow` contain asymmetric entries.

### Risks
- Asymmetric fixture data can hide assumptions in tooling that expects strict `/etc/group` ↔ `/etc/gshadow` parity.
- Password hints in plaintext comments are acceptable for tests but risky if reused outside isolated fixtures.

### Study notes
- This fixture is designed to exercise “no-op on failure” against nontrivial group metadata, not just a minimal single-group setup.


## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/46_gpasswd_-a_unknown_user/gpasswd.test`

### Purpose
End-to-end negative test: `gpasswd -a foooo users` must fail when user `foooo` does not exist.

### Important symbols / configuration
- `set -e`: strict failure behavior.
- Framework imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Core assertion flow:
  - Run command and capture stderr: `gpasswd -a foooo users 2>tmp/gpasswd.err`
  - Expect nonzero exit; capture `status`
  - Assert `status == 3` (`E_BAD_ARG`)
  - Diff stderr against golden file: `data/gpasswd.err`
- State integrity checks:
  - Compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` with fixture copies using `compare_file.pl`.

### Dependencies
- `gpasswd` binary under test.
- Common test helpers (`config.sh`, `log.sh`, `compare_file.pl`).
- Golden stderr file `data/gpasswd.err`.
- Writable `tmp/` directory.

### Integration role
Acts as a regression guard for CLI error semantics and transactional safety: invalid add-user operation must return expected code/message and leave all account DB files unchanged.

### Risks
- Exit-code coupling (`3`) may break if project error-code mappings change.
- Message diff is locale/text-fragile; wording changes can fail test without behavioral regression.
- Relies on exact file byte equality, which can be sensitive to benign formatting/order differences.

### Study notes
- Good pattern for negative-path tests: check command failure, error contract, and full post-condition immutability of system files.

