# Research: sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/chpasswd.test

Source group: `group-007694-3a177032de22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd/05_chpasswd_error_no_password/chpasswd.test`

**Purpose**
- Negative test for `chpasswd`: verifies failure behavior when one input line lacks a password (`lp` without `:password`).
- Ensures `chpasswd` returns exit status `1`, emits the expected error output, and does not modify account databases.

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failure.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Test lifecycle functions/macros:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Replaced with `trap '' 0` at successful end.
- Golden error file comparison:
  - `diff -au data/chpasswd.err tmp/chpasswd.err`

**Dependencies**
- Runtime tools: `chpasswd`, `diff`, `cat`, `test`, shell builtins.
- Project utilities: `../../../common/compare_file.pl`.
- Fixture files:
  - `data/chpasswd.err`
  - `config/etc/{passwd,group,shadow,gshadow}`

**Integration role**
- Part of shadow’s usertools test suite validating input parsing/error handling for `chpasswd`.
- Guards against regressions where malformed multi-line input might partially apply changes.
- Verifies full system-file integrity after failure by comparing live `/etc/*` files with saved configs.

**Risks / edge considerations**
- Directly touches `/etc/*`; correctness depends on `save_config/restore_config` isolation.
- Exact stderr matching is strict (`diff` against fixture), so message text/localization changes can break test.
- Uses captured status from an `&& ... || { status=$?; }` pattern under `set -e`; behavior is intentional but shell-flow-sensitive.

**Study notes**
- Core malformed input case:
  - `nobody:test`
  - `lp` (missing password field)
- Success criteria:
  1. `chpasswd` fails (non-zero, specifically `1`).
  2. stderr equals fixture.
  3. No changes in passwd/group/shadow/gshadow files.
- Good example of transactional-failure testing with cleanup trap discipline.

