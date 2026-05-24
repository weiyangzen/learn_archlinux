# Research: sources/base-system/shadow/tests/log/lastlog/13_lastlog-u_range_invalid2/lastlog.test

Source group: `group-006556-6639004b1e7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/lastlog/13_lastlog-u_range_invalid2/config.txt`

### Purpose
Defines test preconditions for this case: a user `foo` must exist with UID `1000`.

### Important symbols / configuration
- `user foo exists, UID 1000`
  - This is the key fixture requirement consumed by the test harness/setup logic.

### Dependencies
- Depends on harness logic that reads `config.txt` and ensures account state before running `lastlog.test`.
- Implicit dependency on system user-management state matching this declaration.

### Integration role
- Provides deterministic identity input for `lastlog -u foo-` (invalid range syntax using a username prefix).
- Anchors the negative test to a known user entry so failures are about range parsing, not missing-user errors.

### Risks
- If harness doesn’t correctly enforce this fixture, test may fail for the wrong reason.
- UID/user mismatch across environments can produce misleading diagnostics.

### Study notes
- This file is intentionally minimal: it declares only the fixture needed for the invalid range path.



## `sources/base-system/shadow/tests/log/lastlog/13_lastlog-u_range_invalid2/lastlog.test`

### Purpose
Negative test verifying `lastlog -u foo-` is rejected as an invalid range and returns exit status `1` with the expected usage/error output.

### Important symbols / configuration
- `set -e`: aborts on unexpected command failures.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test harness utilities.
- `log_start`, `log_status`: structured test logging.
- `save_config` / `restore_config` / `change_config`: test environment mutation and cleanup.
- `trap '...FAILURE...restore_config' 0`: ensures cleanup + failure log on premature exit.
- `> /var/log/lastlog`: creates/truncates test file explicitly.
- Core assertion flow:
  - Run `lastlog -u foo- 2>tmp/lastlog.err` and expect failure.
  - Capture `$status` and assert `test "$status" = "1"`.
  - `diff -au data/lastlog.err tmp/lastlog.err` validates exact stderr text.

### Dependencies
- External binary: `lastlog`.
- Writable `/var/log/lastlog`.
- Harness scripts under `tests/common/`.
- Expected output fixture: `data/lastlog.err`.
- Standard tools: `diff`, `cat`, `rm`, shell builtins.

### Integration role
- Part of shadow’s regression suite for `lastlog` argument validation.
- Confirms parser behavior for malformed `-u` range syntax (trailing dash after username).
- Guards CLI contract: specific non-zero status and stable usage/error messaging.

### Risks
- Test mutates real `/var/log/lastlog` and explicitly notes it “will not be restored”; can leak state across tests/system.
- Exact-message diff is brittle to wording/locale changes.
- Requires permissions to truncate `/var/log/lastlog`; may fail in restricted environments.
- `set -e` plus compound command patterns can be fragile if modified carelessly.

### Study notes
- This is a strict black-box CLI test: status code + stderr fixture must both match.
- The trap is neutralized at end (`trap '' 0`) only after explicit success path and restore.

