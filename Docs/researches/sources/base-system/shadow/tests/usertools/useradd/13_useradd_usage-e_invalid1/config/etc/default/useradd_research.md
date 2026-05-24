# Research: sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/config/etc/default/useradd

Source group: `group-007747-642aeb5c8178`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` default configuration (`/etc/default/useradd`) used by shadow’s `usertools/useradd` test case `13_useradd_usage-e_invalid1`.  
It supplies deterministic defaults so the test can validate behavior when `useradd` is invoked with `-e` and potentially conflicting/invalid surrounding defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Intentionally nonstandard shell path; useful for testing parsing/validation and ensuring `-e` handling is isolated from unrelated defaults.
- `GROUP=10`
  - Default primary group when `-n` is specified (per comments).
- `HOME=/tmp`
  - Default base home directory.
- `INACTIVE=12`
  - Days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`
  - Default account expiration date; explicitly old/past date.
- Optional knobs shown but disabled:
  - `SKEL` (commented)
  - `CREATE_MAIL_SPOOL` (commented)

### Dependencies
- Consumed by `useradd(8)` test execution environment.
- Semantics depend on shadow’s parser for `/etc/default/useradd`.
- Date handling depends on account-expiry logic and accepted date format (`YYYY-MM-DD`).

### Integration role
- Acts as input data under test, not production system policy.
- Works with the surrounding test harness path (`tests/usertools/useradd/.../config/etc/default/useradd`) to emulate system defaults during a specific scenario.

### Risks / edge cases
- `SHELL=/bin/foobar` could fail account creation in contexts that validate shell existence; may intentionally trigger non-happy-path behavior.
- `EXPIRE=2007-12-02` is always historical, which can force immediate-expired account outcomes and make tests sensitive to expected error mode.
- Comment mentions “DHSELL” (likely typo for `DSHELL`/`SHELL` equivalent), indicating docs/comment quality risk but not runtime impact.
- If harness isolation is broken, these aggressive defaults could pollute unrelated tests.

### Study notes
- For this case, verify whether assertions target:
  1. `-e` argument validation/usage errors, and  
  2. precedence between CLI `-e` and `EXPIRE` default.
- Check nearby test scripts to confirm whether invalid shell/path is meant as noise input or an expected failure contributor.

