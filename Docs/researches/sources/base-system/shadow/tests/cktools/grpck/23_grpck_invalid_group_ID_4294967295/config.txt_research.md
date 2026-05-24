# Research: sources/base-system/shadow/tests/cktools/grpck/23_grpck_invalid_group_ID_4294967295/config.txt

Source group: `group-004900-34e331aa3ef5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/grpck/23_grpck_invalid_group_ID_4294967295/config.txt`

- **Purpose**: Declarative fixture input for this test case; defines one test user/group scenario intended to trigger an invalid group-ID validation path.
- **Important symbols/config**:
  - `user foo`
  - `group foo with typo in group` (nonstandard phrase suggests intentional malformed group fixture metadata/content).
- **Dependencies**: Consumed indirectly by the shadow test harness (`change_config` flow in common scripts) to generate temporary `/etc/*` test files.
- **Integration role**: Seeds the environment so `grpck` encounters group data that leads to `invalid group ID '4294967295'`.
- **Risks**:
  - Meaning of `with typo in group` is harness-specific and opaque without parser rules.
  - If fixture parser behavior changes, this test may stop producing the intended invalid-ID condition.
- **Study notes**: Cross-read with harness config parser under `tests/common` to confirm exactly how this text maps to `config/etc/group`.

## `sources/base-system/shadow/tests/cktools/grpck/23_grpck_invalid_group_ID_4294967295/grpck.exp`

- **Purpose**: Expect script that executes `grpck` interactively and asserts exact diagnostics + exit code behavior.
- **Important symbols/config**:
  - `set timeout 2`
  - `expect_after default { ... FAIL ... exit 1 }` for strict failure on unexpected output.
  - Checks for:
    - `invalid group ID '4294967295'`
    - `grpck: no changes`
    - exit status `2`.
- **Dependencies**:
  - `/usr/bin/expect`
  - `/bin/sh`, `id`, `grpck`
  - Root prompt assumption (`expect "# "`), with PS1 set conditionally by UID.
- **Integration role**: Core behavioral assertion layer for this case; validates error reporting and non-modifying behavior.
- **Risks**:
  - Prompt matching is brittle (`# ` expected), so shell/prompt differences can cause false failures.
  - Very short timeout (`2s`) may be flaky on slow CI/VMs.
- **Study notes**: Exit code `2` is part of contract here; compare with other `grpck` tests to map exit-code semantics across error classes.

## `sources/base-system/shadow/tests/cktools/grpck/23_grpck_invalid_group_ID_4294967295/grpck.test`

- **Purpose**: Test driver orchestrating setup, execution, verification, and cleanup.
- **Important symbols/config**:
  - `set -e` for fail-fast behavior.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle:
    1. `save_config`
    2. trap failure -> `restore_config`
    3. `change_config`
    4. run `./grpck.exp`
    5. compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*`
    6. success log + restore + clear trap.
- **Dependencies**:
  - Shared harness functions (`log_start`, `log_status`, `save_config`, `change_config`, `restore_config`)
  - `../../../common/compare_file.pl`
- **Integration role**: Ensures this negative validation test is non-destructive to account databases, not just correct on stdout/exit code.
- **Risks**:
  - Relies on side-effect-heavy system file swapping; interruptions could leave environment inconsistent without robust restore.
  - Assumes shared helper scripts are stable and compatible with this fixture format.
- **Study notes**: This file is the authoritative non-regression check for “detect invalid GID but do not mutate system files.”

