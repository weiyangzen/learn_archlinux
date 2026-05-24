# Research: sources/base-system/shadow/tests/convtools/21_pwunconv_keep_passwd_password/pwunconv.test

Source group: `group-005087-309b8bf96dd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/21_pwunconv_keep_passwd_password/config.txt`

- **Purpose**: Defines the test fixture scenario: user `foo` has a password present in both `/etc/passwd` and `/etc/shadow`.
- **Important symbols/configuration**:
  - `foo`
  - Password state in `/etc/passwd` is explicitly **not** placeholder-only (`x`), matching the test title/intent.
- **Dependencies**: Consumed by the test harness setup (`change_config` flow in shared scripts), not directly executable.
- **Integration role**: Encodes the edge case that `pwunconv` should preserve passwd-side password fields when they are real values.
- **Risks**:
  - Ambiguity if fixture generators interpret this line differently across environments.
  - If fixture data drifts, test intent and actual asserted behavior can diverge.
- **Study notes**:
  - This file is scenario metadata; the concrete expected output is validated in `data/passwd` and related fixture files referenced by the test script.

---

### FILE: `sources/base-system/shadow/tests/convtools/21_pwunconv_keep_passwd_password/pwunconv.test`

- **Purpose**: End-to-end regression test ensuring `pwunconv` keeps an existing non-`x` password from `/etc/passwd` while unmerging shadow data.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - Shared harness includes:
    - `. ../../common/config.sh`
    - `. ../../common/log.sh`
  - Lifecycle calls:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Cleanup trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0` (on exit unless cleared).
- **Dependencies**:
  - External command: `pwunconv`
  - Test utility: `../../common/compare_file.pl`
  - Fixture files: `data/passwd`, `config/etc/group`, `config/etc/gshadow`
  - System paths under test: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
- **Integration role**:
  - Part of `shadow` conversion-tools test suite (`convtools`), validating passwd/shadow round-trip correctness and preventing credential-field regressions.
- **Risks**:
  - Operates on real `/etc/*` paths; correctness relies on harness isolation/sandboxing.
  - Root privileges/environment assumptions are implicit.
  - Trap on EXIT (`0`) requires careful ordering; missed `trap '' 0` would report false failure paths.
- **Study notes**:
  - Assertions cover:
    1. `pwunconv` execution succeeds.
    2. `/etc/passwd` matches expected output (key behavior under test).
    3. `/etc/group` and `/etc/gshadow` remain expected.
    4. `/etc/shadow` is removed (`test ! -f /etc/shadow`).
  - Test name/log string indicates exact edge case: keep passwd password when field is not `'x'`.

