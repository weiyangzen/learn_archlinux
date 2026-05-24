# Research: sources/base-system/shadow/tests/cktools/grpck/28_grpck_usage/grpck.test

Source group: `group-004913-8eaa95d0813f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/28_grpck_usage/config.txt`

### Purpose
Defines the account/group fixture narrative for this test case directory. It documents expected `/etc/group` vs `/etc/gshadow` inconsistencies and memberships for user `foo`.

### Important symbols/configuration
- Commented credentials context:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Group consistency scenarios:
  - `foo` only in `/etc/group` for `users`
  - `foo` only in `/etc/gshadow` for `tty`
  - Regular membership/admin combinations for `floppy`, `disk`, `fax`, `cdrom`

### Dependencies
- Indirectly consumed by test harness config staging (`save_config` / `change_config`), not parsed directly in the shown script.

### Integration role
Acts as fixture documentation/input for the `28_grpck_usage` test environment; helps explain what local `config/etc/*` files are meant to represent.

### Risks
- Drift risk: comments/scenario lines may become stale if underlying fixture files change.
- Ambiguity risk: this text is descriptive; correctness ultimately depends on actual `config/etc/*` files.

### Study notes
For this specific usage test (`grpck -h`), these membership inconsistencies are likely incidental fixture context rather than the assertion target.

---

## FILE: `sources/base-system/shadow/tests/cktools/grpck/28_grpck_usage/grpck.test`

### Purpose
Validates that `grpck -h` prints the expected usage output and that running it does **not** modify passwd/group/shadow/gshadow files.

### Important symbols/configuration
- `set -e`: fail fast on command errors.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default-exit failure handler until cleared.
- Harness calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Assertions:
  - `grpck -h > tmp/usage.out`
  - `diff -au data/usage.out tmp/usage.out` (exact usage output match)
  - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` immutability.

### Dependencies
- Local harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- External tools/binaries:
  - `grpck`, `diff`, `cat`, shell utilities.
- Fixture files:
  - `data/usage.out`
  - `config/etc/*`

### Integration role
This is a regression/safety test in the shadow `cktools/grpck` suite focused on CLI help behavior and side-effect safety for a read-only invocation.

### Risks
- Fragile output matching: exact `diff` can fail on harmless formatting/version changes.
- Environment sensitivity: assumes test harness can stage/compare `/etc/*` safely.
- Trap semantics: any early exit is marked failure unless the success path clears trap (`trap '' 0`).

### Study notes
Good pattern for command help tests: verify both output contract and filesystem non-mutation. Consider locale pinning if usage text can vary by environment.

