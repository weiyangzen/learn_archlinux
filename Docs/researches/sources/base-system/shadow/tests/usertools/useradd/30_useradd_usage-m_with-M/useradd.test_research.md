# Research: sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/useradd.test

Source group: `group-007813-c36b83ca40b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/config.txt`
- **Purpose**: Test fixture notes describing pre-seeded account/group state for this `useradd` scenario.
- **Important symbols/config**:
  - Documents synthetic users/passwords and group relationships for `foo`.
  - Highlights split/inconsistent membership/admin records across `/etc/group` vs `/etc/gshadow` (e.g., “only in …”).
- **Dependencies**:
  - Consumed indirectly by test harness config staging (`save_config`/`change_config`/`restore_config` in common scripts).
  - Paired with `config/etc/*` baseline files checked later by the test script.
- **Integration role**:
  - Provides a controlled identity database state so `useradd -M -m foo` can be validated without unrelated side effects.
- **Risks**:
  - Edge-case group/gshadow asymmetry can make tests sensitive to tool behavior changes in how group metadata is reconciled.
  - Password comments are informational; if interpreted as required runtime inputs, readers may mis-assume extra setup is needed.
- **Study notes**:
  - The “only in” annotations are important: this fixture is not just nominal data, it intentionally encodes inconsistency cases.

### `sources/base-system/shadow/tests/usertools/useradd/30_useradd_usage-m_with-M/useradd.test`
- **Purpose**: Verifies `useradd` rejects conflicting flags `-m` (create home) and `-M` (do not create home), returning usage + exit code `2`, with no account DB changes.
- **Important symbols/config**:
  - `set -e`: fail-fast execution.
  - `trap '...FAILURE...restore_config' 0`: default cleanup/failure logging on script exit.
  - `log_start`, `log_status`, `save_config`, `change_config`, `restore_config` from shared harness.
  - `status` capture from failed `useradd` invocation; explicitly asserted `test "$status" = "2"`.
  - `diff -au data/usage.out tmp/usage.out`: exact usage-output contract check.
  - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` equality against fixture baselines.
- **Dependencies**:
  - Shared test libs: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - Golden file: `data/usage.out`.
  - Writable/controlled `/etc/*` test environment provided by harness.
- **Integration role**:
  - Negative-argument-validation test in `useradd` usertools suite; guards CLI semantics and non-modification guarantees on invalid invocation.
- **Risks**:
  - Usage text diffs can fail on benign formatting/message changes (high brittleness).
  - Locale-dependent output could break `data/usage.out` matching if locale isn’t fixed.
  - Assumes harness safely virtualizes system account files; unsafe outside isolated test environment.
- **Study notes**:
  - Key contract is dual: **correct error signaling** (status 2 + usage) and **zero mutation** of identity databases.
  - Final `trap '' 0` disables failure trap after explicit success path cleanup.

