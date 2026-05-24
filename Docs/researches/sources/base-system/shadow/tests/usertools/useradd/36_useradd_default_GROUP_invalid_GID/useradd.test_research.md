# Research: sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/useradd.test

Source group: `group-007837-05a61eaaab66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/config.txt`

- **Purpose**
  - Scenario fixture describing pre-existing group/gshadow state for user `foo` across multiple groups, including mismatches between `/etc/group` and `/etc/gshadow`.
  - Supports a `useradd` default-group validation test case (`default_GROUP_invalid_GID`).

- **Important symbols / configuration**
  - Header comments document test passwords for root/myuser (likely shared test harness conventions).
  - Group membership/admin declarations include:
    - Present only in `/etc/group`: `users`
    - Present only in `/etc/gshadow`: `tty`, `cdrom` (admin+member note for `cdrom`)
    - Normal membership/admin combinations: `floppy`, `disk` (admin), `fax` (admin+member)
  - This intentionally creates asymmetric group database state.

- **Dependencies**
  - Consumed by surrounding test setup scripts (`change_config` / config staging).
  - Depends on shadow test harness interpreting this declarative text format.

- **Integration role**
  - Provides input state to verify `useradd -N foo` behavior when default `GROUP` is invalid and group metadata may be inconsistent.

- **Risks**
  - Ambiguous human-readable lines rely on parser behavior not shown here.
  - If parser or fixture translator changes, test semantics may drift silently.

- **Study notes**
  - Cross-check how this file is transformed into `config/etc/group` and `config/etc/gshadow` during `change_config` for exact expected state.

---

### `sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/useradd.test`

- **Purpose**
  - End-to-end regression test asserting `useradd` handling of default `GROUP` in an invalid-GID scenario, using `useradd -N foo`.

- **Important symbols / configuration**
  - `set -e`: fail fast on command errors.
  - Harness includes:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle/control:
    - `save_config`, `change_config`, `restore_config`
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup on failure
  - Assertions:
    - stderr captured to `tmp/usage.out`
    - compared against `data/usage.out` via `diff -au`
    - system files compared with `compare_file.pl`:
      - `/etc/passwd` vs `data/passwd`
      - `/etc/group` vs `config/etc/group`
      - `/etc/shadow` vs `data/shadow`
      - `/etc/gshadow` vs `config/etc/gshadow`

- **Dependencies**
  - Relies on common harness scripts/functions and perl comparator utility.
  - Requires expected-output fixtures in `data/` and generated config under `config/etc/`.

- **Integration role**
  - Validates useradd behavior and non-modification/expected modification of account DB files under this edge condition.
  - Acts as a targeted regression guard in shadow’s usertools test suite.

- **Risks**
  - Exact stderr text diff is brittle across localization/version wording changes.
  - Uses real `/etc/*` paths inside test environment; isolation must be guaranteed by harness.
  - `trap ... 0` cleanup pattern assumes shell behavior consistent with project test runner.

- **Study notes**
  - Inspect `data/usage.out` to confirm expected failure mode/message details.
  - Review `common/config.sh` to understand whether `/etc/*` are bind-mounted/chrooted/mocked during test execution.

