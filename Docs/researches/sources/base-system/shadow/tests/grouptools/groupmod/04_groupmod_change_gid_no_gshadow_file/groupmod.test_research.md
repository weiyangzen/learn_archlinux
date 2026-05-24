# Research: sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/groupmod.test

Source group: `group-006173-d25457a3822b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config.txt`
- **Purpose**: Scenario descriptor for this test case; states initial condition `group foo, GID 1000`.
- **Important symbols/configuration**: Single datum: group name `foo` and starting GID `1000`.
- **Dependencies**: Indirectly tied to fixture state in `config/etc/group` (`foo:x:1000:`).
- **Integration role**: Documents the precondition that `groupmod.test` will mutate (`1000 -> 1001`).
- **Risks**: Not machine-enforced by itself; if fixture files drift from this text, the note can become stale.
- **Study notes**: Treat as human-facing metadata, not an assertion source.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/groupmod.test`
- **Purpose**: Verifies `groupmod -g` can change a group GID even when `/etc/gshadow` is absent.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `save_config`, `change_config`, `restore_config` from `../../../common/config.sh`.
  - `trap 'log_status ... FAILURE; restore_config' 0`: ensures cleanup/status on exit.
  - `rm -f /etc/gshadow`: forces “no gshadow file” condition.
  - `groupmod -g 1001 foo`: operation under test.
  - `compare_file.pl` checks: `/etc/passwd` unchanged, `/etc/group` matches expected `data/group` (with `foo:x:1001:`), `/etc/shadow` unchanged.
  - `test ! -f /etc/gshadow`: asserts no gshadow recreated.
- **Dependencies**: POSIX shell, `groupmod` binary, helper scripts (`config.sh`, `log.sh`, `compare_file.pl`), and local fixtures under `config/` + `data/group`.
- **Integration role**: One focused regression test in Shadow’s grouptools/groupmod suite for the missing-gshadow edge case.
- **Risks**:
  - Mutates real `/etc/*`; requires privileged, isolated test environment.
  - Cleanup depends on trap execution; hard termination could leave host state altered.
  - Narrow coverage: does not test user primary/supplementary membership impacts when a changed GID is in active use.
- **Study notes**:
  - This case intentionally asserts only group-table mutation and non-creation of `/etc/gshadow`.
  - Good companion study: compare with sibling tests where `/etc/gshadow` exists to map expected divergence.

