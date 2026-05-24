# Research: sources/base-system/shadow/tests/usertools/useradd/10_useradd_usage-d_invalid1/useradd.test

Source group: `group-007733-680285d6980e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/10_useradd_usage-d_invalid1/config.txt`

- **Purpose**: Documents the synthetic account/group state used by this test case so passwd/group/shadow/gshadow fixtures are coherent before running `useradd`.
- **Important symbols/configuration**:
  - Comments indicate known test credentials (`root`, `myuser`) but explicitly note “no testsuite password”.
  - User/group topology for `foo` is intentionally uneven across databases:
    - `users` only in `/etc/group`
    - `tty` only in `/etc/gshadow`
    - `floppy` normal group membership
    - `disk` admin-only
    - `fax` admin + member
    - `cdrom` admin + member only in `/etc/gshadow`
- **Dependencies**: Consumed indirectly by test harness config snapshots under `config/etc/*` that are later compared to live `/etc/*`.
- **Integration role**: Defines edge-case group metadata so the test can detect unintended side effects from an invalid `useradd` invocation.
- **Risks**:
  - Asymmetric `/etc/group` vs `/etc/gshadow` entries can make failures noisy/hard to interpret if fixtures drift.
  - Credential comments could be misread as active setup rather than documentation.
- **Study notes**: This fixture emphasizes integrity checks under malformed CLI input, not account creation behavior.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/10_useradd_usage-d_invalid1/useradd.test`

- **Purpose**: Verifies `useradd` rejects an invalid home directory argument (`-d '/home/no:body'`) with the expected exit code and usage text, while leaving account databases unchanged.
- **Important symbols/configuration**:
  - `set -e` for strict failure handling.
  - Harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle controls:
    - `save_config`, `change_config`, `restore_config`
    - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on any exit.
  - Core assertion flow:
    - Run `useradd ... 2>tmp/usage.out`; expect failure.
    - Capture nonzero `status`; require `status == 3`.
    - `diff -au data/usage.out tmp/usage.out` to pin exact usage output.
    - Compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture copies via `compare_file.pl`.
- **Dependencies**:
  - `useradd` binary semantics (exit codes + stderr usage format).
  - Common shell helpers (`config.sh`, `log.sh`) and Perl comparator (`compare_file.pl`).
  - Fixture files in `config/etc/*` and golden stderr file `data/usage.out`.
- **Integration role**: Negative CLI-usage regression test in the shadow `usertools/useradd` suite; protects both interface contract (code/message) and no-mutation guarantee.
- **Risks**:
  - Brittle to wording/format changes in usage output (`diff` exact-match).
  - Exit-code expectation (`3`) is implementation-specific and may vary across versions/patches.
  - Relies on trap-based cleanup; abrupt environment issues could still leave residue.
- **Study notes**: This is a strict contract test: malformed option value must fail deterministically and produce zero state drift across all four account DB files.

