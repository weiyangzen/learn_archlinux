# Research: sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/useradd.test

Source group: `group-006927-56ee619b0370`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/config.txt`

- **Purpose**
  - Declares test fixture assumptions for a `shadow` split-groups scenario where user `foo` is present in `users`, supporting a case where group membership may already be split across multiple group-file lines.

- **Important symbols / configuration**
  - Commented credential hints:
    - `root` password marker
    - `myuser` password marker
    - Note that testsuite password is intentionally absent.
  - Human-readable fixture note: `user foo, in group users`.

- **Dependencies**
  - Consumed indirectly by the test harness (`change_config`/fixture setup from common scripts), not executed itself.
  - Relies on companion `data/*` expected files in the same test directory for final state checks.

- **Integration role**
  - Provides scenario context for `useradd.test`; helps ensure `/etc/group` starts in a pre-split/edge state before running `useradd -G foo foo4`.

- **Risks**
  - Mostly free-form text; if harness parsing expectations are strict elsewhere, ambiguous prose could drift from actual fixture state.
  - Password comments can become stale and mislead debugging if backing fixture generation changes.

- **Study notes**
  - Treat as metadata + operator hint file; authoritative expected behavior is validated through `data/passwd`, `data/group`, `data/shadow`, `data/gshadow` comparisons.

---

## FILE: `sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/useradd.test`

- **Purpose**
  - Regression test ensuring `useradd` correctly adds a new user (`foo4`) with supplemental group `foo` when that target group is already in a split representation and a user exists in both split lines.

- **Important symbols / configuration**
  - `set -e`: hard-fail on first command error.
  - Sources shared harness:
    - `../../common/config.sh`
    - `../../common/log.sh`
  - Key harness calls:
    - `log_start`, `log_status`
    - `save_config`, `change_config`, `restore_config`
  - Safety/cleanup:
    - `trap '...; restore_config' 0` for guaranteed restore on exit.
  - Core operation:
    - `useradd -G foo foo4`
  - Assertions:
    - `../../common/compare_file.pl` against expected `data/{passwd,group,shadow,gshadow}`.

- **Dependencies**
  - External system tool: `useradd`.
  - Test harness scripts and Perl comparator.
  - Expected output fixtures under local `data/`.
  - Requires writable test environment that can stage/restore account databases.

- **Integration role**
  - Part of `shadow` split-groups test suite; validates end-to-end account database updates across all four critical files after group-assignment mutation.

- **Risks**
  - Environment-sensitive: direct interaction with `/etc/{passwd,group,shadow,gshadow}` via harness staging can fail under restricted/containerized setups.
  - Tight full-file comparisons can produce brittle failures for benign ordering/format differences if fixture generation or defaults change.
  - Trap on EXIT logs failure unless explicitly cleared; script correctly clears at end, but early non-fatal changes to flow could misreport.

- **Study notes**
  - Good template for fixture-driven system-account regression tests:
    - stage config
    - perform one mutation
    - compare all impacted auth/group databases
    - always restore system state.

