# Research: sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/useradd.test

Source group: `group-007909-6fc7ff4109cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/config.txt`

- **Purpose**
  - Human-readable fixture notes for test case `54_useradd_no_shadow_file`, describing expected account/group state when running `useradd` while `/etc/shadow` is absent.

- **Important symbols / configuration**
  - Password comments:
    - “no testsuite password”
    - root and `myuser` password hints (`rootF00barbaz`, `myuserF00barbaz`) appear as baseline fixture metadata.
  - Expected `foo` group relationships:
    - Member of `users` only in `/etc/group`
    - Member of `tty` only in `/etc/gshadow`
    - Member of `floppy`
    - Admin of `disk`
    - Admin + member of `fax`
    - Admin + member of `cdrom` (only in `/etc/gshadow`)

- **Dependencies**
  - Indirect dependency on the fixture files under `data/` (not shown here) that encode these expected final states.
  - Depends on shadow-utils test harness conventions for interpreting this config file as scenario documentation.

- **Integration role**
  - Serves as scenario specification backing `useradd.test`; helps reviewers map CLI input (`-G bin,adm,12,cdrom`) to expected `/etc/group` and `/etc/gshadow` outcomes.

- **Risks / edge cases**
  - Uses mixed semantics (“only in /etc/group” vs “only in /etc/gshadow”) that are easy to misread without understanding split group/gshadow membership/admin fields.
  - If group ID/name mapping changes in fixtures, this doc can drift from actual `data/*` expectations.

- **Study notes**
  - Treat as intent-level documentation, not executable logic.
  - Cross-check against `data/group` and `data/gshadow` when validating failures.

---

### `sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/useradd.test`

- **Purpose**
  - Regression test ensuring `useradd` still creates user/group entries when `/etc/shadow` is missing, and does not recreate `/etc/shadow`.

- **Important symbols / configuration**
  - `set -e`: fail fast on command errors.
  - Harness includes:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle calls:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Cleanup trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
    - Later cleared with `trap '' 0` after success.
  - Core action:
    - `rm -f /etc/shadow`
    - `useradd -G bin,adm,12,cdrom foo`
  - Assertions:
    - compare `/etc/passwd`, `/etc/group`, `/etc/gshadow` against fixture files via `compare_file.pl`
    - assert `/etc/shadow` does **not** exist (`test ! -f /etc/shadow`).

- **Dependencies**
  - Shell runtime and `useradd` binary.
  - Shared test harness scripts (`config.sh`, `log.sh`) and Perl comparator (`compare_file.pl`).
  - Fixture files: `data/passwd`, `data/group`, `data/gshadow`.

- **Integration role**
  - Part of shadow-utils useradd test matrix, targeting “no shadow file” behavior in base-system packaging/tests.
  - Verifies file-level side effects rather than command output.

- **Risks / edge cases**
  - Assumes deterministic group mapping for mixed `-G` entries (`bin`, `adm`, numeric `12`, `cdrom`); environment drift can break fixtures.
  - `rm -f /etc/shadow` is destructive in real systems; safe only inside isolated test environment prepared by harness.
  - If harness restore fails, system account files could remain altered.

- **Study notes**
  - Key semantic under test: missing `/etc/shadow` should not block user creation in passwd/group/gshadow paths.
  - Investigate `common/config.sh` for exact sandbox/fixture mount strategy before modifying this test.

