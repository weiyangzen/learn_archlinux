# Research: sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/data/useradd.err

Source group: `group-007956-ed53e36fa1fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/data/useradd.err`

- **Purpose**: Golden stderr fixture for a `useradd` test case where `/etc/group` cannot be locked because a stale lock file exists.
- **Important symbols/configuration**:
  - `useradd` (emitter of diagnostics)
  - `/etc/group.lock` (lock file detected as existing “without a PID”)
  - `/etc/group` (target file that lock attempt fails on)
  - Exact error text is likely assertion-critical in this test.
- **Dependencies**:
  - Shadow `useradd` lock-handling path for group database updates.
  - Test harness that captures and compares stderr output.
  - Environment/locale expectations (messages appear in English).
- **Integration role**:
  - Acts as expected output data for `65_useradd_locked_group`, validating behavior under stale/invalid lock-file conditions.
- **Risks**:
  - Brittle to wording changes in diagnostics.
  - Locale-sensitive if tests run outside `C`/English locale.
  - Path assumptions (`/etc/group*`) may limit portability in mocked/chrooted setups if not normalized by harness.
- **Study notes**:
  - Useful for tracing lock recovery behavior: stale lock file without PID should produce a specific warning followed by hard failure.
  - Cross-check with the matching test driver and expected exit code to confirm full behavior contract (message + failure status).

