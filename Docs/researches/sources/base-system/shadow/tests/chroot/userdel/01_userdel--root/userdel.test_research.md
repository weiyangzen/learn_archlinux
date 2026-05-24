# Research: sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/userdel.test

Source group: `group-004772-a3eb914136b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/config.txt`

**Purpose**
- Documents the test fixture state for a `userdel --root` scenario: credentials notes and group-membership edge cases for user `foo`.

**Important symbols / configuration**
- Password comments:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
  - Indicates known credentials for the chroot test environment (not for runtime auth in this file itself).
- Group-layout cases for `foo`:
  - Membership only in `/etc/group` (`users`)
  - Membership only in `/etc/gshadow` (`tty`)
  - Normal membership (`floppy`)
  - Group admin only (`disk`)
  - Admin + member (`fax`)
  - Admin + member only in `/etc/gshadow` (`cdrom`)
- These lines define mismatch/coverage conditions across `group` vs `gshadow`.

**Dependencies**
- Consumed indirectly by test setup helpers (`change_config`/fixture preparation), not executable on its own.
- Relies on surrounding test data files under `config/` and `data/`.

**Integration role**
- Serves as human-readable fixture contract for chrooted `userdel` behavior validation, especially around group and gshadow consistency after deletion.

**Risks**
- Comments can drift from actual fixture files (`config/etc/*`, `data/*`) without automated enforcement.
- Plaintext password notes are acceptable for test fixtures but risky if reused outside isolated test context.

**Study notes**
- Pay attention to asymmetry cases (“only in `/etc/group`” vs “only in `/etc/gshadow`”): these likely target cleanup/cross-file reconciliation behavior during user deletion.


### FILE: `sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/userdel.test`

**Purpose**
- End-to-end shell test verifying `userdel --root <chroot> myuser` updates only chroot account databases while host `/etc/*` remains unchanged.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; clean_chroot; restore_config' 0`
- Core action:
  - `userdel --root $PWD/tmp/root myuser`
- Validation checks:
  - Host invariance: compare `config/etc/{passwd,group,shadow,gshadow}` with `/etc/*`
  - Chroot mutation: compare `data/{passwd,group,shadow,gshadow}` with `tmp/root/etc/*`
- Cleanup of lock/backup artifacts in chroot:
  - `.pwd.lock`, `passwd-`, `group-`, `shadow-`, `gshadow-`

**Dependencies**
- External command: `userdel` (shadow tools).
- Perl comparator: `../../../common/compare_file.pl`.
- Test harness APIs from shared `common` scripts.
- Expected fixture files under local `config/` and `data/`.

**Integration role**
- Regression coverage for chroot-aware account deletion semantics.
- Confirms boundary behavior: host identity DB untouched, chroot DB updated deterministically.

**Risks**
- Uses real `/etc/*` for comparison; safety depends on `save_config/change_config/restore_config` correctness.
- Trap on signal `0` (EXIT) is cleared only at success tail; early abnormal exits rely entirely on helper robustness.
- Removes expected lock/backup files unconditionally; changes in `userdel` artifact behavior could break test expectations.

**Study notes**
- This test is a good reference for expected side effects of `userdel --root` across all four account files.
- Examine paired fixture files (`config/etc/*` vs `data/*`) to understand exact record-level transformations.

