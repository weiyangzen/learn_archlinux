# Research: sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/default/useradd

Source group: `group-006068-596b71d2b7f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `groupadd` test case `15_groupadd_invalid_-K_no_=`.  
- Provides a realistic `etc/default/useradd` config payload that the test environment can mount/read while validating invalid `-K` handling.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard default shell value (likely useful to ensure parser reads raw values, not system-validity assumptions).
- `GROUP=10`: default primary group ID setting for `useradd` behavior.
- `HOME=/tmp`: default home directory root.
- `INACTIVE=12`: disable-account delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented knobs: `SKEL`, `CREATE_MAIL_SPOOL` (documented but inactive in this fixture).

**Dependencies**
- Consumed by Shadow account-management tooling in test mode (primarily config parsing paths shared across `useradd`/group tools).
- Depends on test harness wiring this file to expected `/etc/default/useradd` location inside the test root.

**Integration role**
- Acts as baseline/default-config context while the specific test stresses malformed `-K` input (`no '='` case).
- Helps ensure failure is attributed to CLI key-value syntax, not missing/default config files.

**Risks / edge cases**
- Static historical date (`EXPIRE=2007-12-02`) can trigger date-related branches if reused outside intended test scope.
- Invalid shell path (`/bin/foobar`) could cause unintended failures if a test accidentally validates executable existence instead of parsing.
- Tight coupling to parser expectations: changes in default-file parsing may alter this test’s behavior.

**Study notes**
- In this path, prioritize tracing how `groupadd -K ...` parsing errors are emitted and whether `/etc/default/useradd` is parsed before/after CLI validation.
- Check nearby test assets for contrasting valid `-K key=value` cases to confirm intended negative-test boundary.

