# Research: sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/useradd.test

Source group: `group-007805-afaf0d3b487f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/config.txt`

### Purpose
Defines the fixture scenario for a `useradd` usage/validation test where `-U` is combined with `-g`. It describes pre-existing account/group topology used to validate behavior.

### Important symbols / configuration
- Password notes:
  - root: `rootF00barbaz`
  - myuser: `myuserF00barbaz`
- Group-state notes for user `foo`:
  - Member in `users` only via `/etc/group`
  - Member in `tty` only via `/etc/gshadow`
  - Member in `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only via `/etc/gshadow`

### Dependencies
- Consumed indirectly by test harness/config staging (`save_config`/`change_config`/`restore_config` flow in sibling test script and common helpers).
- Relies on shadow test layout conventions for generated `config/etc/*` files.

### Integration role
Provides a non-trivial group/gshadow matrix so the test can detect unintended mutations when `useradd` should reject invalid option combinations.

### Risks
- Human-readable fixture description can drift from actual `config/etc/*` content if not maintained together.
- Split membership/admin state across `/etc/group` vs `/etc/gshadow` increases fragility if parsers/tools normalize differently.

### Study notes
- Key detail is asymmetry between group and gshadow entries; this is likely intentional to catch regressions in both files.
- The fixture implies the test expectation is “no account DB changes on option-error path.”

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/useradd.test`

### Purpose
End-to-end negative test: verifies `useradd -U -g 100 foo` is rejected, returns status `2`, prints expected usage output, and leaves account databases unchanged.

### Important symbols / configuration
- `set -e`: fail fast on unexpected errors.
- `log_start`, `log_status`: logging via `../../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: environment setup/teardown via `../../../common/config.sh`.
- Trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup on early exit.
- Core assertion path:
  - Runs `useradd -U -g 100 foo 2>tmp/usage.out`
  - Expects command failure and captures `$status`
  - Asserts `status == 2`
  - `diff -au data/usage.out tmp/usage.out`
- State-integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

### Dependencies
- Shell environment with `useradd`, `diff`, `cat`, `test`.
- Shared test infra scripts and `compare_file.pl`.
- Fixture files under `config/etc/*` and expected stderr in `data/usage.out`.

### Integration role
Acts as regression coverage for CLI option validation in shadow’s `useradd`, specifically mutual exclusivity/invalid combination handling and rollback/no-side-effect guarantees.

### Risks
- Usage-text diff is brittle across localization/version wording changes.
- Exit code contract (`2`) is strict; upstream behavior changes will fail test even if rejection still occurs.
- Trap on signal `0` is POSIX-sh compatible but can obscure root cause if teardown fails.

### Study notes
- Test validates both behavior and data safety: rejection message + immutable account files.
- The explicit compare of all four account DB files is strong evidence this case guards against partial writes on parser/option errors.

