# Research: sources/base-system/shadow/tests/grouptools/gpasswd/38_gpasswd_remove_user_from_group-no_shadow_group/gpasswd.test

Source group: `group-005886-da481c5a96cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/38_gpasswd_remove_user_from_group-no_shadow_group/config.txt`

### Purpose
Defines initial test account state for a `gpasswd -d` scenario where a user (`foo`) is a member of `users`, with comments documenting known test passwords.

### Important symbols / configuration
- `user foo, in group users`: core precondition for the removal test.
- Password comments:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
  - `# no testsuite password` indicates this case does not rely on a dedicated testsuite auth credential in this file.

### Dependencies
- Consumed indirectly by shared test harness (`change_config`/`save_config` flow) from `../../../common/config.sh`.
- Must align with expected fixture outputs under sibling `config/` and `data/` directories.

### Integration role
Acts as scenario metadata/precondition input for the shell test; it documents the membership state that `gpasswd.test` mutates and validates.

### Risks
- Human-readable format is not machine-validated here; drift between this note and actual fixture files (`config/etc/*`, `data/*`) can mislead maintainers.
- Credentials are plainly documented (acceptable in isolated test fixtures, risky if reused outside test context).

### Study notes
- Verify where `change_config` parses/uses this file (if at all) versus it being purely descriptive.
- Confirm whether “no shadow group” in directory name maps to actual `/etc/gshadow` behavior in fixtures.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/38_gpasswd_remove_user_from_group-no_shadow_group/gpasswd.test`

### Purpose
End-to-end regression test asserting `gpasswd -d foo users` removes `foo` from group membership and updates account databases as expected.

### Important symbols / configuration
- `set -e`: immediate exit on command failure.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`
  - `change_config`
  - `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `gpasswd -d foo users`
- Verification checks via `../../../common/compare_file.pl`:
  - `config/etc/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`
- Success path:
  - `log_status "$0" "SUCCESS"`
  - clears trap with `trap '' 0`.

### Dependencies
- External command: `gpasswd`.
- Perl comparator script: `compare_file.pl`.
- Shared harness functions from common shell libs.
- Fixture files under `config/` and `data/`.

### Integration role
One numbered test case in Shadow’s grouptools suite, validating group-member deletion behavior specifically in the “no_shadow_group” fixture variant and guarding against regressions in file mutation semantics.

### Risks
- Runs against `/etc/*`; safe execution depends entirely on harness sandboxing/chroot/mocked rootfs. Misconfigured environment could alter host account files.
- String message says “remove an user to a group”/“Remove user foo to group” (wording only, but may confuse intent).
- Broad file comparisons can fail from unrelated formatting/order differences, making failures noisy.

### Study notes
- Inspect `config.sh` to confirm isolation strategy and rollback guarantees.
- Check expected `data/group` and `data/gshadow` deltas to understand exact membership/admin-member semantics after deletion.
- Confirm whether this case expects no changes to `/etc/shadow` and `/etc/passwd` beyond strict equality checks.

