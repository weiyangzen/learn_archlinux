# Research: sources/base-system/shadow/tests/usertools/useradd/29_useradd_usage-U_with-N/useradd.test

Source group: `group-007809-8e6405bea1c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/29_useradd_usage-U_with-N/config.txt`

- **Purpose**: Defines the fixture state for this test case, documenting expected pre-test users/groups and password hints used by the harness.
- **Important symbols/config**:
  - Commented credential notes for `root` and `myuser`.
  - Group-state notes for user `foo`, including intentionally asymmetric membership/admin entries across `/etc/group` vs `/etc/gshadow`.
- **Dependencies**:
  - Consumed indirectly by shared test setup (`save_config` / `change_config`) and expected file snapshots under `config/etc/*`.
- **Integration role**:
  - Provides baseline account/group topology so the test can verify `useradd -U -N` fails without mutating passwd/group databases.
- **Risks**:
  - Asymmetric group/gshadow entries are subtle; if fixture generation changes, expectations may silently drift.
  - Credential comments are informational only; mismatch with real fixture state could mislead debugging.
- **Study notes**:
  - This fixture appears designed to stress group/admin consistency handling, even though this specific test primarily checks option-conflict rejection and no side effects.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/29_useradd_usage-U_with-N/useradd.test`

- **Purpose**: Verifies `useradd` rejects mutually exclusive options `-U` (create user group) and `-N` (no user group), returning exit status `2`, printing expected usage text, and leaving account files unchanged.
- **Important symbols/configuration**:
  - `set -e`: abort on unexpected command failures.
  - `trap '...FAILURE...restore_config' 0`: default-to-fail cleanup until explicitly cleared.
  - `useradd -U -N foo 2>tmp/usage.out && exit 1 || { status=$?; }`: ensures success is treated as failure; captures rejection status.
  - `test "$status" = "2"`: strict expected exit code.
  - `diff -au data/usage.out tmp/usage.out`: exact usage output check.
  - `compare_file.pl config/etc/{passwd,group,shadow,gshadow}` vs live `/etc/*`: no mutation check.
- **Dependencies**:
  - `../../../common/config.sh` and `../../../common/log.sh` for environment setup/logging.
  - `../../../common/compare_file.pl` for file equivalence checks.
  - Fixture files under `config/etc/*` and expected stderr snapshot `data/usage.out`.
  - Requires privileged/system-level test environment where `useradd` and `/etc/*` are test-isolated.
- **Integration role**:
  - Negative-CLI contract test within shadow’s `useradd` usertools suite, guarding argument validation behavior and non-destructive failure semantics.
- **Risks**:
  - Brittle against wording/format changes in usage output.
  - Locale-dependent stderr could break `diff` if environment is not fixed.
  - Relies on strong test isolation; running against a real host `/etc` would be dangerous.
- **Study notes**:
  - Pattern worth reusing: validate both error code and immutability of critical system files after rejected operations.
  - Trap strategy is robust: marks failure by default, then switches off only after explicit success path.

