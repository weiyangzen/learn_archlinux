# Research: sources/base-system/shadow/tests/chroot/groupadd/01_groupadd--root/groupadd.test

Source group: `group-004689-ff9ecaa22b00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/groupadd/01_groupadd--root/config.txt`

### Purpose
Defines the synthetic account/group state used by this chroot test scenario, especially mixed `/etc/group` vs `/etc/gshadow` membership/admin edge cases.

### Important Symbols / Configuration
- Credential comments:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- User/group fixtures for `foo`:
  - Member of `users` only in `/etc/group`
  - Member of `tty` only in `/etc/gshadow`
  - Member of `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only in `/etc/gshadow`

### Dependencies
- Consumed indirectly by test setup helpers (`change_config`, `prepare_chroot`) from shared test framework.
- Relies on Shadow suite’s fixture generation/normalization behavior.

### Integration Role
Acts as the scenario contract for expected pre-test identity DB content before `groupadd --root` runs, ensuring the new group addition is tested against non-trivial existing group/gshadow states.

### Risks
- Split definitions (“only in `/etc/group`” vs “only in `/etc/gshadow`”) can drift from actual prepared files if helper scripts change.
- Password comments may become stale documentation if hashes/inputs evolve.

### Study Notes
- This file is descriptive metadata, not executable logic.
- Useful for understanding why expected output files in `config_chroot/` and `data/` include asymmetries.

---

## `sources/base-system/shadow/tests/chroot/groupadd/01_groupadd--root/groupadd.test`

### Purpose
Validates that `groupadd --root <chroot>` modifies only chroot account databases correctly and does not alter host `/etc/*` files.

### Important Symbols / Configuration
- `set -e`: fail-fast on any command error.
- Common framework imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`
- Failure trap:
  - `trap 'log_status ... "FAILURE"; clean_chroot; restore_config' 0`
- Main operation:
  - `groupadd --root $PWD/tmp/root foo`
- Assertions via `compare_file.pl`:
  - Host files unchanged: compare `config/etc/*` vs `/etc/*`
  - Chroot files updated as expected:
    - `data/group` vs `tmp/root/etc/group`
    - `data/gshadow` vs `tmp/root/etc/gshadow`
    - `config_chroot/etc/passwd|shadow` vs chroot copies
- Cleanup of lock/backup artifacts:
  - `.pwd.lock`, `passwd-`, `group-`, `shadow-`, `gshadow-`

### Dependencies
- External command under test: `groupadd` (Shadow tools).
- Perl comparator: `../../../common/compare_file.pl`.
- Test framework shell libraries in `tests/chroot/common/`.
- Fixture directories: `config/`, `config_chroot/`, `data/`, `tmp/root/`.

### Integration Role
This is a regression/behavior test in Shadow’s chroot test matrix for `groupadd`, ensuring root redirection semantics and file integrity across passwd/group/shadow/gshadow stores.

### Risks
- Uses `$PWD/tmp/root`; if path has spaces or unusual chars, unquoted expansions may break.
- Assumes stable file formatting/order in expected fixtures; harmless formatting differences could fail test.
- Deletes artifact files explicitly; new artifact names from upstream tool changes could accumulate and affect later tests.

### Study Notes
- Strong pattern for host-vs-chroot invariants: assert host unchanged first, then chroot expected state.
- Trap-on-exit pattern ensures cleanup even on failure, then disabled (`trap '' 0`) on success end.

