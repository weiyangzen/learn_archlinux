# Research: sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/groupdel.test

Source group: `group-004694-b37dcdf1f925`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/config.txt`

**Purpose**
- Documents the fixture state for a `groupdel --root` chroot test, especially user/group membership edge cases split across `/etc/group` and `/etc/gshadow`.

**Important symbols/configuration**
- Credentials are noted in comments for `root` and `myuser` (likely used by shared test harness setup).
- User `foo` has deliberately mixed memberships/admin roles:
- `users` group membership only in `/etc/group`.
- `tty` group membership only in `/etc/gshadow`.
- `floppy` normal membership.
- `disk` admin-only role.
- `fax` admin + member.
- `cdrom` admin + member only in `/etc/gshadow`.

**Dependencies**
- Consumed indirectly by test setup helpers (`change_config`, chroot prep) rather than executed directly.
- Paired with expected output files under `config/`, `config_chroot/`, and `data/`.

**Integration role**
- Defines asymmetric `/etc/group` vs `/etc/gshadow` data to verify deletion behavior and consistency updates when `users` is removed inside chroot.

**Risks**
- Fixture drift: if expected `data/group` and `data/gshadow` are not kept aligned with this intent, test can pass/fail for the wrong reason.
- One-sided membership entries test parser robustness, but can mask regressions if harness normalizes files before assertion.

**Study notes**
- Key learning target is how `groupdel` resolves/removes references when account/group metadata is split across group databases.


### FILE: `sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/groupdel.test`

**Purpose**
- End-to-end shell test validating that `groupdel --root <chroot> users` edits only chroot account databases and leaves host files unchanged.

**Important symbols/configuration**
- `set -e` enforces immediate failure on command errors.
- Loads shared helpers: `../../../common/config.sh` and `../../../common/log.sh`.
- Lifecycle calls: `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`.
- Failure trap:
- `trap 'log_status ... "FAILURE"; clean_chroot; restore_config' 0`
- Assertions via `compare_file.pl`:
- Host `/etc/{passwd,group,shadow,gshadow}` compared to `config/etc/*`.
- Chroot files compared to expected transformed files (`data/group`, `data/gshadow`, and `config_chroot/...` for unchanged ones).
- Cleanup removes lock/backup artifacts in chroot (`.pwd.lock`, `passwd-`, `group-`, `shadow-`, `gshadow-`).

**Dependencies**
- External binary: `groupdel`.
- Shared perl comparator: `../../../common/compare_file.pl`.
- Test fixture directories: `config`, `config_chroot`, `data`, and `tmp/root` prepared by harness scripts.

**Integration role**
- Acts as a regression test for `--root` isolation semantics and correct mutation scope across NSS-style flat files.
- Verifies both functional deletion and side-effect boundaries (host integrity).

**Risks**
- Log message says `"groupmod can delete..."` (wording mismatch) which can mislead triage/search.
- Uses `trap ... 0` (EXIT) then clears with `trap '' 0`; subtle trap behavior differences across shells could affect cleanup/reporting in non-POSIX environments.
- Relies on exact file formatting via `compare_file.pl`; benign formatting changes may break test.

**Study notes**
- Good specimen for understanding shadow test harness flow and how chrooted file mutation is validated with dual host/chroot comparisons.
- Focus review on expected file deltas in `data/group` and `data/gshadow` to understand precise deletion semantics.

