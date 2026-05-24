# Research: sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/userdel.test

Source group: `group-007550-adeb24d00992`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (`sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/config.txt`)

### Purpose
Declares precondition for the test fixture: user `foo` must already exist before test execution.

### Important symbols/configuration
- `user foo exists`: a declarative test-environment requirement consumed by the shadow test harness.

### Dependencies
- Depends on harness logic that parses `config.txt` and provisions/verifies system accounts before running `userdel.test`.

### Integration role
- Ensures `userdel -r foo` is meaningful and deterministic; without this precondition, test behavior would diverge (e.g., failing early because user is missing).

### Risks
- If harness/user provisioning drifts (UID/GID/home mismatch), downstream file ownership and deletion assertions in `userdel.test` may fail for environmental reasons rather than product behavior.

### Study notes
- Treat this file as contract-level setup metadata, not executable logic.
- For similar tests, verify corresponding user/group fixture assumptions in harness docs/scripts.


## `userdel.test` (`sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/userdel.test`)

### Purpose
Regression test for `userdel -r`: deleting user `foo` should remove `/home/foo` and symlinks inside it, but must **not** delete symlink targets (`/home/bar` directory, `/home/baz` file).

### Important symbols/configuration
- `set -e`: fail fast on command errors.
- Harness sourcing:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Cleanup/error traps are progressively extended to remove created paths and restore account DB config.
- Key command under test: `userdel -r foo`
- Expected stderr validation: `diff -au data/userdel.err tmp/userdel.err`
- Account DB validation:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
- Filesystem assertions:
  - `/home/foo` absent
  - `/home/bar` still directory
  - `/home/baz` still file

### Dependencies
- System tools: `mkdir`, `touch`, `ln`, `chown`, `diff`, `cat`, `test`, `rm`.
- Shadow suite utilities and expected-data files (`data/*`, `tmp/*`).
- Requires root-level privileges/effective permissions to modify `/etc/*` account files and `/home`.

### Integration role
- Sits in shadow `tests/usertools` as a behavior/specification check for safe recursive home cleanup semantics.
- Guards against dangerous regressions where `userdel -r` might follow symlinks and remove external data.

### Risks
- Strong host coupling: direct writes under `/home` and `/etc` can be unsafe outside isolated test environments.
- Trap redefinitions are repetitive; ordering mistakes could leave partial cleanup if modified incorrectly.
- Exact stderr diff is brittle across localization/message wording changes.
- Assumes `/home/foo`, `/home/bar`, `/home/baz` are disposable; collisions in non-isolated env could cause data loss.

### Study notes
- Core safety invariant: home-tree symlinks are unlinked as path entries, not dereferenced for deletion.
- Good example of combining message-level assertions with state-level checks (account DB + filesystem).
- If extending, consider unique temp home paths or sandboxing to reduce environmental risk.

