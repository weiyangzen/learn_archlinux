# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/chpasswd.test

Source group: `group-007562-2766f32c4ccb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/chpasswd.test`

**Purpose**
- End-to-end shell test validating that `chpasswd` (PAM path) can update passwords for multiple users in one input stream.
- Confirms only expected account database state changes occur after updating `nobody` and `lp`.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `. ../../../common/config.sh` and `. ../../../common/log.sh`: imports shared test helpers.
- `save_config` / `restore_config`: snapshot and revert system account files around the test.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default-exit failure cleanup/logging until explicitly cleared.
- `change_config`: applies test fixture config before running `chpasswd`.
- `echo 'nobody:test\nlp:test2' | chpasswd`: core action under test.
- `compare_file.pl` checks:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Runtime tools: `sh`, `chpasswd`, Perl (`compare_file.pl`), and whatever `config.sh`/`log.sh` require.
- Test fixtures: `config/etc/*` and `data/shadow`.
- System files under `/etc` must be writable/readable in the test environment.

**Integration role**
- Part of the Shadow test suite under `tests/usertools/chpasswd-PAM`.
- Verifies multi-user password update behavior and guards against unintended mutations in passwd/group/gshadow while ensuring shadow changes match expected fixture.
- Uses shared harness conventions (`log_start`, `log_status`, config save/restore), so it fits suite-wide reporting and cleanup behavior.

**Risks**
- Test is environment-sensitive: expects users `nobody` and `lp` and specific baseline file contents.
- Operates on real `/etc/*` paths; incorrect isolation could affect host state if harness safeguards fail.
- `trap ... 0` marks failure on any exit unless cleared; any early path that forgets success handling would report failure.

**Study notes**
- The intended invariant appears to be: only `/etc/shadow` content changes in a controlled way; other account DB files remain fixture-identical.
- Good example of fixture-driven system test design: setup, perform command, file-level assertions, guaranteed restoration.

