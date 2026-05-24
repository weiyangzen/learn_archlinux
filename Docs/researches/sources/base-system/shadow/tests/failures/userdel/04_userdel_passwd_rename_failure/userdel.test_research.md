# Research: sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/userdel.test

Source group: `group-005535-e21984fb396c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/config.txt`

### Purpose
Defines initial fixture state for this failure test case: a group `foo` with `GID 1000`.

### Important symbols / configuration
- `group foo, GID 1000`: minimal identity data needed so `userdel foo` runs against a known account/group setup.

### Dependencies
- Consumed by test harness setup (`change_config`/fixture application from common scripts), not executed directly.

### Integration role
- Serves as declarative input for the failure scenario in the sibling `userdel.test`.

### Risks
- Very minimal fixture; if other required user/group records are expected elsewhere, this file alone does not show them.

### Study notes
- To fully understand fixture expansion, inspect common config loader logic (`../../../common/config.sh`) and generated `config/etc/*` snapshots.

---

## `sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/userdel.test`

### Purpose
Validates that `userdel` fails correctly when writing `/etc/passwd` fails due to a simulated `rename()` failure, and that account databases remain unchanged.

### Important symbols / configuration
- `set -e`: abort on unexpected command failures.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: pulls shared fixture/logging helpers.
- `save_config`, `change_config`, `restore_config`: test environment lifecycle.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: cleanup + failure logging on exit unless cleared.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/passwd`
- Expected behavior checks:
  - `userdel foo` must fail (`status` captured, expected `1`).
  - stderr must match golden file: `diff -au data/userdel.err tmp/userdel.err`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` compared to expected baseline using `compare_file.pl`.

### Dependencies
- Shared test infrastructure: `config.sh`, `log.sh`, `rename_failure.so`, `compare_file.pl`.
- Golden stderr fixture: `data/userdel.err`.
- System tool under test: `userdel`.

### Integration role
- Part of `shadow` failure-regression suite ensuring transactional safety: on passwd update failure, operation reports error and does not partially mutate auth/account files.

### Risks
- Error-text diff is brittle across message wording/localization/platform differences.
- Relies on dynamic linker preloading; environments restricting `LD_PRELOAD` may break test semantics.
- Assumes `userdel` exit code `1` for this failure class; implementation changes could require fixture updates.
- Uses real `/etc/*` paths under harness control; isolation correctness is critical.

### Study notes
- Confirm exact failure hook behavior in `rename_failure.so` (which syscalls/paths are intercepted).
- Review `data/userdel.err` for expected diagnostics contract.
- Cross-check whether other `userdel` failure tests assert different exit codes to map error taxonomy.

