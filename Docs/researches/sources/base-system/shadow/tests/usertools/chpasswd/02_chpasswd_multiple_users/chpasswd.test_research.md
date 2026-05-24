# Research: sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/chpasswd.test

Source group: `group-007685-33536ad1be00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd/02_chpasswd_multiple_users/chpasswd.test`

### Purpose
Regression/integration test verifying `chpasswd` can process **multiple user:password pairs** from stdin in one invocation and correctly update account password data without unintended changes to other account databases.

### Important Symbols / Configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: run relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
- Logging:
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Test action:
  - `echo 'nobody:test\nlp:test2' | chpasswd`
- Verification:
  - `compare_file.pl` checks expected fixtures against live files:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `data/shadow`
    - `/etc/gshadow` vs `config/etc/gshadow`

### Dependencies
- Runtime tools: `sh`, `chpasswd`, `echo`, `trap`.
- Test harness scripts/functions in `common/`.
- Perl comparator script: `../../../common/compare_file.pl`.
- Fixture files under local `config/` and `data/`.
- Environment where writes to `/etc/*` are redirected/sandboxed by harness (`change_config`), otherwise this would be host-destructive.

### Integration Role
Part of Shadow’s usertools test suite; specifically exercises `chpasswd` batch input behavior and file mutation correctness. It validates that only password-related state (`/etc/shadow`) changes as expected while `passwd/group/gshadow` remain aligned with fixture expectations.

### Risks / Fragility
- Highly environment-sensitive if harness isolation fails.
- Assumes users `nobody` and `lp` exist in the prepared fixture state.
- Uses plaintext test passwords; fine for fixtures but sensitive outside test sandbox.
- Whole-file comparisons can break on benign format/order changes unrelated to behavior.

### Study Notes
- Good example of harnessed system-file testing with cleanup guarantees (`trap` + restore).
- Verifies both positive action and non-regression on adjacent auth files.
- The explicit success path (`log_status ... "SUCCESS"` + clearing trap) shows canonical pattern for these shell tests.

