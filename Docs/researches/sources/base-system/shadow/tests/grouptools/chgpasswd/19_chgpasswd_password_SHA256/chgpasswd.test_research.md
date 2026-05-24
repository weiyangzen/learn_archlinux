# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/19_chgpasswd_password_SHA256/chgpasswd.test

Source group: `group-005707-6269545f16d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/chgpasswd/19_chgpasswd_password_SHA256/chgpasswd.test`

### Purpose
Validates that `chgpasswd` can update user passwords using `--crypt-method SHA256` without altering unrelated account databases. It is a regression-style integration test around system account files.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `log_start`, `log_status` from `../../../common/log.sh`: standardized test lifecycle logging.
- `save_config`, `change_config`, `restore_config` from `../../../common/config.sh`: snapshot/apply/revert test fixture state for `/etc/{passwd,group,shadow,gshadow}`.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default exit handler marks failure and restores config unless explicitly cleared.
- Test payload:
  - `nogroup:test`
  - `lp:test2`
  piped into `chgpasswd --crypt-method SHA256`.

### Dependencies
- Shell environment with `sh`.
- Project test helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- System tool under test: `chgpasswd`.
- Expected fixture files:
  - `config/etc/passwd`
  - `config/etc/group`
  - `config/etc/shadow`
  - `data/gshadow`

### Integration role
Part of `shadow` grouptools/chgpasswd tests; confirms SHA256 crypt-method behavior and file-level side effects. It asserts:
- `/etc/passwd` unchanged vs fixture
- `/etc/group` unchanged vs fixture
- `/etc/shadow` matches expected post-change output
- `/etc/gshadow` unchanged vs fixture  
This anchors confidence that password hashing changes are constrained to shadow data only.

### Risks / edge cases
- Uses real `/etc/*` paths, so correctness relies on `change_config` isolation/mocking; misconfiguration could touch host state.
- Only verifies one crypt method (`SHA256`) and two accounts; does not cover invalid users, empty passwords, lock states, or hash-format details beyond whole-file match.
- `trap ... 0` semantics depend on shell behavior; script explicitly clears trap on success (`trap '' 0`) to avoid false failure logging.

### Study notes
- The test’s strongest assertion is fixture-based whole-file comparison, not inline hash parsing.
- Success path is explicit: set success status, restore config, then disable failure trap.
- Good reference for how this suite structures reversible system-file tests around potentially dangerous account-management commands.

