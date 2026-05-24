# Research: sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/groupdel.test

Source group: `group-006153-b9664cd19900`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (`sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/config.txt`)

### Purpose
Defines the test fixture context for the `groupdel --help` usage test, mainly documenting expected credentials and baseline account/group state.

### Important symbols / configuration
- Commented credential hints:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- State note: `user foo, in group users`

### Dependencies
- Consumed indirectly by the test harness/config management helpers (`save_config`, `change_config`, `restore_config`) from shared scripts.
- Works with fixture files under `config/etc/*` used for post-test integrity checks.

### Integration role
- Acts as human-readable fixture metadata for this test directory.
- Helps align local fixture expectations with the test script’s no-mutation assertions.

### Risks
- Mostly comments; risk is drift between documented account/group state and actual fixture files.
- If fixture passwords/state change without updating this file, troubleshooting becomes harder.

### Study notes
- This file is descriptive, not executable.
- The test’s real assertions come from `groupdel.test` plus `config/etc/*` comparisons.

---

## `groupdel.test` (`sources/base-system/shadow/tests/grouptools/groupdel/10_groupdel_usage/groupdel.test`)

### Purpose
Verifies that `groupdel --help` prints the expected usage text and does not modify account databases.

### Important symbols / configuration
- `set -e`: abort on command failure.
- Shared harness includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle/harness calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Primary assertion:
  - `groupdel --help > tmp/usage.out`
  - `diff -au data/usage.out tmp/usage.out`
- No-side-effect checks:
  - `compare_file.pl config/etc/{passwd,group,shadow,gshadow}` vs live `/etc/*`

### Dependencies
- External command under test: `groupdel`.
- Fixture file: `data/usage.out` (golden help output).
- Shared Perl comparator: `../../../common/compare_file.pl`.
- Writable `tmp/` directory.

### Integration role
- One focused test case in Shadow’s `grouptools/groupdel` suite.
- Confirms CLI UX contract (`--help` output) and safety contract (read-only behavior).

### Risks
- Golden-output brittleness: help text formatting/version changes can fail test even if behavior is acceptable.
- Locale/environment sensitivity if `groupdel --help` output is translated or differs by build options.
- Runs checks against `/etc/*`; relies on harness virtualization/redirection. Misconfigured harness could target real system files.

### Study notes
- Message text says “failure message” before `diff`, but logic checks usage output equality.
- Strong pattern for command-line tests: run command, compare stdout to fixture, then verify zero mutation of auth/group files.

