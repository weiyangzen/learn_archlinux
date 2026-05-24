# Research: sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/useradd.test

Source group: `group-006921-701a5e0e0faa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/config.txt`

- **Purpose**: Declares the scenario baseline for a split-group test case where group password entries differ.
- **Important symbols/configuration**:
  - Commented credentials:
    - root password: `rootF00barbaz`
    - myuser password: `myuserF00barbaz`
  - State note: `user foo, in group users`
- **Dependencies**: Consumed by the surrounding test harness (`change_config`/fixture setup in common scripts), not executed directly.
- **Integration role**: Human-readable fixture descriptor for the `useradd` regression test in this directory; helps align expected `/etc/*` fixture files with scenario intent.
- **Risks**:
  - Comments can drift from actual fixture files (`config/etc/*`) and become misleading.
  - “no testsuite password” suggests auth assumptions that may be harness-sensitive.
- **Study notes**:
  - Cross-check this text against `config/etc/group` and `config/etc/gshadow` to confirm the actual “already split + differing passwd” representation.

---

### FILE: `sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/useradd.test`

- **Purpose**: Verifies `useradd -G foo foo4` fails when target group `foo` is already split and has differing group passwords.
- **Important symbols/configuration**:
  - `set -e` for strict failure behavior.
  - Harness imports: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle controls:
    - `save_config`
    - `trap '... restore_config' 0` (default failure cleanup)
    - `change_config`
    - explicit success path: `log_status ... "SUCCESS"; restore_config; trap '' 0`
  - Core assertion:
    - command must fail
    - captured `status` must equal `10`
    - stderr must match `data/useradd.err` via `diff -au`
  - Postcondition checks:
    - no mutation in `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` compared to `config/etc/*` using `compare_file.pl`.
- **Dependencies**:
  - System tools: `useradd`, `diff`, `cat`, shell utilities.
  - Test utilities: `compare_file.pl`, common harness scripts.
  - Fixtures: `data/useradd.err`, `config/etc/*`, writable `tmp/useradd.err`.
- **Integration role**: Negative regression test in Shadow’s split-group suite; enforces error handling and atomicity (no partial account DB writes on failure).
- **Risks**:
  - Exit code `10` and stderr text are implementation-specific and may change across versions/locales.
  - Requires environment where test harness safely virtualizes or restores `/etc/*`; otherwise high system-impact risk.
  - `set -e` plus grouped failure-capture logic is subtle; small edits can break intended control flow.
- **Study notes**:
  - Confirm meaning of exit code `10` in Shadow’s `useradd` error mapping.
  - Inspect sibling split-group tests to see when split groups are accepted vs rejected.
  - Validate whether stderr matching is locale-locked (likely expects C locale output).

