# Research: sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/useradd.test

Source group: `group-007965-1b3e16807c1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/config.txt`
- **Purpose**: Defines the initial account/group state fixture for test case `68_useradd-s_empty`, focused on validating `useradd -s ""`.
- **Important symbols/configuration**:
  - Commented credential hints for `root` and `myuser` (test harness metadata).
  - Deliberately irregular group membership/admin layout for `foo`:
    - membership only in `/etc/group` (`users`)
    - membership only in `/etc/gshadow` (`tty`)
    - normal membership (`floppy`)
    - admin-only (`disk`)
    - admin + member (`fax`)
    - admin + member only in `/etc/gshadow` (`cdrom`)
- **Dependencies**: Consumed by the shared test harness config loader (`change_config` from common scripts), which materializes `/etc/{passwd,group,shadow,gshadow}` test state.
- **Integration role**: Establishes non-trivial group/gshadow consistency conditions so the test can detect unintended side effects from `useradd` while setting an empty shell.
- **Risks**:
  - Fixture intentionally uses inconsistent `/etc/group` vs `/etc/gshadow` entries; tools that auto-reconcile may alter expectations.
  - Password comments are sensitive-style metadata (even if test-only); avoid reusing outside isolated test envs.
- **Study notes**: This fixture is primarily about **regression surface preservation** around group databases, not just shell-field behavior.

## `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/useradd.test`
- **Purpose**: End-to-end regression test proving `useradd -s "" foo` is accepted and produces exact expected account database outputs.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: imports harness utilities.
  - `save_config` / `change_config` / `restore_config`: snapshot, apply fixture, and restore system files.
  - `trap '... restore_config' 0`: guarantees cleanup and failure logging on exit.
  - `useradd -s "" foo`: core behavior under test (empty shell).
  - `compare_file.pl data/* /etc/*`: strict file-level assertions for `passwd`, `group`, `shadow`, `gshadow`.
- **Dependencies**:
  - Shadow test common scripts and Perl comparator.
  - `useradd` executable and permission to modify account DB files in test environment.
  - Expected golden files under `data/`.
- **Integration role**: Acts as a targeted compatibility test in the `shadow` usertools suite, ensuring empty-shell handling does not regress and that related DB files stay consistent with known-good outputs.
- **Risks**:
  - Brittle to formatting/order differences in `/etc/*` files across environments.
  - Requires isolated test context; running on a live host could be destructive.
  - Exit trap handles restoration, but abrupt external termination could still leave transient state.
- **Study notes**:
  - Key assertion style is **full-file diff**, so this test catches collateral changes beyond shell field.
  - Useful reference for how this suite validates behavior: arrange fixture, run one command, compare all four account DB files.

