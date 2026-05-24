# Research: sources/base-system/shadow/tests/usertools/24_usermod_locked_passwd/usermod.test

Source group: `group-007402-920fb4979c50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/24_usermod_locked_passwd/config.txt`

- **Purpose**: Empty per-test config overlay file.
- **Important symbols/configuration**: None defined here.
- **Dependencies**: Implicitly consumed by the shared test harness (`save_config` / `change_config` / `restore_config`) if that harness scans this path.
- **Integration role**: Acts as a placeholder so this test case can rely on default fixture behavior without extra per-test config directives.
- **Risks**: Because it is empty, required setup must come from shared/common config; if common defaults change, this test may drift unexpectedly.
- **Study notes**: Validate in harness code whether an empty `config.txt` is intentional no-op versus mandatory file-presence contract.

### FILE: `sources/base-system/shadow/tests/usertools/24_usermod_locked_passwd/usermod.test`

- **Purpose**: Verifies `usermod -G` fails safely when `/etc/passwd` is locked (`/etc/passwd.lock` exists), and that account databases remain unchanged.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `log_start`, `log_status`: test lifecycle logging.
  - `save_config`, `change_config`, `restore_config`: fixture/environment setup and teardown from shared test framework.
  - `trap '...; restore_config; rm -f /etc/passwd.lock' 0`: cleanup + failure logging on exit.
  - `status`: captures failing `usermod` exit code.
- **Dependencies**:
  - Shared scripts: `../../common/config.sh`, `../../common/log.sh`.
  - Tools/files: `usermod`, `diff`, `touch`, `cat`, `test`, `../../common/compare_file.pl`.
  - Expected stderr fixture: `data/usermod.err`.
  - System files under test: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Integration role**: Negative regression test in Shadow’s usertools suite; confirms locking semantics and non-mutating behavior under lock contention.
- **Risks**:
  - Operates on `/etc/*` paths, so correctness depends on harness isolation/chroot; unsafe outside controlled test env.
  - Exit code expectation is strict (`1`), so implementation changes to error-code taxonomy can break test.
  - Stderr diff is exact; minor wording/localization changes can cause false failures.
- **Study notes**:
  - The command intentionally expects failure: `usermod ... && exit 1 || { status=$?; }`.
  - Post-condition checks are strong: all four account DB files are compared against fixture snapshots.
  - Cleanup is robust (`rm -f /etc/passwd.lock` before and in trap) to avoid lock-file leakage across tests.

