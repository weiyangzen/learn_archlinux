# Research: sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/config/etc/default/useradd

Source group: `group-007827-5e0955bff34a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults, used in a `shadow` test scenario (`33_useradd_usage_invalid_username`). It provides deterministic `/etc/default/useradd` values so the test can run against known account-creation defaults instead of host system settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`: Default login shell for new users in this fixture.
- `GROUP=10`: Default primary group only when `useradd -n` is used (per comments).
- `HOME=/tmp`: Base home directory path for new users.
- `INACTIVE=12`: Days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: Default account expiration date.
- Commented options:
  - `SKEL=/etc/skel` (skeleton files source)
  - `CREATE_MAIL_SPOOL=yes` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd` behavior in Shadow utilities tests.
- Semantics depend on `useradd` option handling (`-n`, default group creation, expiry/inactive processing).
- Implicitly depends on test harness mounting/redirecting config path to this fixture.

### Integration role
This file anchors environment-level defaults for the test case, ensuring `useradd` reads controlled values from `etc/default/useradd` under the test config tree. It isolates parsing/default-resolution behavior from the runner’s real `/etc/default/useradd`.

### Risks / edge considerations
- `SHELL=/bin/foobar` is likely non-existent; if the test unexpectedly performs shell validation, behavior may vary by build/options.
- `EXPIRE=2007-12-02` is long past; date-sensitive logic can force immediate expiration and may affect assertions if not intentionally covered.
- `HOME=/tmp` and `GROUP=10` may collide with host-like assumptions if isolation is incomplete.
- Comment/documentation mismatch risk: comments mention Debian conventions and `adduser`, but Shadow behavior under test may differ by distro patching.

### Study notes
- In this context, comments are valuable: they encode expected `useradd` semantics the test likely asserts against.
- To understand failures, pair this fixture with the corresponding test script/assertions in the same case directory to see which fields are actually exercised.
- Distinguish “parsing accepted” vs “runtime account state effects” when evaluating this config in invalid-username usage tests.

