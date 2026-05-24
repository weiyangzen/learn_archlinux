# Research: sources/base-system/shadow/tests/grouptools/groupdel/03_groupdel_delete_group_no_gshadow_file/groupdel.test

Source group: `group-006125-dd40dae8e59c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupdel/03_groupdel_delete_group_no_gshadow_file/config.txt`

### Purpose
Defines the test fixture assumptions for a `groupdel` scenario where a target group (`foo`) exists and `/etc/gshadow` is intentionally absent.

### Important symbols / configuration
- Commented credential notes:
  - root password marker: `rootF00barbaz`
  - user marker: `myuserF00barbaz`
- Fixture state note:
  - `user foo, in group users`
- No executable logic; this is metadata for expected initial system/user/group state.

### Dependencies
- Indirectly consumed by test harness/setup helpers (not shown here), likely during `change_config` or fixture staging.
- Depends on the broader Shadow test framework conventions for config fixture files.

### Integration role
Acts as human-readable fixture context for `03_groupdel_delete_group_no_gshadow_file`; helps explain why expected outputs should remain stable except for group deletion effects.

### Risks
- Ambiguity: line `user foo, in group users` could be misread as “group foo” vs “user foo”; correctness depends on external fixture files.
- Drift risk if fixture comments and real staged files diverge.

### Study notes
- Verify where `config.txt` is parsed (if at all) vs documentation-only.
- Cross-check with `data/group` and staged `/etc/*` files to confirm actual principal/group topology.

---

## `sources/base-system/shadow/tests/grouptools/groupdel/03_groupdel_delete_group_no_gshadow_file/groupdel.test`

### Purpose
Validates that `groupdel foo` succeeds when `/etc/gshadow` does not exist, and that only intended account database files are changed.

### Important symbols / configuration
- Shell safety:
  - `set -e` for fail-fast behavior.
  - `trap 'log_status ... "FAILURE"; restore_config' 0` to restore config on exit/failure.
- Harness hooks:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`
- Core actions:
  - `rm -f /etc/gshadow`
  - `groupdel foo`
- Assertions:
  - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`
  - `test ! -f /etc/gshadow` confirms missing gshadow remains absent

### Dependencies
- External binaries/scripts:
  - `groupdel`
  - `../../../common/compare_file.pl`
  - shared test libs in `../../../common/*.sh`
- Test fixture files:
  - `config/etc/passwd`
  - `config/etc/shadow`
  - `data/group`
- Requires privilege/context to modify `/etc/*` in test environment.

### Integration role
Regression test for Shadow group tools, specifically edge behavior when `gshadow` is missing. Ensures graceful handling and no unintended mutation of passwd/shadow data.

### Risks
- Potential typo in log text: `"Check the passwd file..."` while comparing `config/etc/passwd` is correct, but semantic focus of test is group deletion.
- Environment coupling: assumes writable `/etc` sandbox/chroot; dangerous if run outside isolated test env.
- Limited validation depth: checks file equality, but not explicit exit status messaging or side effects beyond listed files.

### Study notes
- Confirm expected `data/group` content actually removes `foo` and preserves unrelated groups.
- Review sibling tests for `/etc/gshadow` present/corrupt cases to map behavior matrix.
- Check whether `groupdel` should recreate `/etc/gshadow` or leave absent (this test asserts “leave absent”).

