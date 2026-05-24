# Research: sources/base-system/shadow/tests/cktools/pwck/09_pwck_missing_field_shadow_no_changes/config.txt

Source group: `group-004962-ebea9be69e70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/09_pwck_missing_field_shadow_no_changes/config.txt`
- **Purpose**: Human-readable scenario label for this test case; indicates a `user foo` setup and a `group foo` case with a gshadow typo condition.
- **Important symbols/configuration**: Two short descriptors (`user foo`, `group foo with typo in gshadow`) that document intended fixture state.
- **Dependencies**: Consumed indirectly by the test fixture setup in this case directory (not executable itself).
- **Integration role**: Acts as case metadata so maintainers can quickly identify what integrity condition `pwck` is being exercised against.
- **Risks**: Text is informal and not machine-validated; drift can occur between this description and actual `config/etc/*` fixture files.
- **Study notes**: Treat this file as intent documentation, and verify real behavior from `pwck.exp` plus post-check comparisons in `pwck.test`.

### `sources/base-system/shadow/tests/cktools/pwck/09_pwck_missing_field_shadow_no_changes/pwck.exp`
- **Purpose**: Interactive Expect script that drives `pwck` and explicitly refuses proposed repairs, validating the “no changes” path.
- **Important symbols/configuration**:
  - `set timeout 2` keeps test strict/fast.
  - `expect_after default { ... FAIL ... }` makes any unexpected output a hard failure.
  - Verifies prompts:
    - missing shadow entry for `foo`
    - invalid shadow entry deletion prompt (`foo:!:12977:0:99999:7::`)
  - Sends `no` to both repair prompts.
  - Asserts `pwck: no changes` and exit code `2`.
- **Dependencies**: `/usr/bin/expect`, `/bin/sh`, `id`, and `pwck`; assumes root shell prompt handling (`# `) for deterministic expectations.
- **Integration role**: Core behavior assertion layer for this case, proving `pwck` detects issues but does not mutate system files when operator declines.
- **Risks**:
  - Prompt text coupling is brittle across locale/output wording changes.
  - Very short timeout can cause flaky failures on slow CI environments.
  - Assumes prompt format and privilege context.
- **Study notes**: Exit code `2` is a key semantic here (errors found, no fix applied); this is the main contract to preserve if `pwck` messaging evolves.

### `sources/base-system/shadow/tests/cktools/pwck/09_pwck_missing_field_shadow_no_changes/pwck.test`
- **Purpose**: Shell harness that prepares fixture files, runs `pwck.exp`, and verifies no database file changes occurred.
- **Important symbols/configuration**:
  - `set -e` for fail-fast behavior.
  - Sources shared helpers: `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle functions: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status ... "FAILURE"; restore_config' 0`.
  - Post-run invariants via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**: Shared common scripts/functions and `compare_file.pl`; requires fixture directory `config/etc/*`.
- **Integration role**: End-to-end regression guard ensuring interactive “no” responses in `pwck` lead to zero file mutations across all account databases.
- **Risks**:
  - Operates on `/etc/*` through test harness indirection; isolation correctness depends entirely on `change_config`/`restore_config`.
  - If trap/restore paths break, tests can leak state.
  - Comparison coverage is file-content based, so subtle metadata/permission changes are not validated here.
- **Study notes**: This script is the immutability oracle for the case; `pwck.exp` proves dialogue/exit behavior, while this file proves persisted state is unchanged.

