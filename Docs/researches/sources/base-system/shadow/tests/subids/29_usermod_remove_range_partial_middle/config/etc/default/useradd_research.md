# Research: sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/default/useradd

Source group: `group-007092-7142096ca5b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usermod` subids test case (`29_usermod_remove_range_partial_middle`).
- Provides a controlled `/etc/default/useradd` so account-default behavior is deterministic during the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell value to verify config parsing/propagation rather than real login behavior.
- `GROUP=10`: fixed default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for created users.
- `INACTIVE=12`: post-password-expiry disable window.
- `EXPIRE=2007-12-02`: fixed default account expiration date (intentionally static/old for reproducibility).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, documenting optional defaults but leaving them inactive.

**Dependencies**
- Consumed by Shadow `useradd`/`usermod` test harness logic that points tools at this fixture tree.
- Depends on Shadow honoring `/etc/default/useradd` semantics in test mode/chroot-like config layouts.

**Integration role**
- Part of test-specific config overlay under `tests/subids/.../config/etc/default/`.
- Ensures unrelated account defaults are stable while the test focuses on subid range removal behavior.

**Risks / gotchas**
- Nonexistent shell path (`/bin/foobar`) can break tests if any step unexpectedly validates executable shells.
- Very old `EXPIRE` date could trigger side effects if a test unintentionally checks account validity.
- Commented options may differ from distro/runtime defaults, so behavior outside fixture context can diverge.

**Study notes**
- In Shadow tests, files under `config/etc/...` are usually synthetic fixtures, not production recommendations.
- For this case, the key learning is isolation: even subid-focused tests pin general `useradd` defaults to avoid environment-dependent drift.

