# Research: sources/base-system/shadow/tests/cktools/grpck/20_grpck_duplicate_entry_gshadow_delete_second/config.txt

Source group: `group-004892-eb05bf0f0e0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `20_grpck_duplicate_entry_gshadow_delete_second`
- **Purpose**: Declares test fixture intent: user/group setup for a `grpck` scenario involving duplicate `gshadow` entries and a deliberately bad group record (`"group foo with typo in group"`).
- **Important symbols/config**: Plain directives:
  - `user foo`
  - `group foo with typo in group`
  This suggests fixture-generation logic in shared test tooling interprets these lines.
- **Dependencies**: Indirect dependency on the surrounding cktools fixture system (`change_config` path in the `.test` script), which likely consumes `config.txt`.
- **Integration role**: Input spec for preparing `/etc/*` files before running interactive `grpck` validation in `grpck.exp`.
- **Risks**: Format is nonstandard shell/config syntax; if parser expectations change, this fixture may silently misconfigure test state.
- **Study notes**: Verify where this file is parsed (likely common test setup scripts) to confirm exact semantics of `"with typo in group"`.

## `grpck.exp`
- **Purpose**: Automates an interactive `grpck` session, specifically validating duplicate shadow-group detection and deleting the **second** duplicate entry.
- **Important symbols/config**:
  - `expect_after default { ... FAIL ... }` enforces fail-fast on unexpected output/timeouts.
  - Runs `grpck`, expects prompt sequence:
    - `"duplicate shadow group entry"`
    - first delete prompt for `foo:*::daemon` → answers `no`
    - second delete prompt for `foo:*::bin` → answers `yes`
  - Expects `"grpck: the files have been updated"` and exit code `2`.
- **Dependencies**: `expect`, `/bin/sh`, `grpck`, root shell prompt handling (`PS1='# '` when UID 0).
- **Integration role**: Behavioral core of the test case; encodes exact operator choices and expected diagnostic text.
- **Risks**:
  - Brittle against localization/text changes in `grpck` messages.
  - Prompt matching assumes root prompt `# ` and specific record ordering.
  - Short `timeout 2` may be flaky on slow CI.
- **Study notes**: Exit code `2` is meaningful here (updated files). Cross-check `grpck` exit-code contract in upstream docs/source.

## `grpck.test`
- **Purpose**: End-to-end test harness that sets up config, runs `grpck.exp`, then validates system database files against expected outputs.
- **Important symbols/config**:
  - `set -e` for strict failure behavior.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config`
    - trap failure -> `restore_config`
    - `change_config`
    - run `./grpck.exp`
    - compare files via `../../../common/compare_file.pl`
  - Verifies `/etc/passwd`, `/etc/group`, `/etc/shadow` unchanged vs `config/etc/*`, and `/etc/gshadow` equals `data/gshadow`.
- **Dependencies**: Common test framework scripts, Perl compare tool, privileged access to system `/etc/*` test sandbox.
- **Integration role**: Orchestrator ensuring mutation is limited to intended target (`gshadow`) and logs SUCCESS/FAILURE consistently.
- **Risks**:
  - Relies on shared helper behavior not visible here.
  - Touching `/etc/*` requires safe isolated environment; dangerous if run outside controlled test context.
  - Ordering-sensitive expectation in `grpck.exp` can cause nondeterministic failures if entry order differs.
- **Study notes**: Inspect `common/config.sh` to confirm whether file operations are chrooted/mock-mounted or host-mutating.

