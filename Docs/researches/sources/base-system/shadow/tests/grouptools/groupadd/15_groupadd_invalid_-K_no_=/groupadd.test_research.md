# Research: sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/groupadd.test

Source group: `group-006066-ed6a7e4780a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config.txt`

### Purpose
Defines the fixture state for this `groupadd` negative test case: account/group membership relationships expected before and after execution.

### Important Symbols / Configuration
- Commented credentials indicate test environment assumptions:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- User/group mapping notes for `foo` intentionally include split-source membership:
  - only in `/etc/group` for `users`
  - only in `/etc/gshadow` for `tty`
  - regular/member/admin combinations across `floppy`, `disk`, `fax`, `cdrom`

### Dependencies
- Consumed by shared test harness functions (`save_config`, `change_config`, `restore_config`) sourced in the test script.
- Implies corresponding `config/etc/*` files exist and must align with these notes.

### Integration Role
- Serves as canonical fixture documentation for filesystem-backed account DB state used by this test directory.
- Supports regression checks that no account DB files are modified when `groupadd -K` input is invalid.

### Risks
- Drift risk: human-readable notes may diverge from actual `config/etc/{passwd,group,shadow,gshadow}` fixture files.
- Edge-case coverage risk: fixture complexity (group-only vs gshadow-only entries) may obscure whether failure path is purely argument parsing vs side-effect handling.

### Study Notes
- Treat this file as scenario metadata, not executable logic.
- Verify consistency against concrete fixture files when investigating failures.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/groupadd.test`

### Purpose
Validates that `groupadd` rejects `-K` options missing `key=value` form (`groupadd -K GID_MAX foo`), returns status `3`, emits expected error text, and leaves account DB files unchanged.

### Important Symbols / Configuration
- `set -e`: fail fast except where command failure is intentionally captured.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging:
  - `log_start`, `log_status`
- Environment lifecycle:
  - `save_config`, `change_config`, `restore_config`
  - failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion flow:
  - Run invalid command, require non-zero, capture `$status`
  - Assert `test "$status" = "3"`
  - Compare stderr with golden file: `diff -au data/groupadd.err tmp/groupadd.err`
  - Compare all critical files unchanged via `compare_file.pl`:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

### Dependencies
- Runtime tools: `groupadd`, `diff`, shell utilities.
- Project scripts: `config.sh`, `log.sh`, `compare_file.pl`.
- Test data: `data/groupadd.err`, `config/etc/*`.
- Writable temp path: `tmp/groupadd.err`.

### Integration Role
- Part of `shadow` grouptools regression suite ensuring strict CLI validation for `-K`.
- Guards against two regressions simultaneously:
  - wrong exit code / error reporting
  - unintended mutation of account databases on parse failure

### Risks
- Exit-code coupling: hard-coded `3` may break if upstream `groupadd` changes errno mapping while behavior is otherwise acceptable.
- Message brittleness: exact stderr diff may fail on minor wording/localization changes.
- `set -e` + command grouping is subtle; future edits could accidentally bypass intended non-zero capture logic.

### Study Notes
- This is a strong “no side effects on invalid input” test pattern.
- Similar tests likely exist for other malformed `-K` forms; cross-check for consistency in exit code and stderr policy.

