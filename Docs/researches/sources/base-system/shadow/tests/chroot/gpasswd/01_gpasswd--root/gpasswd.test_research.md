# Research: sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/gpasswd.test

Source group: `group-004684-23a3864ea151`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config.txt`

### Purpose
Defines the test fixture’s expected account/group topology for the `gpasswd` chroot scenario (especially mixed `/etc/group` vs `/etc/gshadow` membership/admin data).

### Important symbols / configuration
- Password comments indicate known credentials for fixture accounts:
  - `root`: `rootF00barbaz`
  - `myuser`: `myuserF00barbaz`
- Group-state declarations for `foo`:
  - member of `users` only in `/etc/group`
  - member of `tty` only in `/etc/gshadow`
  - member of `floppy`
  - admin of `disk`
  - admin+member of `fax`
  - admin+member of `cdrom` only in `/etc/gshadow`

### Dependencies
- Consumed indirectly by test setup tooling (`change_config` / chroot preparation) and expected output files under `config/`, `config_chroot/`, `data/`.

### Integration role
Acts as human-readable fixture spec ensuring tests cover reconciliation/consistency behavior between `group` and `gshadow` sources.

### Risks
- Drift between this declarative text and actual fixture files (`data/group`, `data/gshadow`, etc.) can mislead debugging.
- Mixed-location membership/admin entries are edge-case heavy; small fixture mistakes can invalidate assertion intent.

### Study notes
- This file documents *intent* more than executable logic; always validate against generated/expected files used by `compare_file.pl` in the test script.


## FILE: `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/gpasswd.test`

### Purpose
End-to-end shell test verifying `gpasswd -a root users -Q <chroot>` mutates only chrooted group databases, not host `/etc/*` files.

### Important symbols / configuration
- `set -e`: abort on first command failure.
- `trap ... 0`: default-exit trap marks failure and restores state unless cleared at end.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Key flow:
  1. `save_config`, `change_config`, `prepare_chroot`
  2. Run `gpasswd -a root users -Q $PWD/tmp/root`
  3. Compare host files remain unchanged:
     - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  4. Compare chroot files changed as expected:
     - `tmp/root/etc/group` vs `data/group`
     - `tmp/root/etc/gshadow` vs `data/gshadow`
     - passwd/shadow in chroot vs `config_chroot/...`
  5. Remove lock/backup artifacts (`.pwd.lock`, `group-`, `gshadow-`)
  6. `clean_chroot`, success log, `restore_config`, clear trap

### Dependencies
- Test harness shell libs (`config.sh`, `log.sh`).
- Perl comparator `../../../common/compare_file.pl`.
- Fixture trees: `config/`, `config_chroot/`, `data/`, and runtime `tmp/root`.
- System `gpasswd` binary with `-Q` chroot option support.

### Integration role
Part of shadow’s chroot test matrix for `gpasswd` as root; validates isolation boundaries and file-level side effects for chroot operations.

### Risks
- Test assumes `gpasswd -Q` behavior and option availability; version differences may break portability.
- Uses absolute host `/etc/*` comparisons; requires controlled environment/harness to avoid false failures.
- Cleanup removes only specific temp artifacts; additional unexpected files could persist if behavior changes.

### Study notes
- The host-vs-chroot dual comparisons are the core invariant.
- Failure handling is trap-driven; success path must explicitly clear trap (`trap '' 0`) to avoid false failure logging.


