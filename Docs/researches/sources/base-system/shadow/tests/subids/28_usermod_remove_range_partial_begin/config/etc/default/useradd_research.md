# Research: sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/config/etc/default/useradd

Source group: `group-007088-954c5b21e24c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` test case `28_usermod_remove_range_partial_begin`.
- Provides a controlled `/etc/default/useradd` baseline so user-management behavior is deterministic during test execution.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to verify config parsing/propagation without relying on a real shell.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users in this fixture.
- `INACTIVE=12`: account disable delay (days) after password expiration.
- `EXPIRE=2007-12-02`: default account expiration date (static, historical value).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)`/possibly related `shadow` account tools during tests.
- Semantics depend on shadow’s parser for `/etc/default/useradd` and test harness filesystem layout.

**Integration role**
- Acts as environment input, not executable logic.
- Supports subid/usermod test isolation by fixing defaults that might otherwise vary by host distro settings.

**Risks / edge cases**
- Fake shell (`/bin/foobar`) can break flows that require valid shell existence if test path unexpectedly executes login/shell validation.
- Hardcoded old `EXPIRE` date may force immediate expiry-related behavior, which is useful for tests but brittle if assumptions change.
- `HOME=/tmp` can interact with shared temp state if test cleanup/isolation is weak.

**Study notes**
- Verify in the paired test scripts whether assertions depend on expired accounts or invalid shell.
- Check whether `GROUP=10` maps to expected group in test image; numeric IDs can vary across environments.
- Treat this as fixture data specific to test intent, not a recommended production `useradd` policy.

