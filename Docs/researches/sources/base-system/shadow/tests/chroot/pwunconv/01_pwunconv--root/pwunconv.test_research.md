# Research: sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/pwunconv.test

Source group: `group-004739-7f9908083efa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/config.txt`

- **Purpose**
  - Human-readable fixture description for the `pwunconv --root` chroot test case.
  - Documents intended account/group topology and known passwords used by prepared test data.

- **Important symbols / configuration**
  - Declares no testsuite password.
  - Documents expected credentials:
    - `root` password: `rootF00barbaz`
    - `myuser` password: `myuserF00barbaz`
  - Defines edge-case group membership/admin splits for `foo`:
    - Membership only in `/etc/group` for `users`
    - Membership only in `/etc/gshadow` for `tty`
    - Normal membership in `floppy`
    - Admin-only for `disk`
    - Admin+member for `fax`
    - Admin+member only in `/etc/gshadow` for `cdrom`

- **Dependencies**
  - Consumed indirectly by test setup tooling (`change_config` / chroot fixture preparation), not executed itself.

- **Integration role**
  - Serves as fixture intent/spec for expected reconciliation behavior when unshadowing password data inside chroot.

- **Risks**
  - If setup scripts diverge from this text, the comments can become stale and mislead debugging.
  - Mixed `/etc/group` vs `/etc/gshadow` membership cases are fragile and easy to break with parser/merge logic changes.

- **Study notes**
  - This file is effectively test documentation for tricky NSS/group edge cases, especially inconsistent group vs gshadow state.


### FILE: `sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/pwunconv.test`

- **Purpose**
  - End-to-end shell test validating that `pwunconv --root <chroot>` modifies only chroot account databases and leaves host config unchanged.

- **Important symbols / configuration**
  - `set -e`: fail-fast behavior.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Key helper calls:
    - `log_start`, `log_status`
    - `save_config` / `restore_config`
    - `change_config`
    - `prepare_chroot` / `clean_chroot`
  - Safety trap:
    - `trap '...FAILURE...clean_chroot; restore_config' 0` ensures rollback on any exit before success path.
  - Core operation:
    - `pwunconv --root $PWD/tmp/root`
  - Assertions:
    - Host `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged vs `config/...`
    - Chroot `/etc/passwd` matches `data/passwd`
    - Chroot `/etc/group` and `/etc/gshadow` match `config_chroot/...`
    - Chroot `/etc/shadow` removed (`test ! -f ...`)
  - Cleanup removes lock/backup artifacts (`.pwd.lock`, `passwd-`, `group-`, `shadow-`, `gshadow-`).

- **Dependencies**
  - External binary: `pwunconv`.
  - Perl comparator: `../../../common/compare_file.pl`.
  - Test harness functions from shared `common` scripts.
  - Writable temp chroot tree under `tmp/root`.

- **Integration role**
  - Regression coverage for chroot-scoped unshadow conversion behavior in Shadow test suite.
  - Confirms data migration semantics (`shadow` -> `passwd`) and no host contamination.

- **Risks**
  - Relies on relative paths and current directory (`cd $(dirname $0)`), sensitive to layout changes.
  - Uses real `/etc/*` comparisons on host side via harness-managed snapshots; harness defects could mask failures.
  - Lock/backup file cleanup is manual; missing new artifact names could leave residue.
  - Unquoted `$PWD/tmp/root` could be problematic if path contains spaces (unlikely in CI but technically brittle).

- **Study notes**
  - Good reference for expected `pwunconv --root` side effects:
    - chroot `passwd` rewritten
    - chroot `shadow` removed
    - group/gshadow normalized per fixture
    - host account files preserved.

