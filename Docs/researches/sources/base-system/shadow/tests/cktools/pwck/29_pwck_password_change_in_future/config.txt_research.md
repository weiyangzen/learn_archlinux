# Research: sources/base-system/shadow/tests/cktools/pwck/29_pwck_password_change_in_future/config.txt

Source group: `group-005016-d586d1426670`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/pwck/29_pwck_password_change_in_future/config.txt`

### Purpose
Defines the test scenario metadata for case `29_pwck_password_change_in_future`, including expected test users/password hints and group-membership conditions.

### Important symbols/configuration
- Commented password hints:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- User/group scenario lines for `foo`, including intentionally split presence across `/etc/group` vs `/etc/gshadow` for some groups.

### Dependencies
- Human-readable fixture context consumed by the test setup process (exact consumer not shown in provided files).
- Must stay consistent with actual `config/etc/*` files used by the test.

### Integration role
Acts as scenario documentation/config intent for this pwck test directory, helping explain what account/group state is being validated.

### Risks
- Potential drift: text can become inconsistent with real fixture files if edited separately.
- Contains mixed concerns (password hints + group topology), which can obscure the specific “password change in future” focus.

### Study notes
- Treat this as descriptive scaffolding, not executable logic.
- Cross-check with actual `config/etc/passwd`, `shadow`, `group`, `gshadow` when validating behavior assumptions.

---

## FILE: `sources/base-system/shadow/tests/cktools/pwck/29_pwck_password_change_in_future/pwck.test`

### Purpose
Shell test harness that verifies `pwck -r` detects an invalid password-change timestamp condition and reports it without mutating account database files.

### Important symbols/configuration
- `set -e`: fail-fast script behavior.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion path:
  - Run `pwck -r >tmp/pwck.out` and expect non-zero.
  - Capture exit as `status`, assert `test "$status" = "2"`.
  - `diff -au data/pwck.out tmp/pwck.out` for exact output match.
- Post-check immutability:
  - `compare_file.pl` compares `config/etc/{passwd,group,shadow,gshadow}` against live `/etc/*`.

### Dependencies
- External binary: `pwck`.
- Expected output fixture: `data/pwck.out`.
- Helper scripts/perl comparator in `../../../common/`.
- Writable `tmp/` directory.
- A controlled test environment where `/etc/*` is redirected or sandboxed by `change_config` logic (implementation not shown here).

### Integration role
This is a regression/behavior test in Shadow’s `cktools/pwck` suite, validating:
1. correct diagnostic exit code (`2`) for this class of issue,  
2. deterministic report text,  
3. no unintended file modifications.

### Risks
- Output diff is brittle to message wording/format changes across `pwck` versions or locales.
- Exit-code contract (`2`) is strict; upstream behavior changes will fail test even if diagnostics remain acceptable.
- Relies on helper scripts for environment isolation; if that isolation breaks, `/etc/*` checks may be unsafe or flaky.

### Study notes
- Read this test as a three-part contract: **detect**, **report**, **do not modify**.
- If failures occur, triage in this order: `status` mismatch, report diff mismatch, file-immutability mismatch.

