# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/chpasswd.test

Source group: `group-007610-9827a60ee3cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/chpasswd.test`

**Purpose**
- End-to-end regression test verifying `chpasswd --crypt-method MD5` updates user passwords (`nobody`, `lp`) and only expected account DB files change.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- `cd $(dirname $0)`: anchors relative paths to test directory.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test harness functions.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `restore_config`: snapshot and rollback system account files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: failure-safe cleanup on shell exit.
- `change_config`: prepares fixture state before running test.
- `echo 'nobody:test ...' | chpasswd --crypt-method MD5`: action under test.
- `../../../common/compare_file.pl ...`: exact file-content checks for:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `data/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`

**Dependencies**
- `chpasswd` from shadow tools, with MD5 crypt support in PAM/libcrypt stack.
- Perl script `compare_file.pl`.
- Shared shell helpers in `tests/common/`.
- Write access to `/etc/{passwd,group,shadow,gshadow}` (typically privileged test environment).

**Integration role**
- Belongs to the `chpasswd-PAM` test suite; validates legacy crypt-method behavior and file integrity boundaries (password DB should change as expected, unrelated DBs stay fixture-consistent).

**Risks / fragility**
- MD5 password hashing can be disabled by policy/FIPS/hardening, causing environment-specific failures.
- System-level file mutation means this must run in isolated test environments.
- Exit trap is disabled (`trap '' 0`) only on success path; correct but sensitive to control-flow edits.

**Study notes**
- This test is intentionally black-box: it does not inspect command output, only final filesystem state.
- The presence of a fixed expected `data/shadow` indicates deterministic expected hash output for this fixture path (or compare helper handles matching rules).

