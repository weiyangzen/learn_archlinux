# Research: sources/base-system/shadow/tests/subids/56_userdel_no_subgid/userdel.test

Source group: `group-007198-b8b9574c57f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/config.txt`

**Purpose**
- Defines the test fixture state for user/group membership metadata around user `foo`, including intentionally split definitions between `/etc/group` and `/etc/gshadow`.

**Important symbols / configuration**
- `user foo` appears in multiple roles:
  - Member of `users` only in `/etc/group`.
  - Member of `tty` only in `/etc/gshadow`.
  - Member of `floppy`.
  - Admin of `disk`.
  - Admin+member of `fax`.
  - Admin+member of `cdrom` only in `/etc/gshadow`.
- This matrix stresses mixed membership/admin semantics and file-location asymmetry.

**Dependencies**
- Consumed by shared test setup logic (`change_config` from common test harness) to materialize `/etc/{group,gshadow,...}` before assertions.

**Integration role**
- Supplies the preconditions for `userdel.test`, ensuring deletion of `foo` exercises cleanup across both group databases and admin/member entries.

**Risks**
- Divergent definitions across `/etc/group` vs `/etc/gshadow` can hide parser/cleanup bugs.
- If harness interpretation of this text format changes, test intent may silently drift.

**Study notes**
- This fixture is not generic user creation data; it is crafted for edge coverage of group/gshadow reconciliation during user deletion.

---

## FILE: `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/userdel.test`

**Purpose**
- Verifies `userdel foo` succeeds and performs correct account/group cleanup when `/etc/subgid` is missing, while still handling subordinate UIDs (`/etc/subuid`).

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Sources shared helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '...FAILURE...restore_config' 0` for rollback on exit.
- Core actions:
  - `rm -f /etc/subgid`
  - `userdel foo`
- Assertions via `../../common/compare_file.pl` against expected `data/*` for:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subuid`
- Explicit negative assertion:
  - `test ! -f /etc/subgid`

**Dependencies**
- Relies on common harness scripts and Perl comparator.
- Requires system tools: `rm`, `test`, `userdel`.
- Depends on fixture data files under local `data/`.

**Integration role**
- Regression test in `subids` suite focused on robustness when one subordinate-ID database file is absent.
- Confirms behavior spans identity DBs and subid artifacts, not just user record deletion.

**Risks**
- Mutates real `/etc/*` paths; must run in isolated test environment/chroot/container.
- Could become flaky if expected files in `data/` don’t track upstream account file format changes.
- Only checks `/etc/subuid` content equality, not broader side effects (e.g., locking, logs).

**Study notes**
- Test title says “remove an user with its subordinate UIDs even if `/etc/subgid` does not exist”; coverage is specifically “missing subgid must not block deletion or corrupt other account files.”
- Trap pattern plus final `trap '' 0` indicates explicit success-path cleanup and status logging discipline.

