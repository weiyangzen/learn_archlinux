# Research: sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/gpasswd.test

Source group: `group-005746-35b45d7d2c4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/config.txt`

- **Purpose**
  - Documents fixture credentials/context for this test case and states the initial membership condition: user `foo` is in group `users`.

- **Important symbols / configuration**
  - Commented credential notes:
    - root password: `rootF00barbaz`
    - myuser password: `myuserF00barbaz`
  - Initial state note: `user foo, in group users`.
  - No executable syntax; this is human-readable test metadata.

- **Dependencies**
  - Indirect dependency on the surrounding test harness and prepared system files that interpret/use this declared scenario.
  - No direct runtime dependency from this file alone.

- **Integration role**
  - Serves as baseline context for `gpasswd.test`, which expects a starting state where `users` has one member and then verifies transition to zero members.

- **Risks**
  - Drift risk: if actual fixture state differs from this note, test intent can become unclear even if test mechanics still run.
  - Sensitive-looking password strings are present (even if test-only), so accidental reuse would be risky in non-test environments.

- **Study notes**
  - Treat as scenario documentation, not authoritative execution logic.
  - Cross-check against expected output files (`data/group`, `data/gshadow`) to confirm the “1 -> 0 groups” transition semantics.

---

### `sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/gpasswd.test`

- **Purpose**
  - Validates that `gpasswd -M "" users` can clear the member list for group `users` (from one member to none) without unintended changes to other account databases.

- **Important symbols / configuration**
  - `set -e`: abort on first failing command.
  - Harness imports:
    - `. ../../../common/config.sh`
    - `. ../../../common/log.sh`
  - Lifecycle helpers:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Core operation:
    - `gpasswd -M "" users`
  - Assertions via comparator:
    - `compare_file.pl config/etc/passwd /etc/passwd`
    - `compare_file.pl data/group /etc/group`
    - `compare_file.pl config/etc/shadow /etc/shadow`
    - `compare_file.pl data/gshadow /etc/gshadow`

- **Dependencies**
  - External command: `gpasswd`.
  - Test harness scripts in `../../../common/`.
  - Expected fixture files under `config/etc/` and `data/`.
  - Privileged/system-file test environment that allows controlled mutation of `/etc/group` and `/etc/gshadow`.

- **Integration role**
  - Part of Shadow’s grouptools test suite; specifically a regression/behavior check for member-list replacement with an empty list.
  - Verifies both target changes (`group`, `gshadow`) and non-target stability (`passwd`, `shadow`).

- **Risks**
  - Environment-coupling: test assumes deterministic fixture setup and writable system account files in the test sandbox.
  - Command-behavior variance risk if `gpasswd` implementation or defaults differ across platforms/build options.
  - Trap only logs/restores on shell exit; abrupt external termination could bypass intended cleanup.

- **Study notes**
  - The test’s key invariant is selective mutation: only group membership stores should change.
  - Good reference for understanding expected side effects of `gpasswd -M` with an empty list.
  - Compare expected files to infer exact textual deltas in `/etc/group` and `/etc/gshadow`.

