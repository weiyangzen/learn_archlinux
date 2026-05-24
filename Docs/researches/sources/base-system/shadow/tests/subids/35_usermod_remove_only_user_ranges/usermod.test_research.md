# Research: sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/usermod.test

Source group: `group-007114-ca9cec868216`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/config.txt`

- **Purpose**
  - Scenario description fixture for a `usermod` subid test case.
  - Documents the intended user/group topology for `foo`, including mismatches between `/etc/group` and `/etc/gshadow`.

- **Important Symbols / Configuration**
  - `foo` is described across multiple membership/admin states:
    - Member in `users` only in `/etc/group`.
    - Member in `tty` only in `/etc/gshadow`.
    - Member in `floppy`.
    - Admin of `disk`.
    - Admin+member of `fax`.
    - Admin+member of `cdrom`, with note “only in `/etc/gshadow`”.
  - The “only in …” markers imply deliberate inconsistency fixtures to verify safe behavior under partial group database divergence.

- **Dependencies**
  - Consumed indirectly by test setup helpers (`change_config` from shared scripts) that materialize test files under `/etc`.

- **Integration Role**
  - Defines preconditions for the `35_usermod_remove_only_user_ranges` test so subuid/subgid removal can be validated without altering unrelated account/group state.

- **Risks**
  - If setup tooling misapplies these mixed `/etc/group` vs `/etc/gshadow` states, test intent is weakened.
  - Human-readable config text can drift from actual fixture files if not generated/validated.

- **Study Notes**
  - Cross-check corresponding `config/etc/{group,gshadow,passwd,shadow}` fixture files to confirm this description is faithfully encoded.


## `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/usermod.test`

- **Purpose**
  - Regression/integration test ensuring `usermod` removes only `foo`’s subuid/subgid ranges, not other users’ ranges.

- **Important Symbols / Configuration**
  - `set -e`: fail-fast on command error.
  - Shared harness:
    - `. ../../common/config.sh`
    - `. ../../common/log.sh`
  - Lifecycle controls:
    - `save_config`, `change_config`, `restore_config`.
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup on exit/failure.
  - Core action:
    - `usermod -V 100000-109999 -W 100000-109999 foo`
    - `-V` and `-W` target subuid/subgid range removal for `foo`.
  - Verification:
    - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` against expected fixtures.

- **Dependencies**
  - Runtime tools: `usermod`, shell, perl compare script.
  - Test data: `config/etc/*` and `data/{subuid,subgid}`.
  - Common harness scripts in `../../common/`.

- **Integration Role**
  - Part of `shadow` `tests/subids` coverage; validates non-destructive behavior of subid range deletion in a realistic account/group fixture.

- **Risks**
  - Requires privilege and writable `/etc` in test environment; failures may be environmental, not functional.
  - Hardcoded range `100000-109999` assumes fixture alignment.
  - Validation is snapshot-based; if expected files are stale, false failures occur.
  - Cleanup depends on trap/harness correctness; interrupted runs could leave modified system files.

- **Study Notes**
  - Confirm whether complementary tests exist for:
    - removing multiple/non-contiguous ranges,
    - non-existent ranges,
    - behavior with conflicting `/etc/group` vs `/etc/gshadow` entries.
  - Review `compare_file.pl` semantics (strict vs normalized comparison) to understand sensitivity of assertions.

