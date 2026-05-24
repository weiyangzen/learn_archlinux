# Research: sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/usermod.test

Source group: `group-007374-d7f6dd9e64e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/config.txt`

**Purpose**
Defines initial group/admin membership state for test user `foo`, including deliberately inconsistent entries between `/etc/group` and `/etc/gshadow`, to validate `usermod -G` behavior with numeric and named groups.

**Important symbols/configuration**
- `user foo, in group users (only in /etc/group)`
- `user foo, in group tty (only in /etc/gshadow)`
- `user foo, in group floppy`
- `user foo, admin of group disk`
- `user foo, admin and member of group fax`
- `user foo, admin and member of group cdrom (only in /etc/gshadow)`

These lines encode both membership and admin-role coverage, plus file-level asymmetry cases.

**Dependencies**
- Consumed by surrounding test harness setup (`change_config`/fixture generation) from shared scripts.
- Semantics depend on shadow suite parsers that translate this text fixture into `/etc/group` and `/etc/gshadow` test state.

**Integration role**
Acts as the scenario seed for the corresponding `usermod.test`; it ensures the test starts from mixed membership/admin conditions before applying `usermod -G 13,bin,3 foo`.

**Risks**
- Fixture format is implicit; if parser expectations change, test meaning can silently drift.
- “Only in /etc/group” / “only in /etc/gshadow” cases are brittle and may fail differently across implementations.

**Study notes**
- This fixture targets reconciliation behavior when group state is split across `group`/`gshadow`.
- Numeric group IDs in the test command likely map to existing system groups (e.g., `13`, `3`), so environment fixture consistency is critical.

---

## FILE: `sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/usermod.test`

**Purpose**
Executable regression test asserting that `usermod` correctly replaces supplementary groups when `-G` includes numeric IDs and names.

**Important symbols/configuration**
- `set -e`: fail fast on command error.
- Shared includes:  
  - `. ../../common/config.sh`  
  - `. ../../common/log.sh`
- Lifecycle controls: `save_config`, `change_config`, `restore_config`, and exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core operation:
  - `usermod -G 13,bin,3 foo`
- Validation checkpoints:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - Expected fixtures: `config/etc/passwd`, `data/group`, `config/etc/shadow`, `data/gshadow`

**Dependencies**
- Shell environment with `usermod`.
- Test harness utilities in `../../common/`.
- Expected-output fixture files under `config/` and `data/`.
- Permission to modify and read `/etc/*` test files in controlled environment.

**Integration role**
Part of shadow’s `usertools` suite; verifies end-to-end account database updates across all four account files after supplementary-group reassignment.

**Risks**
- Uses real `/etc/*` paths; unsafe outside isolated test sandbox/chroot.
- Numeric group IDs can be host-dependent unless fully fixture-controlled.
- Trap on EXIT (`0`) is broad; unexpected behavior in sourced scripts could affect cleanup/logging.

**Study notes**
- Test checks all account DB files, not just group files, guarding against unintended side effects.
- Coverage emphasizes mixed numeric/name parsing in `-G` and synchronization with gshadow semantics.

