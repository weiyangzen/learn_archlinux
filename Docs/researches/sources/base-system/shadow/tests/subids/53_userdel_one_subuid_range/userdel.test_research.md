# Research: sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/userdel.test

Source group: `group-007186-f9746b811a40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config.txt`

- **Purpose**
  - Declares the synthetic account/group topology for test user `foo`, including mixed membership/admin cases across `/etc/group` and `/etc/gshadow`.
  - Sets up edge conditions where some memberships exist in only one database file.

- **Important symbols/configuration**
  - `user foo` with:
  - Member of `users` **only in `/etc/group`**
  - Member of `tty` **only in `/etc/gshadow`**
  - Member of `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` (**only in `/etc/gshadow`**)

- **Dependencies**
  - Consumed by the test harness (`change_config` from common scripts) to materialize test fixture state in system account files.
  - Implicitly depends on shadow suite conventions for parsing this declarative format.

- **Integration role**
  - Provides the precondition for `userdel` behavior verification: deleting `foo` must scrub references consistently even with split/partial group metadata.

- **Risks**
  - If parser semantics differ from this plain-text format, fixture may not apply as intended.
  - One-sided entries (`/etc/group`-only or `/etc/gshadow`-only) can hide failures if validation doesn’t check both files.

- **Study notes**
  - This fixture is specifically targeting cross-file consistency and subordinate ID cleanup scenarios, not just basic passwd entry deletion.

---

## FILE: `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/userdel.test`

- **Purpose**
  - End-to-end regression test that `userdel foo` succeeds and leaves all account databases in expected post-delete state, including subordinate IDs.

- **Important symbols/configuration**
  - `set -e`: hard-fail on first command error.
  - Sources:
    - `../../common/config.sh`
    - `../../common/log.sh`
  - Lifecycle calls:
    - `save_config`
    - `change_config`
    - `restore_config`
  - Failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Assertions via `../../common/compare_file.pl` against:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`
  - Expected files:
    - `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`, `config/etc/subgid`, `data/subuid`

- **Dependencies**
  - Shell runtime (`/bin/sh`), test harness helpers, Perl compare utility, and presence of fixture `data/*` files.
  - Requires permission/context to invoke real `userdel` and modify `/etc/*` in test environment.

- **Integration role**
  - Part of shadow test suite’s `subids` coverage; validates that user deletion updates classic account files plus subordinate UID/GID allocations.
  - Complements config fixture by verifying cleanup across both group and gshadow representations.

- **Risks**
  - Uses real system-style paths (`/etc/*`): unsafe outside isolated test root/chroot/container.
  - Potential fragility if `compare_file.pl` normalization rules differ (ordering/format expectations).
  - Trap on `EXIT` (`0`) is later cleared; correctness relies on explicit `restore_config` path after success.

- **Study notes**
  - Key behavioral target: deleting one user with one subuid range should fully remove identity traces and subuid mapping while preserving expected `subgid`.
  - Good reference for how this suite structures setup/teardown and file-level golden comparisons.

