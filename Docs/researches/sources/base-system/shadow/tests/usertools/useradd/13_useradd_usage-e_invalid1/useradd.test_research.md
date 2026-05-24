# Research: sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/useradd.test

Source group: `group-007745-e7a4c6618e77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/config.txt`

- **Purpose**: Defines the test fixture state for account/group databases before running the `useradd` negative-usage test.
- **Important symbols/configuration**:
  - Commented credential hints for test environment (`root`, `myuser`).
  - Deliberately inconsistent group membership/admin entries for `foo` across `/etc/group` and `/etc/gshadow`:
    - `users` only in `/etc/group`
    - `tty` only in `/etc/gshadow`
    - `floppy` normal membership
    - `disk` group admin only
    - `fax` and `cdrom` admin+member (with `cdrom` only in `/etc/gshadow`)
- **Dependencies**: Consumed by shared test harness helpers (via `change_config`) that materialize `config/etc/*` fixture files used for later file comparisons.
- **Integration role**: Acts as baseline system-account state; test later asserts `useradd` failure does **not** mutate `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Risks**:
  - Cross-file inconsistencies are intentional but can confuse maintainers if undocumented.
  - If fixture-generation logic changes, this file may no longer map to expected `config/etc/*` outputs.
- **Study notes**:
  - This test is less about group semantics and more about immutability on CLI parse failure.
  - The unusual `foo` entries increase sensitivity to unintended write-side effects.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/useradd.test`

- **Purpose**: Verifies `useradd` behavior for invalid `-e` argument format (`2011-09-09-11`): should fail with specific exit code and usage output, without modifying account files.
- **Important symbols/configuration**:
  - `set -e` for strict failure behavior.
  - Harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle controls:
    - `save_config`, `change_config`, `restore_config`
    - failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Core assertion flow:
    - Run: `useradd -e '2011-09-09-11' nobody`
    - Expect exit status `3`
    - Compare stderr with golden file: `diff -au data/usage.out tmp/usage.out`
    - Verify all key db files unchanged via `compare_file.pl`.
- **Dependencies**:
  - System binary: `useradd`
  - Test artifacts: `data/usage.out`, `config/etc/{passwd,group,shadow,gshadow}`
  - Shared Perl checker: `../../../common/compare_file.pl`
- **Integration role**: Negative CLI contract test in Shadow’s `usertools/useradd` suite; protects parser/validation behavior and non-destructive failure semantics.
- **Risks**:
  - Usage text diff is brittle across localization/version/help-text tweaks.
  - Exit code `3` is an implementation contract; upstream changes may require fixture updates.
  - Relies on stderr formatting and exact whitespace.
- **Study notes**:
  - The `&& exit 1 || { status=$?; }` pattern ensures success is treated as failure while still capturing expected nonzero code.
  - Test validates both **error signaling** (code/message) and **state preservation** (no file mutation), making it a strong regression guard.

