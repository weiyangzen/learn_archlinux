# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/23_chgpasswd_password_SHA512_rounds_900/chgpasswd.test

Source group: `group-005719-4640edc48844`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/23_chgpasswd_password_SHA512_rounds_900/chgpasswd.test`

### Purpose
Regression test for `chgpasswd` hashing behavior when asked to use SHA-512 with too-low rounds (`-s 900`).  
It verifies the tool enforces a minimum of 1000 rounds in generated shadow hashes.

### Important symbols / configuration
- `set -e`: fail-fast on any command error.
- `log_start`, `log_status`: test lifecycle logging from shared helpers.
- `save_config` / `restore_config`: snapshot and rollback system account files.
- `change_config`: switches test environment to controlled fixture state.
- `trap '... restore_config' 0`: ensures cleanup on exit, marks failure unless success path clears trap.
- Core command under test:
  - `chgpasswd --crypt-method SHA512 -s 900`
- Assertion of round floor:
  - `grep nogroup /etc/gshadow | grep -q ':\$6\$rounds=1000\$'`
  - `$6$` denotes SHA-512 crypt format.

### Dependencies
- Shared test libs:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- System utilities:
  - `chgpasswd`, `grep`, POSIX shell.
- Fixture files:
  - `config/etc/passwd`, `config/etc/group`, `config/etc/shadow`, `data/gshadow`.

### Integration role
Part of `shadow` grouptools test suite; validates policy/compliance behavior of password hashing parameters, not just command success.  
Also guards against unintended mutation of unrelated account databases by comparing expected fixture outputs for passwd/group/shadow/gshadow.

### Risks / edge cases
- Test checks `nogroup` hash rounds but changes two accounts (`nogroup`, `lp`); `lp` rounds are not explicitly asserted.
- Grep pattern assumes exact hash prefix layout and location in `/etc/gshadow`; format changes could break test even if behavior is acceptable.
- Requires privileged/system-like environment where `chgpasswd` and `/etc/*` test redirection via `change_config` work correctly.
- Failure trap defaults to `FAILURE` unless success path is reached; fragile if script is modified without preserving trap logic.

### Study notes
- Key behavior under test: requested rounds below policy minimum are clamped upward (900 -> 1000).
- Useful reference for how shadow test harness isolates and restores account DB state.
- Demonstrates combined structural checks (`compare_file.pl`) plus semantic regex check for crypt metadata.

