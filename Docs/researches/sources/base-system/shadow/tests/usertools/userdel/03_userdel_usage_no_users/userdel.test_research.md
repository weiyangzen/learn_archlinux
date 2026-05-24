# Research: sources/base-system/shadow/tests/usertools/userdel/03_userdel_usage_no_users/userdel.test

Source group: `group-007985-d1ee1a03ad0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/03_userdel_usage_no_users/config.txt`

### Purpose
Defines the fixture scenario for a `userdel` misuse test: system contains references to user `foo` in group databases, but no proper user entry should be deleted during this test path.

### Important symbols / configuration
- Commented credentials indicate expected test environment defaults:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Group-state notes for `foo` are intentionally varied across group backends:
  - Present only in `/etc/group` for `users`
  - Present only in `/etc/gshadow` for `tty`
  - Member/admin combinations for `floppy`, `disk`, `fax`, `cdrom`

### Dependencies
- Consumed indirectly by test harness setup (`change_config`/`save_config` flow in shared scripts).
- Relies on shadow test framework conventions for generating `config/etc/*` baseline files.

### Integration role
Provides edge-case account/group topology used by `03_userdel_usage_no_users` to ensure argument-parsing failure does not mutate account databases.

### Risks
- Fixture drift: if generated `config/etc/*` no longer reflects this intent, assertions may pass/fail for wrong reasons.
- Asymmetric `/etc/group` vs `/etc/gshadow` membership can hide parser/backend inconsistencies if not explicitly validated elsewhere.

### Study notes
- This file is scenario documentation, not executable logic.
- Useful for understanding why post-run integrity checks cover all four files (`passwd`, `group`, `shadow`, `gshadow`).

---

## FILE: `sources/base-system/shadow/tests/usertools/userdel/03_userdel_usage_no_users/userdel.test`

### Purpose
Verifies `userdel` behavior when called incorrectly (`userdel -f` without username):
1. exits with status `2`
2. prints expected usage text
3. leaves account/group databases unchanged

### Important symbols / configuration
- `set -e`: fail-fast shell behavior.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `change_config` / `restore_config`: test fixture lifecycle.
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Key assertions:
  - Command failure capture with explicit `$status`
  - `test "$status" = "2"`
  - `diff -au data/usage.out tmp/usage.out`
  - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

### Dependencies
- Shared framework scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- Expected output fixture: `data/usage.out`
- Writable temp path: `tmp/usage.out`
- System `userdel` binary under test.

### Integration role
A negative-usage regression test in shadow’s `usertools/userdel` suite, ensuring CLI contract and non-destructive behavior on invalid invocation.

### Risks
- Exact diff on usage text is brittle across localization/version changes.
- Implicit assumption that exit code `2` is stable API for usage errors.
- If trap/cleanup is bypassed by unexpected shell behavior, local system files could remain altered in test environment.

### Study notes
- Test intentionally validates both UX contract (usage message) and safety invariant (no file mutation).
- The `&& exit 1 || { status=$?; }` pattern is central: it enforces “must fail” semantics while preserving exit status for assertion.

