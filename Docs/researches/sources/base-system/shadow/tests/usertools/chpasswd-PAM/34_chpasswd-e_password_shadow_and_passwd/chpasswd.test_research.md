# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/34_chpasswd-e_password_shadow_and_passwd/chpasswd.test

Source group: `group-007678-86edf80c4c2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/34_chpasswd-e_password_shadow_and_passwd/chpasswd.test`

### Purpose
Validates `chpasswd -e` behavior in the PAM-backed test suite by updating two accounts (`nobody`, `lp`) and asserting resulting account databases match expected fixtures.

### Important Symbols / Configuration
- `set -e`: abort on first failing command.
- `cd $(dirname $0)`: run relative to test directory.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test helpers.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `change_config` / `restore_config`: snapshot, apply test config, then restore system files.
- `trap '...; restore_config' 0`: exit trap to restore config and mark failure unless success path clears trap.
- Core action:
  - `echo 'nobody:test\nlp:test2' | chpasswd -e`

### Dependencies
- External tools: `chpasswd`, POSIX shell, `echo`, Perl runner for `compare_file.pl`.
- Project helpers: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
- Fixtures:
  - `data/passwd`
  - `data/shadow`
  - `config/etc/group`
  - `config/etc/gshadow`
- System targets under test: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Integration Role
This is a targeted regression/integration test within Shadow’s `usertools/chpasswd-PAM` matrix. It checks that password updates via `-e` produce exact expected file state, while confirming unrelated group files remain unchanged.

### Risks / Fragility
- Mutates `/etc/*`; requires reliable teardown (`restore_config`) and suitable isolation.
- `trap ... 0` handles shell exit but not explicit signal-specific traps (`INT`, `TERM`) unless handled elsewhere.
- Behavior may be environment-sensitive if helper scripts do not fully normalize PAM/account state.
- Uses relative-path fixtures and helpers; directory structure changes can break test execution.

### Study Notes
- Read `common/config.sh` to confirm how `/etc/*` is sandboxed/backed up.
- Inspect `data/shadow` to see what exact `-e` expectation is (literal pre-encrypted field handling).
- Confirm `compare_file.pl` strictness (byte-for-byte vs normalized comparison) to understand failure modes.

