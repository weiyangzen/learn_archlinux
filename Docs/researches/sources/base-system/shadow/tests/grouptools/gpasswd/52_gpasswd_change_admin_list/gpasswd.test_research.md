# Research: sources/base-system/shadow/tests/grouptools/gpasswd/52_gpasswd_change_admin_list/gpasswd.test

Source group: `group-005942-87b4a6c4f219`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (52_gpasswd_change_admin_list)

- **Purpose**
  - Defines the test fixture assumptions for `gpasswd` admin-list behavior in this case.
  - Documents credential context and baseline user/group state used by the test setup.

- **Important symbols / configuration**
  - Commented credentials:
    - `root` password: `rootF00barbaz`
    - `myuser` password: `myuserF00barbaz`
    - Note: “no testsuite password” indicates no separate harness password expected here.
  - State declaration: `user foo, in group users`.

- **Dependencies**
  - Consumed indirectly by the test harness setup (`change_config`/fixture application), not executed itself.
  - Relies on surrounding fixture directories (`config/etc/*`, `data/*`) referenced in the test script.

- **Integration role**
  - Serves as human-readable fixture metadata for this single scenario: changing group admin list to one user (`foo`).

- **Risks / caveats**
  - If actual fixture files drift from this text note, it can mislead debugging.
  - Plaintext documented passwords are acceptable in isolated test fixtures but unsafe in non-test contexts.

- **Study notes**
  - Treat as scenario annotation, not authoritative state; authoritative checks come from file comparisons in the `.test` script.

---

## `gpasswd.test` (52_gpasswd_change_admin_list)

- **Purpose**
  - Validates that `gpasswd -A foo users` correctly updates group admin assignments (described as “2 -> 1 users”).
  - Ensures resulting system account databases match expected fixture outputs.

- **Important symbols / configuration**
  - `set -e`: aborts on first failing command.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle functions used:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0` to restore config on exit unless cleared.
  - Core action:
    - `gpasswd -A foo users`
  - Verification steps via `compare_file.pl` against live `/etc/*`:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `config/etc/shadow`
    - `/etc/gshadow` vs `data/gshadow`

- **Dependencies**
  - Runtime: `sh`, `gpasswd`, Perl script `compare_file.pl`.
  - Test harness library scripts in `tests/common/`.
  - Writable test environment where `/etc` can be replaced/managed by harness.

- **Integration role**
  - One atomic regression test in Shadow’s `grouptools/gpasswd` suite.
  - Verifies both command success and full database consistency, especially `gshadow` admin list mutation.

- **Risks / caveats**
  - High sensitivity to environment isolation; unsafe outside controlled test sandbox because it manipulates account DB files.
  - Full-file comparisons can fail for unrelated ordering/format differences if fixtures or tooling change.
  - Description line says “set the list of members” but command `-A` targets **admins**; wording mismatch could confuse readers.

- **Study notes**
  - Key assertion is not just command exit status, but exact post-state across all four account files.
  - Trap-reset pattern (`trap '' 0` after success) prevents duplicate restore/log behavior and is important for clean harness semantics.

