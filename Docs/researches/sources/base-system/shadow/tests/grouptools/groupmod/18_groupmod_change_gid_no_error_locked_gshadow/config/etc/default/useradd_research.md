# Research: sources/base-system/shadow/tests/grouptools/groupmod/18_groupmod_change_gid_no_error_locked_gshadow/config/etc/default/useradd

Source group: `group-006230-969fde5222ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupmod/18_groupmod_change_gid_no_error_locked_gshadow/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` inside a `shadow` grouptools test scenario.
- Provides deterministic defaults so account-creation behavior is controlled if `useradd` is invoked during the test environment setup/execution.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to detect accidental reliance on real system defaults.
- `GROUP=10`: default primary group when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry default (explicit, old date).
- Commented options: `SKEL`, `CREATE_MAIL_SPOOL` (left unset in this fixture).

**Dependencies**
- Parsed by `useradd(8)` semantics from `shadow` tooling.
- Relies on test harness providing this file in the fixture root (`config/etc/default/useradd`) rather than host `/etc/default/useradd`.

**Integration role**
- Part of the per-test fake `/etc` tree for `18_groupmod_change_gid_no_error_locked_gshadow`.
- Indirectly stabilizes environment even though the primary test target is `groupmod` behavior with locked `gshadow`.

**Risks / edge cases**
- Invalid shell path (`/bin/foobar`) can cause side effects if account creation is unexpectedly exercised.
- Hardcoded `EXPIRE` date is long in the past; can trigger immediate-expiry behavior in paths that consume it.
- `GROUP=10` encodes distro-specific assumptions (comment mentions Debian mapping).

**Study notes**
- If this test fails unexpectedly, verify whether `useradd` is called anywhere in setup hooks; this fixture can then become behaviorally relevant.
- Compare with sibling test fixture `config/etc/default/useradd` files to identify which defaults are intentionally varied per scenario.

