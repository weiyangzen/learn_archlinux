# Research: sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/config/etc/default/useradd

Source group: `group-006135-ebe153218078`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/config/etc/default/useradd`

**Purpose**
- Fixture copy of `/etc/default/useradd` used inside a `groupdel` test scenario (`unknown group` error path).
- Provides deterministic account-default settings in the test environment so tool behavior is not affected by host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to ensure tests don’t depend on a valid login shell.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base for new users.
- `INACTIVE=12`: lockout delay after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date (static, old date).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out.

**Dependencies**
- Parsed by `useradd(8)`/shadow configuration logic for `/etc/default/useradd`.
- Relies on test harness filesystem layout (`config/etc/default/useradd`) to inject this config into the test root.
- Indirect relationship to `groupdel` tests: shared account/group tooling environment in shadow test suite.

**Integration role**
- Acts as baseline system-default config in this test case directory.
- Helps keep group/user tool tests reproducible across machines by pinning defaults, even when the specific case is about `groupdel` error handling.

**Risks / edge considerations**
- Static historical `EXPIRE` value could trigger behavior differences if any path unexpectedly evaluates account expiry.
- Nonexistent `SHELL` may break tests that accidentally execute or validate shell paths.
- If test intent is strictly `groupdel unknown group`, this file may introduce unrelated noise when debugging failures.

**Study notes**
- For this case, verify whether `groupdel` code path reads or ignores `useradd` defaults; if ignored, this file is environmental scaffolding.
- Cross-check neighboring test cases in `grouptools/groupdel/*/config/etc/default/useradd` to see if this is a standardized fixture template reused suite-wide.

