# Research: sources/base-system/shadow/tests/usertools/usermod/10_usermod_usage/config/etc/default/useradd

Source group: `group-008051-2b5267aa55cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/10_usermod_usage/config/etc/default/useradd`

### Purpose
This is a test fixture for Shadow’s user tools test suite, providing a synthetic `/etc/default/useradd` file under the `usermod/10_usermod_usage` scenario. It defines baseline defaults that `useradd`-style config parsers may read during the test run.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to expose whether defaults are being consumed or validated.
- `GROUP=10`: default primary group when `-n` behavior applies per comments.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented optional knobs:
- `SKEL` (skeleton files source).
- `CREATE_MAIL_SPOOL` (mail spool creation toggle).

### Dependencies
- Depends on Shadow user-management tooling behavior around `/etc/default/useradd` parsing.
- Depends on the test harness wiring this fixture path into the test runtime (likely via isolated root/config overlay for this case).

### Integration role
- Supplies deterministic defaults for the `10_usermod_usage` test environment.
- Helps validate that usage/test flows do not accidentally depend on host `/etc/default/useradd`.
- May also catch unintended coupling if `usermod` or related code paths read `useradd` defaults unexpectedly.

### Risks / edge cases
- `SHELL=/bin/foobar` is likely nonexistent; if test paths attempt execution rather than config parsing, behavior can fail unexpectedly.
- `EXPIRE=2007-12-02` is long in the past; account-creation logic using this default would create immediately expired accounts.
- `HOME=/tmp` can mask assumptions about per-user home isolation in tests.

### Study notes
- Verify in adjacent test scripts whether this fixture is actively read in `usermod` usage tests or only present as shared config scaffolding.
- Check whether test assertions rely on these exact values versus just file presence.

