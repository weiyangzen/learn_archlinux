# Research: sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/useradd.test

Source group: `group-007853-a62dcce12a14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/config.txt`

- **Purpose**: Defines the pre-test account/group state used by this test fixture. It documents expected baseline identities and split group membership/admin entries across `/etc/group` and `/etc/gshadow`.
- **Important symbols/configuration**:
  - Commented credentials for test identities (`root`, `myuser`), likely for shared test harness assumptions.
  - User/group mapping notes for `foo`:
    - `users` only in `/etc/group`
    - `tty` only in `/etc/gshadow`
    - `floppy` normal membership
    - `disk` as admin
    - `fax` as admin + member
    - `cdrom` admin + member only in `/etc/gshadow`
- **Dependencies**: Consumed indirectly by harness setup (`change_config`) and later comparisons against `config/etc/group` and `config/etc/gshadow`.
- **Integration role**: Provides a deliberately inconsistent/mixed group-state fixture to validate how `useradd` behaves when defaults are invalid and group metadata is split across files.
- **Risks**:
  - Comments are human-readable spec, not executable assertions; drift between comments and real fixture files is possible.
  - Split-only entries (`only in /etc/group` vs `only in /etc/gshadow`) are fragile and may break if parser/normalization behavior changes.
- **Study notes**:
  - Cross-check this text against actual `config/etc/group` and `config/etc/gshadow` to confirm fixture truth.
  - The directory name references `INACTIVE invalid`, but this file mostly encodes group topology; likely part of a broader invalid-default test matrix.

### `sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/useradd.test`

- **Purpose**: Negative test ensuring `useradd -N foo` fails with a usage message under this fixture/configuration, and that account DB files remain unchanged.
- **Important symbols/configuration**:
  - `set -e`: aborts on first failing command.
  - `save_config` / `change_config` / `restore_config`: harness lifecycle for sandboxing system files.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees cleanup + failure logging on early exit.
  - Command under test: `useradd -N foo 2>tmp/usage.out`.
  - Assertions:
    - `diff -au data/usage.out tmp/usage.out` for exact stderr usage text.
    - `compare_file.pl` checks:
      - `data/passwd` vs `/etc/passwd`
      - `config/etc/group` vs `/etc/group`
      - `data/shadow` vs `/etc/shadow`
      - `config/etc/gshadow` vs `/etc/gshadow`
- **Dependencies**:
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - Golden data files in `data/` and `config/etc/`.
  - Runtime `useradd` binary and writable test environment for `/etc/*` replacement/mocking.
- **Integration role**: Part of shadow’s `usertools/useradd` regression suite; verifies CLI failure mode and non-mutation guarantees when defaults are invalid.
- **Risks**:
  - Exact usage-message diff is brittle across localization/version/help-text changes.
  - Test intent text (`"GROUP default value"`) appears inconsistent with directory name (`INACTIVE_invalid2`), which may confuse maintenance.
  - Relies on harness correctly virtualizing `/etc`; misconfigured environment could cause host-side side effects or false failures.
- **Study notes**:
  - Inspect sibling tests in `40_useradd_default_*` to map naming/intent consistency.
  - Confirm whether expected failure is specifically tied to `INACTIVE` parsing or broader default-config validation path.

