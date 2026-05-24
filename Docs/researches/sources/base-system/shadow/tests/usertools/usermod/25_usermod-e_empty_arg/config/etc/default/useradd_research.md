# Research: sources/base-system/shadow/tests/usertools/usermod/25_usermod-e_empty_arg/config/etc/default/useradd

Source group: `group-008112-b6e2af198245`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/25_usermod-e_empty_arg/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults used in the `usermod` test case `25_usermod-e_empty_arg`.  
It provides deterministic `/etc/default/useradd` values so behavior around account expiry handling can be validated against known defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell value to make default-shell usage obvious in tests.
- `GROUP=10`: explicit default group ID when `-n` behavior is involved.
- `HOME=/tmp`: overrides default base home directory.
- `INACTIVE=12`: default inactive-days-after-password-expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date (key for `-e`/expiry-related testing).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by Shadow tools that consume `/etc/default/useradd` (primarily `useradd`; indirectly relevant when tests involve user attribute defaults).
- Depends on test harness placing this file at the expected path inside the test environment.

### Integration role
- Acts as controlled input config in the test sandbox for `usermod` scenario `-e` empty argument.
- Helps verify whether expiry/default logic is correctly applied, ignored, or validated when `-e` is empty.

### Risks / edge cases
- Hardcoded historical date (`2007-12-02`) may trigger different outcomes depending on code path (defaulting vs explicit override checks).
- Nonexistent shell path (`/bin/foobar`) can expose unintended validation or side effects if shell defaults are touched.
- If test unexpectedly reads host/global config instead of this fixture, results become non-deterministic.

### Study notes
- Compare this fixture with sibling test configs to see which fields are intentionally varied per case.
- Trace where `/etc/default/useradd` is read in Shadow source to confirm whether `usermod -e ""` should consult `EXPIRE` at all.
- Focus review on precedence rules: CLI `-e` argument vs config default vs existing account value.

