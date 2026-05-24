# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/17_chgpasswd_password_MD5/chgpasswd.test

Source group: `group-005701-dceba8bce544`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/17_chgpasswd_password_MD5/chgpasswd.test`

### Purpose
Shell regression test verifying `chgpasswd` supports `--crypt-method MD5` and updates account password hashes correctly without altering unrelated account/group metadata.

### Important symbols and configuration
- `set -e`: fail-fast on any command error.
- `cd $(dirname $0)`: anchors relative paths to test directory.
- `. ../../../common/config.sh` and `. ../../../common/log.sh`: imports shared test harness functions.
- `save_config` / `restore_config`: snapshot and restore system auth files for isolation.
- `change_config`: applies test fixture state before mutation.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on abnormal exit.
- Input payload to `chgpasswd`:
  - `nogroup:test`
  - `lp:test2`
- `chgpasswd --crypt-method MD5`: operation under test.
- `compare_file.pl` checks expected fixtures vs live files:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- Runtime tools: `sh`, `chgpasswd`, Perl (`compare_file.pl`), and likely root privileges.
- Shared harness scripts and fixture files under `../../../common` and local `config/` + `data/`.
- System files `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must be writable/restorable in test env.

### Integration role
Part of `shadow` grouptools test suite for `chgpasswd`, specifically MD5 hashing behavior (`17_*` case). It validates end-to-end file effects against golden fixtures, helping catch regressions in hashing selection and file update logic.

### Risks / fragility
- MD5 support may be disabled by policy/build options on hardened systems, causing environment-dependent failures.
- Test depends on specific accounts (`nogroup`, `lp`) existing in fixture baseline.
- Uses real `/etc/*` paths; unsafe outside controlled sandbox/chroot.
- `trap ... 0` (EXIT) logs FAILURE unless explicitly cleared; script handles this at end, but early nonstandard exits could produce noisy failure logs.

### Study notes
- This is a black-box integration test, not unit-level hash verification.
- Hash correctness is inferred via full-file fixture comparison, not direct regex/assert on hash prefix.
- Good reference for harness pattern: `save_config` + `change_config` + `compare_file.pl` + explicit trap reset (`trap '' 0`).

