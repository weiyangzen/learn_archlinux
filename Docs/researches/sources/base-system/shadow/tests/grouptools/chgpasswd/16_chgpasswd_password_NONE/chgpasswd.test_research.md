# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/16_chgpasswd_password_NONE/chgpasswd.test

Source group: `group-005698-e8d0a4e7f1f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/16_chgpasswd_password_NONE/chgpasswd.test`

### Purpose
Regression test for `chgpasswd -c NONE`, verifying that plaintext input can be processed with the `NONE` crypt method path and that account database files match expected fixtures after updates.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: run relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging/lifecycle functions:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- `trap '...; restore_config' 0`: default EXIT trap marks failure unless explicitly cleared.
- Core test action:
  - `echo 'nogroup:test\nlp:test2' | chgpasswd -c NONE`

### Dependencies
- Test harness shell helpers in `tests/common/`.
- `chgpasswd` binary with `-c` option support.
- `compare_file.pl` utility for fixture-vs-system file checks.
- Writable/controlled test copies of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` managed by harness.

### Integration role
Part of shadow’s grouptools test suite; validates a specific password-processing mode and confirms no unintended drift in related account files. It exercises both command behavior and full file-state consistency against golden data.

### Risks / edge cases
- Uses privileged account DB files; correctness relies on harness isolation (`change_config`/`restore_config`).
- Test input targets `nogroup` and `lp`; failures may occur if fixture assumptions about these entries diverge.
- Only checks exact file equality post-operation; does not isolate per-field semantic changes beyond fixture expectations.

### Study notes
- The failure trap pattern is important: success path must call `restore_config` and `trap '' 0` to avoid false failure logging.
- Expected outputs differ by file source:
  - `config/etc/{passwd,group,shadow}`
  - `data/gshadow`
- Good example of fixture-based integration testing for account-management tools.

