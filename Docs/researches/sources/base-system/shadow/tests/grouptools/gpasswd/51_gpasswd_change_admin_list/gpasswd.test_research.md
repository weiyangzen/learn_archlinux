# Research: sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/gpasswd.test

Source group: `group-005938-d291883bb277`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/config.txt`

### Purpose
Defines the initial test fixture context for a `gpasswd` admin-list change scenario on group `users`.

### Important Symbols / Configuration
- Commented credential hints:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- State declaration: `user foo, in group users`
- Note: `# no testsuite password` indicates no extra test-suite-level password setup is expected here.

### Dependencies
- Consumed by surrounding test harness/scripts as fixture metadata.
- Relies on prebuilt fixture files under sibling `config/` and `data/` directories (referenced by the test script).

### Integration Role
Provides human-readable setup assumptions that align with the executable test (`gpasswd.test`) and expected file snapshots.

### Risks
- Credentials in plain text comments (even for test fixtures) can normalize insecure patterns.
- If fixture state drifts from actual `config/etc/*` snapshots, the test can become misleading.

### Study Notes
- Treat this file as scenario documentation, not executable logic.
- Verify consistency with expected `/etc/group` and `/etc/gshadow` snapshots when debugging failures.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/gpasswd.test`

### Purpose
End-to-end regression test ensuring `gpasswd -A foo users` correctly updates the admin list (documented as “1 -> 1 users”) without unintended changes to other account files.

### Important Symbols / Configuration
- Shell safety: `set -e` (abort on first failing command).
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `gpasswd -A foo users`
- Assertions via:
  - `../../../common/compare_file.pl` against:
    - `config/etc/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- External command: `gpasswd`
- Perl comparator: `compare_file.pl`
- Shared test harness scripts in `tests/common/`
- Writable system-like `/etc/*` test environment (likely sandboxed/chrooted by harness).

### Integration Role
Acts as one scenario within Shadow’s grouptools test suite, validating targeted `gshadow` mutation while guarding against regressions in `passwd/group/shadow`.

### Risks
- Uses `trap ... 0` (EXIT); if not carefully maintained, cleanup/logging behavior can be confusing during partial edits.
- Assumes deterministic file ordering/formatting in compared files; harmless formatting changes may fail test.
- Executes privileged account/group operations; unsafe outside controlled test environment.

### Study Notes
- Key invariant: only admin list for `users` should change as expected; unrelated account DB files must remain byte-equivalent to fixtures.
- If failing, inspect `change_config` fixture setup first, then compare actual `/etc/gshadow` delta against `data/gshadow`.

