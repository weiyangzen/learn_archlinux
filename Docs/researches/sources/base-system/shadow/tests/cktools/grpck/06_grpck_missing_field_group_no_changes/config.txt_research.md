# Research: sources/base-system/shadow/tests/cktools/grpck/06_grpck_missing_field_group_no_changes/config.txt

Source group: `group-004854-08f98e34115b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (`.../06_grpck_missing_field_group_no_changes/config.txt`)

- **Purpose**: Defines the fixture intent for this test case: a user `foo` exists, and group data for `foo` is intentionally malformed (“with typo in group”).
- **Important symbols/configuration**:
  - `user foo`
  - `group foo with typo in group` (human-readable scenario descriptor, not shell logic)
- **Dependencies**: Consumed indirectly by the shared test framework (`change_config` from common scripts) that materializes `config/etc/*` files used during test execution.
- **Integration role**: Establishes the “missing field in group entry” scenario that `grpck` must detect.
- **Risks**: Meaning depends on how `change_config` interprets this mini-DSL; without that parser, this file alone is ambiguous.
- **Study notes**: Compare with sibling `grpck` cases to infer exact grammar and how “typo in group” maps to malformed `/etc/group` + `/etc/gshadow` lines.

## `grpck.exp` (`.../06_grpck_missing_field_group_no_changes/grpck.exp`)

- **Purpose**: Drives an interactive `grpck` session and asserts behavior when malformed group/gshadow entries are found and user chooses not to delete them.
- **Important symbols/configuration**:
  - `set timeout 2` and `expect_after default { ... FAIL ... }`: fast fail on mismatch/hang.
  - Prompt bootstrap:
    - Runs `/bin/sh`
    - Sets `PS1` to `# ` for root, `$ ` otherwise
    - Expects `# ` (so test assumes root context)
  - Interaction assertions:
    - `grpck` reports `invalid group file entry`
    - Prompts `delete line 'foo:x'? ` -> sends `no`
    - Reports `no matching group file entry in /etc/group`
    - Prompts `delete line 'foo:*::'? ` -> sends `no`
    - Expects `grpck: no changes`
    - Checks shell exit code is `2`
- **Dependencies**:
  - `expect` interpreter
  - `grpck` binary and stable English output strings
  - Shell environment where prompt behavior is predictable
- **Integration role**: Core behavioral verifier for this test case; encodes exact terminal dialogue and expected status.
- **Risks**:
  - Brittle to message wording changes, localization, or prompt differences.
  - Hardcoded root prompt expectation can fail in altered shells/environments.
  - Tight timeout (`2s`) may be flaky on slow CI.
- **Study notes**: Exit code `2` is treated as expected “problems found/no auto-fix” outcome; confirm against `grpck` man/source semantics.

## `grpck.test` (`.../06_grpck_missing_field_group_no_changes/grpck.test`)

- **Purpose**: Test harness that prepares system config fixtures, runs `grpck.exp`, and verifies no database files were modified.
- **Important symbols/configuration**:
  - `set -e`: aborts on first command failure.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config`
    - `trap '... restore_config' 0` for cleanup on any exit
    - `change_config`
    - run `./grpck.exp`
  - Post-checks via `compare_file.pl` for:
    - `/etc/passwd`
    - `/etc/group`
    - `/etc/shadow`
    - `/etc/gshadow`
  - On success: logs success, restores config, clears trap.
- **Dependencies**:
  - Common test framework functions/scripts
  - Perl compare utility
  - Privileged ability to modify and compare `/etc/*` in test environment
- **Integration role**: Ensures the interactive “answer no to fixes” path truly yields **no file changes**, not just expected console output.
- **Risks**:
  - Operates on real `/etc/*` paths, so isolation/containerization is critical.
  - Log message text mentions passwd even though scope is broader (minor clarity issue).
  - Any drift in helper scripts can change fixture semantics.
- **Study notes**: This is a negative-mutation regression test: malformed entries detected, user declines remediation, system DBs must remain byte-identical.

