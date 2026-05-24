# Research: sources/base-system/shadow/tests/usertools/chpasswd/01_chpasswd_invalid_user/chpasswd.test

Source group: `group-007682-a4b2a639faaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd/01_chpasswd_invalid_user/chpasswd.test`

### Purpose
Negative test for `chpasswd`: verifies behavior when at least one username in batch input does not exist (`foooo`). It expects command failure, validates exit status and stderr text, and confirms no account database files were modified.

### Important symbols / configuration
- `set -e`: script aborts on unhandled non-zero status.
- `cd $(dirname $0)`: runs relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup-on-exit unless success path clears trap.
- Input under test:
  - `nobody:test`
  - `lp:test2`
  - `foooo:test3` (invalid user trigger)

### Dependencies
- External command: `chpasswd`
- Test fixtures/tools:
  - expected stderr: `data/chpasswd.err`
  - temp output: `tmp/chpasswd.err`
  - file integrity checker: `../../../common/compare_file.pl`
- System files compared post-run:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - against `config/etc/*` snapshots

### Integration role
Part of Shadow’s `usertools/chpasswd` test suite, specifically case `01_chpasswd_invalid_user`. It validates transactional/error semantics: batch update must fail on invalid user and preserve account DB consistency.

### Risks / edge cases
- Strict stderr diff (`diff -au`) makes test sensitive to wording/format/localization changes.
- Assumes expected exit code is exactly `1`; implementation changes to error code mapping could break test.
- Relies on harness isolation (`change_config`) to safely compare `/etc/*`; misconfigured harness could make this invasive.

### Study notes
- Pattern used for capturing expected failure under `set -e`:
  - `cmd && exit 1 || { status=$?; }`
- Success criteria combine:
  1. command fails,
  2. exit code matches expectation,
  3. stderr matches fixture,
  4. no persistent file mutation.
- Cleanup discipline is explicit: success path logs success, restores config, disables exit trap.

