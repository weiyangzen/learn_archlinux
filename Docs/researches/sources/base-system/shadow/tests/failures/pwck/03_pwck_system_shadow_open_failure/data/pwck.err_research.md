# Research: sources/base-system/shadow/tests/failures/pwck/03_pwck_system_shadow_open_failure/data/pwck.err

Source group: `group-005416-69b974d34efc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwck/03_pwck_system_shadow_open_failure/data/pwck.err`

### Purpose
Expected stderr fixture for a failure-path test: `pwck` cannot open `/etc/shadow` (errno `2`, likely “No such file or directory”). It validates that the tool emits the correct diagnostic output when shadow file access fails.

### Important symbols / configuration
- Literal lines under test:
  - `open FAILURE /etc/shadow 2 ...`
  - `pwck: cannot open /etc/shadow`
- Hardcoded target path: `/etc/shadow`
- Error code shown: `2` (platform `ENOENT` convention)

### Dependencies
- Depends on `pwck` error-message behavior and formatting.
- Depends on test harness comparing actual stderr to this fixture (likely exact or near-exact match).
- Depends on environment setup that forces `/etc/shadow` open failure.

### Integration role
- Part of `shadow` failure regression tests (`pwck` suite).
- Ensures user-facing diagnostics remain stable for this specific system-file open failure path.
- Helps catch regressions in error handling or message text changes.

### Risks
- Fragile to wording/format changes in `pwck` output.
- Possible locale sensitivity if tests are not forced to `C` locale.
- Errno semantics may vary in unusual environments if failure cause changes (e.g., permission vs missing file).

### Study notes
- Confirm whether fixture matching is exact byte-for-byte or pattern-based.
- Check neighboring test cases (`01`, `02`, etc.) to map full failure taxonomy.
- Verify locale/charset controls in harness to avoid false negatives.

