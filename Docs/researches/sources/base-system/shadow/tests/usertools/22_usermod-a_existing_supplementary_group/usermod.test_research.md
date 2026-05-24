# Research: sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/usermod.test

Source group: `group-007394-f31084fc4faf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/config.txt`

### Purpose
Defines the pre-test account/group state for user `foo`, especially mixed membership/admin records across `/etc/group` and `/etc/gshadow`, to exercise `usermod -a -G` behavior when a requested supplementary group already exists.

### Important symbols / configuration
- `user foo, in group users (only in /etc/group)`
- `user foo, in group tty (only in /etc/gshadow)`
- `user foo, in group floppy`
- `user foo, admin of group disk`
- `user foo, admin and member of group fax`
- `user foo, admin and member of group cdrom (only in /etc/gshadow)`

This intentionally includes split/inconsistent storage cases between group and gshadow files.

### Dependencies
- Consumed by the test harness setup (`change_config`) to synthesize account DB files before running `usermod`.

### Integration role
Acts as the scenario fixture for this case directory; it is the declarative input that makes this test specifically about “already in supplementary group” plus mixed source-of-truth entries.

### Risks
- Ambiguous/inconsistent membership across `/etc/group` vs `/etc/gshadow` can hide parser or synchronization assumptions.
- If fixture interpretation changes in harness scripts, test meaning can drift.

### Study notes
- The key edge is not just “already a member,” but “already a member under heterogeneous group/gshadow representations.”
- Good case for understanding shadow’s reconciliation rules when admin/member fields differ by file.

---

## FILE: `sources/base-system/shadow/tests/usertools/22_usermod-a_existing_supplementary_group/usermod.test`

### Purpose
Regression test ensuring `usermod -a -G ... foo` succeeds when one requested group (`floppy`) is already in `foo`’s supplementary groups.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `restore_config`: snapshot and rollback of account DB files.
- `trap '...FAILURE...restore_config' 0`: cleanup + failure status on abnormal exit.
- Command under test:  
  `usermod -a -G bin,daemon,floppy foo`
- Verification:
  - `/etc/passwd` vs `config/etc/passwd` (unchanged expected)
  - `/etc/group` vs `data/group` (updated expected)
  - `/etc/shadow` vs `config/etc/shadow` (unchanged expected)
  - `/etc/gshadow` vs `data/gshadow` (updated expected)

### Dependencies
- Shell runtime and `usermod` binary.
- Common harness files:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- Fixture files in `config/` and `data/` directories.

### Integration role
Part of shadow’s usertools test suite; validates non-failure and correct file-level side effects for additive supplementary-group updates, preventing regressions in group membership handling.

### Risks
- Requires privileged/system-level file manipulation; environment leakage is possible if cleanup fails.
- Sensitive to distro/toolchain differences in `usermod` behavior and file formatting.
- Trap on signal `0` works for EXIT-style handling in this script style, but portability quirks in shells can affect cleanup semantics.

### Study notes
- This test validates both behavior and persistence model: `passwd`/`shadow` stable, `group`/`gshadow` changed.
- Inclusion of an already-present group in `-G` confirms additive semantics without duplicate/failure conditions.

