# Research: sources/base-system/shadow/tests/grouptools/groupadd/23_groupadd_no_groups/groupadd.test

Source group: `group-006098-8630c20c173e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupadd/23_groupadd_no_groups/config.txt`

- **Purpose:** Human-readable fixture notes describing the account/group baseline used by this test case.
- **Important symbols/configuration:** Documents `foo` membership/admin relationships across `users`, `tty`, `floppy`, `disk`, `fax`, `cdrom`, including intentional split-state cases (“only in `/etc/group`” vs “only in `/etc/gshadow`”).
- **Dependencies:** Indirectly tied to the `config/etc/*` fixture files consumed by the test harness; this file itself is descriptive metadata, not executable.
- **Integration role:** Helps maintainers understand why the fixture state is unusual and what invariants should remain unchanged after a failing `groupadd` invocation.
- **Risks:** Can drift from actual fixture files since it is comments-only; if stale, reviewers may misread expected behavior.
- **Study notes:** Treat as scenario documentation; verify against real fixture files (`config/etc/group`, `config/etc/gshadow`) before drawing conclusions.

## `sources/base-system/shadow/tests/grouptools/groupadd/23_groupadd_no_groups/groupadd.test`

- **Purpose:** Negative test ensuring `groupadd` fails when called without the required group name.
- **Important symbols/configuration:**  
  - `set -e` for strict failure handling.  
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.  
  - Uses `save_config`, `change_config`, `restore_config` to sandbox `/etc/{passwd,group,shadow,gshadow}` changes.  
  - Expects non-zero exit with `status=2`.  
  - Verifies stderr matches `data/groupadd.err` exactly via `diff -au`.  
  - Validates all account DB files are unchanged via `compare_file.pl`.
- **Dependencies:** Shell test harness helpers, `groupadd` binary under test, fixture files under `config/etc/*`, expected stderr fixture `data/groupadd.err`, Perl comparison helper.
- **Integration role:** Regression guard for CLI contract/argument validation and no-side-effects behavior on failure.
- **Risks:**  
  - Brittle to stderr wording/format/localization changes.  
  - Exit code assumption (`2`) may vary across implementations/versions.  
  - Echo text (“Add group foo, GID 4294967295...”) appears stale and does not match actual command, which may confuse debugging.
- **Study notes:** Key behavior under test is “fail fast + preserve system files.” The `trap` pattern ensures cleanup on failure and is cleared only after explicit success path.

