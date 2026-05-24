# Research: sources/base-system/shadow/tests/cktools/pwck/16_pwck_duplicate_entry_shadow_no_changes/config.txt

Source group: `group-004980-a82d83585794`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/16_pwck_duplicate_entry_shadow_no_changes/config.txt`

- **Purpose**: Test fixture metadata describing the account/group setup for this case.
- **Important symbols/configuration**:
  - `user foo`
  - `group foo with typo in group` (appears to be a free-text note; likely intentional typo marker, not machine-validated syntax).
- **Dependencies**: Consumed indirectly by shared test helpers (`change_config` flow in common scripts) that prepare `/etc/*` test files.
- **Integration role**: Provides scenario labeling/context for test case `16` (duplicate shadow entry, user answer “no”, expect no file modifications).
- **Risks**:
  - Ambiguity: this file’s exact parser/consumer is not shown; the “with typo in group” text could be fragile if parsing is strict.
- **Study notes**:
  - Confirm where this file is parsed in `common/config.sh` or related tooling to understand whether it is declarative input or human annotation.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/16_pwck_duplicate_entry_shadow_no_changes/pwck.exp`

- **Purpose**: Interactive `expect` script validating `pwck` behavior when duplicate shadow entries are detected and user declines deletion.
- **Important symbols/configuration**:
  - `set timeout 2`: short interaction timeout.
  - `expect_after default { ... FAIL ... }`: fail-fast on unexpected output.
  - Runs shell prompt setup to normalize expected prompt (`# ` for root).
  - `pwck` interaction sequence:
    - expects `duplicate shadow password entry`
    - prompted twice to `delete line 'foo:!:12977:0:99999:7:::'?`
    - sends `no` both times
    - expects `pwck: no changes`
  - Exit status check expects `2`.
- **Dependencies**:
  - `expect` runtime.
  - System `pwck` binary and test-modified `/etc/shadow`.
  - Root context expected (`expect "# "`).
- **Integration role**: Core behavioral assertion layer for this test case; encodes exact TTY dialogue and return code semantics.
- **Risks**:
  - Highly output-string fragile (locale/message wording changes can break test).
  - Prompt assumptions (`# `) and timeout `2s` can cause flaky failures on slow systems.
  - Hardcoded line content ties test to specific shadow fixture format.
- **Study notes**:
  - Exit code `2` is treated as expected “issues found/no changes” path.
  - Double prompt implies duplicate entries likely trigger repeated remediation prompts.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/16_pwck_duplicate_entry_shadow_no_changes/pwck.test`

- **Purpose**: Shell test harness orchestrating setup, running `pwck.exp`, and asserting no file changes across account DB files.
- **Important symbols/configuration**:
  - `set -e`: abort on command failure.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config`
    - `trap ... restore_config` on exit/failure
    - `change_config`
    - run `./pwck.exp`
    - compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*`
    - success logging and cleanup.
- **Dependencies**:
  - Common harness scripts/functions (`log_start`, `save_config`, `change_config`, `restore_config`, `log_status`).
  - `compare_file.pl` comparator utility.
  - Prepared `config/etc/*` fixture files.
- **Integration role**: End-to-end regression test wrapper ensuring interactive refusal path leaves all auth databases unchanged.
- **Risks**:
  - Description string says `grpck` while test runs `pwck` (minor naming inconsistency that can confuse maintenance).
  - Writes/reads real `/etc/*` paths; depends on harness isolation/sandbox guarantees.
  - If trap/restore path fails, host state risk exists in non-isolated environments.
- **Study notes**:
  - This test verifies both behavioral output (`pwck.exp`) and state immutability (file comparisons), giving strong coverage of “no changes” contract.

