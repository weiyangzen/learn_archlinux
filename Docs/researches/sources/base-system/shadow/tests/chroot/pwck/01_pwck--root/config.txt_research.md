# Research: sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config.txt

Source group: `group-004729-a3d7e2de2611`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config.txt](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config.txt)
- **Purpose**: Human-readable fixture notes describing the intended account/group inconsistencies used by this `pwck` chroot test.
- **Important symbols/configuration**:
  - Commented passwords for `root` and `myuser` document expected test credentials.
  - `user foo` lines describe asymmetric membership/admin data across `/etc/group` vs `/etc/gshadow` (including “only in …” cases), plus normal memberships/admin roles.
- **Dependencies**: Interpreted by people/maintainers; likely aligned with fixture files under `config/` and `config_chroot/` used by the test script.
- **Integration role**: Defines the scenario that should make `pwck --read-only` report account/group database issues without modifying files.
- **Risks**:
  - This file is descriptive text, not executable input; it can drift from real fixture data.
  - Password comments are plaintext test secrets (acceptable for fixtures, but still sensitive-style data).
- **Study notes**:
  - Verify consistency against actual fixture files (`config*/etc/{group,gshadow,passwd,shadow}`) when debugging failures.
  - Use it as intent documentation for why exit status `2` is expected.

### [sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/pwck.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/pwck.test)
- **Purpose**: End-to-end shell test ensuring `pwck` can validate account files inside a chroot via `--root`, in read-only mode, and emit expected errors.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior.
  - `trap ... 0`: default failure cleanup/logging, replaced with empty trap on success.
  - `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`: lifecycle helpers from shared test framework.
  - Core command: `pwck --read-only --root $PWD/tmp/root >tmp/pwck.out`; expected to fail and return status `2`.
  - Output assertion: `diff -au data/pwck.out tmp/pwck.out`.
  - Integrity assertions: `compare_file.pl` checks host `/etc/*` and chroot `tmp/root/etc/*` against expected configs.
- **Dependencies**:
  - Local scripts: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - External tools: `pwck`, `diff`, POSIX shell utilities.
  - Fixture layout: `config/`, `config_chroot/`, `data/pwck.out`, `tmp/`.
- **Integration role**: Regression test in Shadow’s chroot `pwck` suite; validates error reporting and non-modification guarantees under chrooted checks.
- **Risks**:
  - Strict full-output diff can be brittle across message wording/locale/version changes.
  - Cleanup is manual for lock/backup files; missed artifacts could taint subsequent tests.
  - Assumes helper scripts correctly isolate and restore real `/etc` data.
- **Study notes**:
  - If flaky, inspect `data/pwck.out` and locale/environment assumptions first.
  - Confirm helper implementations to understand how host vs chroot files are staged and restored.


