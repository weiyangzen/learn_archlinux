# Research: sources/base-system/shadow/tests/subids/01_useradd_no_subids/config/etc/default/useradd

Source group: `group-006980-35bad958bbc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/01_useradd_no_subids/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults in the `01_useradd_no_subids` scenario.
- Provides deterministic default account settings so the test can validate behavior without relying on host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify `useradd` default-shell handling from config.
- `GROUP=10`: default group when `-n` is used (per file comments).
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so not active in this fixture.

**Dependencies**
- Consumed by `useradd` as its defaults file (`/etc/default/useradd` semantics).
- Behavior is coupled to CLI flags noted in comments (`-n`, `-g`) and to the test harness that injects this config path.

**Integration role**
- Acts as controlled input for shadow’s subids test case, especially to ensure no implicit/ambient system defaults alter assertions.
- Supports reproducible account-creation outcomes in the test environment.

**Risks / edge cases**
- `SHELL=/bin/foobar` may not exist; if this escapes test isolation, account shell validity can fail or produce unusable accounts.
- `EXPIRE=2007-12-02` is long-expired; accounts may be immediately expired in real use.
- `HOME=/tmp` can be unsafe/unexpected outside tests (shared writable location).
- `GROUP=10` is distro-dependent and may not match expected group naming.

**Study notes**
- Verify in adjacent test scripts which fields are asserted versus merely present.
- Check whether this scenario expects `useradd` to honor these defaults directly or override them via command options.
- Confirm whether subid behavior under test is intentionally orthogonal to these account defaults (likely fixture scaffolding).

