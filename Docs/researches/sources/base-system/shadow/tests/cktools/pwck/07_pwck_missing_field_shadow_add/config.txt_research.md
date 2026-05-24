# Research: sources/base-system/shadow/tests/cktools/pwck/07_pwck_missing_field_shadow_add/config.txt

Source group: `group-004956-c021678dca71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt`
**Purpose**
- Defines fixture intent for this test case: a `foo` user exists, and the matching group metadata is intentionally inconsistent (`gshadow` typo).

**Important symbols/configuration**
- `user foo`: target account for `pwck` reconciliation flow.
- `group foo with typo in gshadow`: explicitly injects malformed/mismatched group-shadow state.

**Dependencies**
- Consumed by the shared test harness (`change_config` from common scripts) to synthesize `/etc/*` test files before running `pwck`.

**Integration role**
- Drives the scenario setup for `07_pwck_missing_field_shadow_add`: missing `/etc/shadow` entry plus additional invalid shadow-line behavior after attempted add.

**Risks**
- Human-readable shorthand (“with typo in gshadow”) depends on parser behavior in harness tooling; brittle if fixture parser semantics change.

**Study notes**
- This file is declarative scenario input, not a direct system config file.

---

## `pwck.exp`
**Purpose**
- Automates interactive `pwck` session validation with `expect`, including answering prompts and asserting exact diagnostics/outcome.

**Important symbols/configuration**
- `set timeout 2`: short interaction timeout.
- `expect_after default { ... FAIL ... }`: any unexpected output/path fails test immediately.
- Prompt setup: forces root-like `PS1='# '` when running as UID 0.
- Key expectations:
  - `"no matching password file entry in /etc/shadow"`
  - Prompt to add user `foo` in `/etc/shadow`.
  - `"invalid shadow password file entry"` after add attempt.
  - Prompt to delete invalid line `'foo:!:12977:0:99999:7::'`.
  - Final `"pwck: the files have been updated"`.
  - Exit status check expects `2`.

**Dependencies**
- `/usr/bin/expect`, `/bin/sh`, and system `pwck`.
- Relies on exact English message strings from `pwck`.

**Integration role**
- Core behavioral assertion engine for this test case; verifies both remediation prompts and final status code path.

**Risks**
- Locale/output-string fragility: message text changes can break test without functional regression.
- Tight timeout (`2s`) can cause flaky failures on slow systems/CI.
- Assumes root prompt branch (`expect "# "`) after PS1 assignment.

**Study notes**
- Exit code `2` is treated here as “files updated with issues handled,” not simple success (`0`).

---

## `pwck.test`
**Purpose**
- Orchestrates end-to-end test lifecycle: snapshot configs, apply fixture, run `expect` script, verify resulting system files, restore baseline.

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- Sources shared harness:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`
  - `change_config`
  - `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Post-run file checks via `../../../common/compare_file.pl` against expected files:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `data/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`

**Dependencies**
- Shell harness functions from common scripts.
- `pwck.exp` executable.
- `compare_file.pl` and expected fixture files under `config/` and `data/`.

**Integration role**
- Test runner wrapper connecting fixture mutation + interactive validation + final filesystem-state assertions.
- Ensures cleanup and status logging for suite integration.

**Risks**
- Touches real `/etc/*` paths in test environment; requires strict isolation/chroot/container.
- Trap on `0` (EXIT) is safe only because cleared (`trap '' 0`) after explicit success restore; ordering mistakes could double-restore in future edits.
- Depends on external fixture files not shown here.

**Study notes**
- This test validates both interactive diagnostics and concrete persisted file outcomes, giving stronger coverage than output-only checks.

