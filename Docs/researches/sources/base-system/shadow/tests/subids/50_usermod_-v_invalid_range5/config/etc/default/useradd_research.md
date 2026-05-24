# Research: sources/base-system/shadow/tests/subids/50_usermod_-v_invalid_range5/config/etc/default/useradd

Source group: `group-007176-2a61bf67892a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/50_usermod_-v_invalid_range5/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` test case `50_usermod_-v_invalid_range5`.
- Provides a controlled `/etc/default/useradd` baseline so `useradd`/related account-management behavior is deterministic during the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard default shell; likely used to verify config parsing/propagation rather than shell validity.
- `GROUP=10`: fixed fallback primary group when `useradd -n` is used.
- `HOME=/tmp`: overrides default parent home directory for created users.
- `INACTIVE=12`: account disable grace period after password expiry.
- `EXPIRE=2007-12-02`: hardcoded default account expiration date (in the past), useful for predictable edge-case behavior.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document supported keys but leave them inactive in this scenario.

**Dependencies**
- Consumed by shadow utilities that read `/etc/default/useradd` (primarily `useradd`, potentially touched indirectly in tests around `usermod` flows).
- Depends on test harness mounting/redirecting this file into the test rootfs/config namespace.
- Date interpretation depends on libc/time handling and shadow’s config parser.

**Integration role**
- Acts as environmental input for a subids-focused negative test (`invalid_range5`), ensuring account defaults are not implicit host defaults.
- Helps isolate failures by pinning account creation defaults across test runs.

**Risks / caveats**
- `EXPIRE` is static and historically old; if test intent is unrelated to expiration, this can introduce incidental account-expired behavior.
- `/bin/foobar` likely does not exist; if any path validation is introduced/changed, unrelated failures may appear.
- `HOME=/tmp` can increase cross-test interference if filesystem isolation is weak.
- `GROUP=10` assumes known group mapping in fixture environment.

**Study notes**
- For this test family, verify whether `usermod -v` path actually creates users or only mutates subids; that determines which keys are semantically relevant vs noise.
- Cross-check neighboring fixtures (`invalid_range*`) for which defaults vary; those diffs usually reveal the exact assertion surface.
- If debugging flakiness, inspect whether expiration/shell existence checks changed between shadow versions.

