# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/chgpasswd.test

Source group: `group-005695-fa354e2063ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/chgpasswd.test`

### Purpose
Validates that `chgpasswd -e` correctly accepts already-encrypted password input and updates account credential stores without unintended changes to passwd/group metadata.

### Important Symbols / Configuration
- `set -e`: aborts on first command failure.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test harness helpers.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `restore_config`: snapshot and restore system auth files around test run.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: fail-safe cleanup on script exit.
- `change_config`: prepares test fixture state before mutation.
- Core action:
  - `echo 'nogroup:test\nlp:test2' | chgpasswd -e`
- Validation checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- Runtime tools: `chgpasswd`, POSIX `sh`.
- Test harness scripts: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
- Fixture files:
  - `config/etc/passwd`
  - `config/etc/group`
  - `config/etc/shadow`
  - `data/gshadow`
- Requires permission/context to modify and read `/etc/*shadow*` and related account files (typically privileged test environment).

### Integration Role
Part of shadow suite grouptools/chgpasswd coverage; specifically exercises encrypted-password mode (`-e`) and verifies resulting system files match expected golden fixtures. It complements other chgpasswd tests by covering a distinct input mode.

### Risks / Fragility
- Test semantics depend on fixture setup in `change_config`; without seeing fixtures, exact expected hash behavior is opaque.
- Uses identifiers like `nogroup`/`lp`; portability depends on controlled fixture environment, not host defaults.
- Direct interaction with `/etc/*` is high-impact if isolation/restore fails.
- `trap ... 0` (EXIT) cleanup is robust, but interruptions outside normal shell handling could still leave state dirty.

### Study Notes
- This script appears to assert full-file equality, not just target entries, so it also checks for absence of collateral edits.
- Despite message text saying “password encrypted,” input literals (`test`, `test2`) imply encryption expectations are defined by prepared fixture/user state and `-e` interpretation in this harness; confirm by inspecting `config/etc/shadow` fixture content.

