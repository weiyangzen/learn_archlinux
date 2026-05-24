# Research: sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/useradd.test

Source group: `group-007769-e18e440fc9a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/config.txt`
- **Purpose**: Defines the initial account/group fixture for this test case, including intentionally inconsistent membership/admin records across `/etc/group` and `/etc/gshadow`.
- **Important symbols/configuration**:  
  - Commented credential notes for test identities (`root`, `myuser`).  
  - `user foo` appears with mixed membership/admin states:
    - `users` only in `/etc/group`
    - `tty` only in `/etc/gshadow`
    - `floppy` member
    - `disk` admin
    - `fax` admin + member
    - `cdrom` admin + member only in `/etc/gshadow`
- **Dependencies**: Consumed indirectly by harness helpers (`save_config`/`change_config`) in the test script, which materialize `config/etc/*` baselines.
- **Integration role**: Acts as a stability guard: even with malformed `useradd -K` input, these pre-existing account/group records must remain unchanged.
- **Risks**: Fixture complexity can hide regressions if a failure modifies only one of `/etc/group` or `/etc/gshadow`; this file intentionally includes split-state entries to catch that class.
- **Study notes**: This fixture is not about successful user creation; it is about preserving system DB integrity under CLI-usage failure paths.

### `sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/useradd.test`
- **Purpose**: Verifies `useradd` error handling for invalid `-K` usage (`useradd -K 'VALUE' nobody`), including exit code, stderr usage text, and no side effects on account databases.
- **Important symbols/configuration**:
  - `set -e` with explicit failure capture around `useradd` via `&& exit 1 || { status=$?; }`.
  - Expected exit status: `3` (`test "$status" = "3"`).
  - Expected stderr comparison: `diff -au data/usage.out tmp/usage.out`.
  - State integrity checks: `compare_file.pl` against `config/etc/passwd`, `group`, `shadow`, `gshadow`.
  - Lifecycle controls: `save_config`, `change_config`, `restore_config`, `trap ... restore_config`.
- **Dependencies**:
  - `../../../common/config.sh` and `../../../common/log.sh`.
  - `../../../common/compare_file.pl`.
  - Fixture/output files: `config/etc/*`, `data/usage.out`, `tmp/usage.out`.
  - System binary under test: `useradd`.
- **Integration role**: Negative-CLI test in Shadow’s usertools suite; ensures parser/usage validation behavior is stable and non-mutating.
- **Risks**:
  - Usage-message diff is brittle to wording/format changes (localization/version churn).
  - Hard-coded exit code (`3`) may differ across implementations/ports.
  - Relies on full stderr match, which can fail on benign formatting differences.
- **Study notes**:
  - The core contract tested is: invalid `-K` syntax should fail early, emit canonical usage, and leave NSS files untouched.
  - Trap-based cleanup is critical; failed runs still restore config to prevent cross-test contamination.

