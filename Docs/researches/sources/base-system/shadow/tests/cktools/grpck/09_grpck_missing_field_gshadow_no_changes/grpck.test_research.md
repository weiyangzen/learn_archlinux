# Research: sources/base-system/shadow/tests/cktools/grpck/09_grpck_missing_field_gshadow_no_changes/grpck.test

Source group: `group-004862-64e1e7d036ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/grpck/09_grpck_missing_field_gshadow_no_changes/config.txt`

- **Purpose**
  - Declares the fixture scenario: user `foo` exists, and group `foo` has a typo/malformed entry in `gshadow`.
  - Drives a negative-path consistency test for `grpck` where data issues are detected but not auto-fixed.

- **Important symbols / configuration**
  - `user foo`
  - `group foo with typo in gshadow` (human-readable scenario marker, likely interpreted by test harness setup scripts rather than `grpck` directly).

- **Dependencies**
  - Depends on shared test framework logic (`change_config` and related helpers) to materialize this high-level config into `/etc/{passwd,group,shadow,gshadow}` test state.

- **Integration role**
  - Input fixture definition consumed before running the expect script; establishes the exact mismatch that `grpck` should report.

- **Risks**
  - Ambiguity in phrase “with typo in gshadow” could hide exact malformed line details unless generated files are inspected.
  - If harness parsing rules change, this shorthand config could stop mapping to intended system-file state.

- **Study notes**
  - Cross-check generated `config/etc/gshadow` to see the exact malformed entry and why it triggers both “missing group entry” and “invalid shadow group file entry” prompts.

---

## `sources/base-system/shadow/tests/cktools/grpck/09_grpck_missing_field_gshadow_no_changes/grpck.exp`

- **Purpose**
  - Automates interactive `grpck` session and verifies “detect issues, decline fixes, exit with no changes” behavior.

- **Important symbols / configuration**
  - `set timeout 2`: short interaction timeout.
  - `expect_after default { ... FAIL ... }`: global failure handler.
  - Prompt bootstrap: sets shell prompt to `# ` for deterministic `expect`.
  - Checks for exact diagnostics/prompts:
    - `no matching group file entry in /etc/gshadow`
    - `add group 'foo' in /etc/gshadow?` → sends `no`
    - `invalid shadow group file entry`
    - `delete line 'foo:*:'?` → sends `no`
    - `grpck: no changes`
  - Verifies exit status `2`.

- **Dependencies**
  - `expect` runtime.
  - `/bin/sh`, `id`, `grpck`.
  - Requires preloaded bad config from test harness.

- **Integration role**
  - Core behavioral assertion layer for this case; validates interactive control flow and return code semantics when user refuses remediation.

- **Risks**
  - Brittle string matching: any upstream wording/localization change breaks test.
  - Tight timeout (`2s`) may cause flakiness on slow CI.
  - Assumes root prompt `# ` is available after spawn setup.

- **Study notes**
  - Exit code `2` is significant here: indicates detected integrity problems while no modifications were applied.

---

## `sources/base-system/shadow/tests/cktools/grpck/09_grpck_missing_field_gshadow_no_changes/grpck.test`

- **Purpose**
  - Orchestrates full test lifecycle: setup, run expect scenario, verify no database file changes, cleanup/logging.

- **Important symbols / configuration**
  - `set -e`: fail fast on command errors.
  - Sources shared libs:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle functions:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0` to restore on any exit path.
  - Post-run immutability checks via `compare_file.pl` for:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

- **Dependencies**
  - Shared test harness shell libs and Perl comparator script.
  - `grpck.exp` executable.
  - System files under `/etc` (test environment must isolate/virtualize appropriately).

- **Integration role**
  - High-level regression test ensuring `grpck` prompts correctly and does not mutate system account databases when operator answers “no”.

- **Risks**
  - Runs against real `/etc` paths; unsafe without sandbox/chroot/container isolation.
  - `set -e` plus trap is good for safety, but hidden failures in sourced helpers can still complicate diagnosis.

- **Study notes**
  - Strongly verifies “no changes” contract by byte-level file comparisons, not just `grpck` output text.

