# Research: sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/useradd.test

Source group: `group-004744-0355b67e9cbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config.txt`

### Purpose
Defines the expected pre-test account/group topology and password assumptions for the `useradd --root` chroot test fixture.

### Important symbols / configuration
- Comments document known passwords for `root` and `myuser` and that testsuite password handling is disabled.
- Fixture state for `foo` is intentionally asymmetric across account DB files:
- `users`: only in `/etc/group`
- `tty`: only in `/etc/gshadow`
- `floppy`: regular group membership
- `disk`: `foo` is group admin
- `fax`: `foo` is both admin and member
- `cdrom`: admin and member only in `/etc/gshadow`

### Dependencies
- Consumed indirectly by test setup helpers (`change_config`, chroot prep) from common test infrastructure.
- Must align with `config/etc/*` and `data/*` golden files used by comparisons in the test script.

### Integration role
Acts as a human-readable fixture contract: it explains why resulting `group`/`gshadow` outputs should look unusual after running `useradd` in chroot.

### Risks
- Drift risk if this narrative file and golden files diverge.
- Asymmetric membership/admin definitions can hide parser/merge bugs if not cross-checked against actual expected files.

### Study notes
- Focus on how shadow’s tests model mismatched `/etc/group` vs `/etc/gshadow` data.
- Verify whether this file is documentation-only or parsed by helper scripts before relying on it for tooling.

---

## FILE: `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/useradd.test`

### Purpose
End-to-end shell test verifying that `useradd --root <chroot>` creates user `foo` inside chroot without mutating host account databases.

### Important symbols / configuration
- `set -e`: fail fast.
- `trap '... clean_chroot; restore_config' 0`: guarantees cleanup + failure status on exit unless cleared.
- Sourced helpers:
- `../../../common/config.sh`
- `../../../common/log.sh`
- Core flow:
- `save_config` → `change_config` → `prepare_chroot`
- run `useradd --root $PWD/tmp/root foo`
- compare host files to `config/etc/*`
- compare chroot files to `data/*`
- cleanup lock/backup artifacts: `.pwd.lock`, `passwd-`, `group-`, `shadow-`, `gshadow-`
- `clean_chroot`, success log, `restore_config`, clear trap.

### Dependencies
- External commands: `useradd`, `rm`, POSIX shell.
- Test utilities: `compare_file.pl`, logging/config/chroot helper functions from `common/`.
- Fixture directories: `config/etc/*`, `data/*`, `tmp/root/etc/*`.

### Integration role
Regression guard for chroot behavior in shadow’s `useradd`: ensures host safety and exact chroot file mutations across passwd/group/shadow/gshadow.

### Risks
- Uses `$PWD` directly in `useradd --root $PWD/tmp/root`; path assumptions depend on successful `cd $(dirname $0)`.
- Exit trap on signal/early failures may report failure even after partial success unless explicitly cleared (it is cleared only at normal end).
- Strict file-by-file golden comparison can be brittle across environment-dependent defaults (UID/GID allocation policies).

### Study notes
- Investigate helper implementations (`prepare_chroot`, `change_config`) to understand UID/GID determinism.
- Compare this case with other `useradd` chroot tests to map coverage of edge cases (existing users, groups, locks, failures).

