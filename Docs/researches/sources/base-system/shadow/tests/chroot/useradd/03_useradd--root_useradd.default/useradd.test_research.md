# Research: sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/useradd.test

Source group: `group-004754-cca9526e5583`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config.txt`

**Purpose**
- Documents the pre-test account/group state and known passwords used by this chroot `useradd --root` scenario.
- Defines the edge-case group membership/admin layout for `foo` across `/etc/group` and `/etc/gshadow`.

**Important symbols / configuration**
- Commented credentials:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- Declared group conditions for `foo`:
  - Member in `users` only in `/etc/group`
  - Member in `tty` only in `/etc/gshadow`
  - Member in `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only in `/etc/gshadow`

**Dependencies**
- Consumed indirectly by the test fixture setup (`change_config`/config staging) rather than executed directly.
- Relies on shadow-suite parsing consistency between `group` and `gshadow`.

**Integration role**
- Acts as human-readable fixture contract for expected baseline inconsistencies/special cases before running `useradd` inside chroot.

**Risks**
- Intentional split state between `/etc/group` and `/etc/gshadow` can be misread as corruption, but is likely deliberate for regression coverage.
- Credential strings in plaintext comments are sensitive if reused outside isolated tests.

**Study notes**
- This file is key to understanding why expected outputs likely preserve nuanced group/gshadow asymmetries after user creation.

---

## FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/useradd.test`

**Purpose**
- End-to-end regression test verifying `useradd --root <chroot>` correctly updates account databases in chroot without mutating host auth files.

**Important symbols / configuration**
- `set -e`: fail-fast behavior.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`
- Failure trap:
  - `trap 'log_status ... "FAILURE"; clean_chroot; restore_config' 0`
- Core action:
  - `useradd --root $PWD/tmp/root foo`
- Verification:
  - `compare_file.pl` checks host `/etc/{passwd,group,shadow,gshadow}` against `config/etc/*`
  - Checks chroot files against `data/*`
- Cleanup of lock/backup artifacts in chroot:
  - `.pwd.lock`, `passwd-`, `group-`, `shadow-`, `gshadow-`

**Dependencies**
- Requires system `useradd` from shadow tools.
- Depends on repo test harness scripts and expected fixture files under `config/` and `data/`.
- Uses Perl comparator script `compare_file.pl`.

**Integration role**
- Validates a specific default-behavior path for chroot user creation in the shadow test matrix.
- Guards against regressions where host files are altered or chroot file updates differ from fixture expectations.

**Risks**
- Assumes predictable file ordering/content; distro/tooling differences could cause fragile diffs.
- Uses absolute host `/etc/*` checks; test isolation is critical to avoid environmental interference.
- Trap on signal `0` is robust for shell exit, but debugging abrupt failures may still require manual inspection before cleanup.

**Study notes**
- The dual-compare pattern (host unchanged + chroot changed as expected) is the main test invariant.
- Explicit deletion of `*-` backup files indicates expected side effects of shadow file editing within chroot.

