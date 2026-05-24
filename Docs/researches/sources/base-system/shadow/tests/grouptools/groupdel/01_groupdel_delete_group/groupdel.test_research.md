# Research: sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/groupdel.test

Source group: `group-006117-86105513f4b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/config.txt`

### Purpose
Defines the test fixture state (human-readable) for the `groupdel` scenario where group `foo` should be deletable.

### Important symbols / configuration
- Comments document expected credentials:
  - root password marker: `rootF00barbaz`
  - user password marker: `myuserF00barbaz`
- Fixture note: `user foo, in group users`
  - Implies user `foo` exists.
  - `foo` is *not* described as primary owner/member of a same-named group here; this matters for deletion eligibility checks.

### Dependencies
- Indirectly consumed by test harness setup logic (`change_config`/fixture materialization from shared scripts).
- Relies on companion fixture files under `config/` and `data/` used by comparisons in the test script.

### Integration role
Acts as scenario documentation for the specific test case directory (`01_groupdel_delete_group`), helping align fixture intent with expected post-operation file states.

### Risks
- If this note diverges from actual fixture files (`config/etc/*`, `data/*`), the documented scenario can mislead debugging.
- Password comments are test-only but may be mistaken for real credentials if copied outside isolated test context.

### Study notes
- Treat this file as intent metadata, not executable configuration.
- Validate actual behavior via `groupdel.test` and expected output snapshots (`data/group`, `data/gshadow`).

---

## `groupdel.test` — `sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/groupdel.test`

### Purpose
End-to-end regression test verifying `groupdel foo` removes group `foo` and only expected account database files change.

### Important symbols / configuration
- Shell safety: `set -e` (abort on first failure).
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config` before mutation.
  - `change_config` to apply fixture.
  - `restore_config` on exit/success.
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Operation under test:
  - `groupdel foo`
- Assertions via file comparisons:
  - `config/etc/passwd` vs `/etc/passwd` (unchanged expected)
  - `data/group` vs `/etc/group` (changed expected)
  - `config/etc/shadow` vs `/etc/shadow` (unchanged expected)
  - `data/gshadow` vs `/etc/gshadow` (changed expected)

### Dependencies
- External command: `groupdel`.
- Perl comparator: `../../../common/compare_file.pl`.
- Shared harness behavior from `config.sh`/`log.sh`.
- Test fixture files in local `config/` and `data/` directories.

### Integration role
This is one case in shadow’s grouptools test matrix, validating core group database mutation semantics and guarding against unintended edits to passwd/shadow while updating group/gshadow.

### Risks
- Runs against `/etc/*`; correctness depends on harness isolation/chroot/container safety.
- `set -e` + trap means any helper failure is hard-stop; useful, but may hide intermediate state unless logs are detailed.
- Assumes deterministic file formatting/order for comparisons; environment-specific formatting differences could cause false negatives.

### Study notes
- Good minimal invariant coverage: targeted file mutation checks plus non-mutation checks.
- For deeper confidence, related cases should cover failure modes (nonexistent group, primary group constraints, active memberships).

