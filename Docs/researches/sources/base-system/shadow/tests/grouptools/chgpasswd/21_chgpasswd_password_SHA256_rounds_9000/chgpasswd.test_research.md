# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/21_chgpasswd_password_SHA256_rounds_9000/chgpasswd.test

Source group: `group-005713-db74d2bab4d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/21_chgpasswd_password_SHA256_rounds_9000/chgpasswd.test`

### Purpose
Validates that `chgpasswd` can generate SHA-256-hashed group passwords with an explicit rounds count (`9000`), and that resulting account files match expected fixtures.

### Important symbols / configuration
- `set -e`: abort on first failing command.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: test harness utilities.
- `save_config` / `restore_config` / `change_config`: prepare and reset system account-file state.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: fail-safe cleanup + failure logging on abnormal exit.
- Core test command:
  - `echo 'nogroup:test\nlp:test2' | chgpasswd --crypt-method SHA256 -s 9000`
- Verification:
  - `compare_file.pl` against expected `passwd`, `group`, `shadow`, `gshadow`.
  - `grep nogroup /etc/gshadow | grep -q ':\$5\$rounds=9000\$'` checks SHA-256 marker (`$5$`) and rounds metadata.

### Dependencies
- External tools: `chgpasswd`, `grep`, shell, `compare_file.pl`.
- Harness scripts: `common/config.sh`, `common/log.sh`.
- Fixture files: `config/etc/{passwd,group,shadow}`, `data/gshadow`.
- Requires permission/context to manipulate and inspect `/etc/*` test targets (via harness).

### Integration role
Part of Shadow’s grouptools `chgpasswd` regression suite. This case specifically covers crypt-method selection + non-default rounds handling, complementing other algorithm/rounds tests.

### Risks / edge considerations
- Hardcoded expectation of SHA-256 tag format (`$5$rounds=9000$`) may break if output format changes.
- Assumes fixture accounts/groups (`nogroup`, `lp`) exist in prepared config.
- Uses plain `/bin/sh` pipeline checks (no `pipefail`), so only final command in pipeline controls status.
- Depends heavily on harness correctness for isolation and restoration.

### Study notes
- This test is both functional (command succeeds) and state-based (full file diffs + targeted hash-prefix assertion).
- Checking all four files suggests guarding against unintended side effects beyond `gshadow`.
- Trap is intentionally cleared at end (`trap '' 0`) after explicit success logging and restore, preventing false failure logging on normal exit.

