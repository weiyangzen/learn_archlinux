# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/config/etc/default/useradd

Source group: `group-005673-82e2e608cda6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used inside Shadow’s `chgpasswd` usage test environment.
- Provides explicit non-default values so tests can detect whether tools read/ignore useradd defaults correctly.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; good sentinel for config-read behavior.
- `GROUP=10`: default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical value).
- Commented options:
  - `SKEL` (skeleton dir source for home init files)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)` (and possibly test wrappers invoking account creation).
- Depends on Shadow tools parsing `/etc/default/useradd` semantics.
- Test harness must mount/use this file as active config path in the test root.

**Integration role**
- Sits in test config tree for `grouptools/chgpasswd/06_chgpasswd_usage`.
- Likely supports cross-tool interaction checks where password/group operations run in an environment with deterministic account defaults.

**Risks / fragility**
- `SHELL=/bin/foobar` may fail account creation if a code path validates shell existence.
- `EXPIRE=2007-12-02` is always in the past now; can trigger immediate-expiry behavior if the value is applied.
- Hardcoded `GROUP=10` and `HOME=/tmp` can cause environment-specific assumptions if tests are not fully isolated.

**Study notes**
- Verify in nearby test scripts whether `useradd` is actually invoked in this case or file is just baseline fixture.
- Check whether assertions expect these exact values vs. only successful parsing.
- Compare with other test cases’ `etc/default/useradd` to understand which fields each scenario is targeting.

