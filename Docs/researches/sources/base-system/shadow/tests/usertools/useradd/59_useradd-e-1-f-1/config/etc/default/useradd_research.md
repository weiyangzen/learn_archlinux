# Research: sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/config/etc/default/useradd

Source group: `group-007931-c88f56a9fe43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` default configuration in Shadow’s test suite.
- Sets controlled defaults to validate behavior of `useradd` options (notably expiry/inactive handling in this scenario).

**Important Symbols / Configuration**
- `SHELL=/bin/foobar`: forces a nonstandard default shell to verify config-driven shell assignment.
- `GROUP=10`: default group ID used when `-n` is specified.
- `HOME=/tmp`: default parent home directory for new accounts.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd` from `/etc/default/useradd` path semantics.
- Interacts with CLI flags (`-e`, `-f`, `-n`, `-g`) where command-line values may override defaults.
- Depends on surrounding test harness to mount/provide this file as target config.

**Integration Role**
- Provides deterministic baseline inputs for test case `59_useradd-e-1-f-1`.
- Likely used to assert precedence and parsing: defaults vs explicit `useradd` arguments.
- Helps validate date/aging logic and default-account metadata creation.

**Risks / Edge Cases**
- Hard-coded expired date (`2007-12-02`) can intentionally force immediately expired accounts; good for tests but risky if reused outside harness.
- Nonexistent shell path (`/bin/foobar`) may trigger failure paths depending on validation mode.
- `GROUP=10` assumes group ID meaning in test environment; host-dependent if not isolated.
- `HOME=/tmp` may collide with cleanup expectations or permission assumptions.

**Study Notes**
- In Shadow tests, treat this as scenario-specific fixture, not production guidance.
- Key learning target: how `useradd` merges defaults file values with per-invocation options.
- Compare with companion test assets in the same directory to understand precedence matrix across `-e` and `-f` variants.

