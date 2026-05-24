# Research: sources/base-system/shadow/tests/passwd/03_passwd_-S_root_empty_password/passwd.test

Source group: `group-006841-55f2eddcae71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/03_passwd_-S_root_empty_password/passwd.test`

**Purpose**
- Regression/integration test for `passwd -S foo` behavior in a root-context scenario with an empty-password setup.
- Verifies that account-status reporting output matches expected golden output and that no account database files are modified.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `log_start`, `log_status`: lifecycle logging from `../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: test fixture setup/teardown from `../../common/config.sh`.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup + failure log on any non-clean exit.
- Expected output file: `data/passwd.out`.
- Runtime output file: `tmp/passwd.out`.

**Dependencies**
- Shell helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- System command under test: `passwd` (specifically `passwd -S foo`).
- Test fixtures under `config/etc/*` and writable `/etc/*` in the test environment.

**Integration role**
- Part of the `shadow` passwd test suite; validates command output correctness and side-effect safety.
- Uses fixture mutation (`change_config`) and post-check file comparisons to guarantee read-only behavior for this command path.

**Risks / fragility**
- Hard dependency on exact output text formatting (`diff -au`), so locale/version differences can cause false failures.
- Assumes user `foo` exists in fixture state prepared by `change_config`; missing fixture consistency breaks test semantics.
- Writes/reads from `/etc/*` imply privileged or isolated test environment requirements.

**Study notes**
- The test pattern is: setup snapshot → run command → assert output → assert no file mutations → explicit success cleanup.
- Good reference for other read-only command tests in this suite: it combines output golden-file checking with invariant checks on `passwd/group/shadow/gshadow`.

