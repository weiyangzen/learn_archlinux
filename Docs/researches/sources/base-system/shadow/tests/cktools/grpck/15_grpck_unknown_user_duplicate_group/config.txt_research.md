# Research: sources/base-system/shadow/tests/cktools/grpck/15_grpck_unknown_user_duplicate_group/config.txt

Source group: `group-004879-13e0729020ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/15_grpck_unknown_user_duplicate_group/config.txt`

- **Purpose**
  - Declares the test fixture inputs used by the surrounding `grpck` test case.
  - Sets up a user (`user foo`) plus a deliberately problematic group-related line (`group foo with typo in group`) to drive validation/fix behavior.

- **Important symbols / configuration**
  - `user foo`
  - `group foo with typo in group` (intentionally malformed/typo-oriented scenario).

- **Dependencies**
  - Consumed indirectly by shared test harness helpers (`change_config` in common scripts) rather than executed directly.

- **Integration role**
  - Provides the scenario data for case `15_grpck_unknown_user_duplicate_group`, which is then exercised by `grpck.exp` and validated in `grpck.test`.

- **Risks**
  - Semantics of the `group ...` line are parser-dependent and opaque from this file alone; accidental format drift could silently change what condition is being tested.

- **Study notes**
  - Confirm in common fixture-loading code how this DSL maps to concrete `/etc/*` files to fully understand the generated invalid state.

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/15_grpck_unknown_user_duplicate_group/grpck.exp`

- **Purpose**
  - Automates an interactive `grpck` session with `expect`, asserting prompt text, corrective actions, and exit status.

- **Important symbols / configuration**
  - `set timeout 2`: short interaction timeout.
  - `expect_after default { ... FAIL ... }`: any unexpected interaction fails hard.
  - Shell prompt setup: forces prompt to `# ` for root / `$ ` for non-root, then explicitly `expect "# "`.
  - Expects repeated error:
    - `group foo: no user foo2`
    - `delete member 'foo2'? `
  - Sends `yes` twice, then expects:
    - `grpck: the files have been updated`
  - Checks `echo $?` equals `2`.

- **Dependencies**
  - Runtime dependency on `expect`, `/bin/sh`, `id`, and `grpck`.
  - Depends on fixture state prepared before invocation (from `grpck.test` + common config scripts).

- **Integration role**
  - This is the behavioral core of the test: verifies that `grpck` detects unknown member references (duplicate occurrence), offers interactive deletion, updates files, and returns the expected nonzero status (`2`).

- **Risks**
  - Highly brittle to message wording, prompt formatting, locale differences, and timing.
  - Implicit root requirement (`expect "# "`) means non-root execution will fail even before functional assertions.

- **Study notes**
  - Exit code `2` is significant: “updated files due to detected problems,” not clean success (`0`).

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/15_grpck_unknown_user_duplicate_group/grpck.test`

- **Purpose**
  - End-to-end shell test wrapper: prepares config, runs `grpck.exp`, and verifies resulting system database files against expected fixtures.

- **Important symbols / configuration**
  - `set -e`: immediate stop on command errors.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle functions:
    - `save_config`
    - `change_config`
    - `restore_config`
  - Failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Post-run file checks via `compare_file.pl`:
    - `config/etc/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`

- **Dependencies**
  - Shared test infrastructure (`config.sh`, `log.sh`, `compare_file.pl`).
  - Requires writable test environment for `/etc/*` substitutions (through harness mechanism).

- **Integration role**
  - Orchestrates the case and enforces regression boundaries:
    - `group` is expected to change to `data/group`.
    - `passwd`, `shadow`, `gshadow` are expected to remain unchanged.

- **Risks**
  - Direct reliance on system-file-like paths makes harness isolation critical; misconfigured environment could affect host state.
  - Tight coupling to expected fixture snapshots can make legitimate upstream behavior/message changes appear as failures.

- **Study notes**
  - This file clarifies scope of intended mutation: only `/etc/group` should be altered by the tested `grpck` interaction.

