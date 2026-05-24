# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/24_chgpasswd_password_SHA512_rounds_9000/chgpasswd.test

Source group: `group-005722-2e3c5f0c3ce1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/chgpasswd/24_chgpasswd_password_SHA512_rounds_9000/chgpasswd.test`

### Purpose
Integration-style shell test that verifies `chgpasswd` can:
- generate SHA-512 password hashes (`--crypt-method SHA512`)
- honor explicit hash rounds (`-s 9000`)

It updates passwords for `nogroup` and `lp`, then validates resulting account database files.

### Important symbols / configuration
- `set -e`: aborts on first failing command.
- `cd $(dirname $0)`: runs relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core operation:
  - `echo 'nogroup:test\nlp:test2' | chgpasswd --crypt-method SHA512 -s 9000`
- Validation checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - `grep nogroup /etc/gshadow | grep -q ':\$6\$rounds=9000\$'` (`$6$` = SHA-512 marker)

### Dependencies
- Runtime tools: `chgpasswd`, `grep`, POSIX shell.
- Test infra scripts: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
- Fixture files:
  - `config/etc/passwd`
  - `config/etc/group`
  - `config/etc/shadow`
  - `data/gshadow`
- Requires writable, test-isolated `/etc/*` via the harness (`change_config`).

### Integration role
Part of shadow suite’s `grouptools/chgpasswd` coverage.  
This case specifically protects behavior around crypt-method + rounds handling, and confirms no unintended changes to unrelated account DB files.

### Risks / fragility
- Assumes `nogroup`/`lp` entries exist in test fixtures and system view.
- Relies on exact file equality via fixtures; brittle if fixture format/order changes.
- Round-check is anchored to `nogroup` line in `/etc/gshadow`; if storage location/format changes, test may fail despite valid hashing elsewhere.
- Uses trap on `0` (EXIT) and then clears it at end; correct but easy to break if flow changes.

### Study notes
- The test’s key assertion is the SHA-512 prefix with rounds: `:$6$rounds=9000$`.
- Good example of shadow tests combining whole-file golden comparisons plus targeted semantic grep checks.
- Investigate `change_config` implementation to understand how `/etc/*` redirection/isolation is achieved in this harness.

