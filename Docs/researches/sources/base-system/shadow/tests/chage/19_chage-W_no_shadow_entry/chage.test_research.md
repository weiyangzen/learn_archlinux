# Research: sources/base-system/shadow/tests/chage/19_chage-W_no_shadow_entry/chage.test

Source group: `group-004602-90ced221dd01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/19_chage-W_no_shadow_entry/chage.test`

- **Purpose**: Regression/integration test for `chage -W` when target user (`bin`) has no shadow entry. The expected behavior is that `chage` creates/populates the missing `/etc/shadow` entry without unintended changes elsewhere.
- **Important symbols/config**:
  - `set -e`: fail fast on any command error.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: pulls shared test harness functions.
  - `log_start`, `log_status`: standardized test logging.
  - `save_config`, `change_config`, `restore_config`: snapshot/prepare/rollback of test system files.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: default exit handler to mark failure and restore files unless explicitly cleared.
  - `chage -W 12 bin`: action under test.
  - `../../common/compare_file.pl ...`: golden-file assertions for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared shell helpers in `tests/common/`.
  - Perl compare utility `compare_file.pl`.
  - Fixture files: `data/passwd`, `data/shadow`, `config/etc/group`, `config/etc/gshadow`.
  - A writable test environment that can stage and compare `/etc/*` auth files.
- **Integration role**: Part of the `shadow` test suite validating `chage` behavior against NSS/account database consistency. This test specifically guards a corner case in shadow entry creation.
- **Risks / fragility**:
  - Test assumes specific baseline user (`bin`) and exact file formatting/order.
  - Echo text says “mindays” while `-W` is warning-days; misleading log text can confuse diagnosis.
  - Strong dependence on harness correctness (`change_config` semantics are not visible here).
- **Study notes**:
  - The trap pattern implements “fail-by-default”: success path logs success, restores config, then clears trap.
  - Assertions verify no collateral mutations in passwd/group/gshadow while shadow is updated as expected.

## `sources/base-system/shadow/tests/chage/19_chage-W_no_shadow_entry/config.txt`

- **Purpose**: Minimal fixture input for this case; defines a group entry `foo` with `GID 1000`.
- **Important symbols/config**:
  - `group foo, GID 1000`: declarative test data consumed by the common config machinery (exact parser/format handled elsewhere).
- **Dependencies**:
  - Implicitly consumed by shared test setup (`change_config` or related helper logic).
- **Integration role**: Provides deterministic group-state context so the test can assert `/etc/group` and `/etc/gshadow` remain unchanged/known after running `chage`.
- **Risks / fragility**:
  - Very sparse fixture; if common defaults change, this file alone may not fully document effective runtime state.
- **Study notes**:
  - Keep in mind this is partial configuration; full environment likely comes from common fixtures plus this override.

