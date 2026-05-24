# Research: sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/gpasswd.test

Source group: `group-005766-c9205545e81f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — baseline account/group fixture notes
- **Purpose**: Documents the expected credential/setup context for this test case, plus the precondition that user `foo` is in group `users`.
- **Important symbols/configuration**:
  - Commented credentials:
    - root password: `rootF00barbaz`
    - myuser password: `myuserF00barbaz`
  - Stated membership precondition: `user foo, in group users`.
- **Dependencies**: Consumed indirectly by the surrounding shadow test harness/fixtures for `gpasswd` test data setup.
- **Integration role**: Provides human-readable fixture intent for the `06_gpasswd_change_member_list` scenario; helps explain expected before-state for `/etc/group` and `/etc/gshadow` transitions.
- **Risks**:
  - If fixture data and this note drift apart, tests may still run but become harder to reason about.
  - Plaintext password comments are acceptable in isolated test fixtures but should never be reused outside test scope.
- **Study notes**:
  - This file is descriptive metadata, not executable logic.
  - Key behavior under test depends on the initial membership (`foo` in `users`) being correctly provisioned elsewhere.

### `gpasswd.test` — member-list replacement test (`-M`)
- **Purpose**: Validates that `gpasswd -M` can replace group `users` membership with exactly `root,daemon` (described as “2 -> 2 groups” in test label).
- **Important symbols/configuration**:
  - `set -e`: hard-fail on command errors.
  - Harness imports:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle helpers:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Safety trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0` to restore system files on exit/failure.
  - Core command:
    - `gpasswd -M root,daemon users`
  - File integrity checks via `compare_file.pl`:
    - `config/etc/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`
- **Dependencies**:
  - System tool: `gpasswd`.
  - Perl comparator script: `../../../common/compare_file.pl`.
  - Test fixture directories: `config/` and `data/`.
  - Shell helpers from shared common scripts.
- **Integration role**:
  - Acts as one scenario in shadow’s grouptools test matrix, asserting controlled side effects:
    - membership files (`group`, `gshadow`) should change to expected outputs,
    - password files (`passwd`, `shadow`) should remain unchanged.
- **Risks**:
  - Requires privilege/environment capable of writing `/etc/{group,gshadow}` in test context.
  - Relative paths make invocation location-sensitive (mitigated by `cd $(dirname $0)`).
  - If `trap` cleanup is bypassed (abnormal termination), local test environment state could remain modified.
- **Study notes**:
  - Good example of stateful system-test pattern: snapshot -> mutate -> assert full-file equality -> restore.
  - The explicit unchanged checks for `/etc/passwd` and `/etc/shadow` are important regression guards for unintended side effects.

