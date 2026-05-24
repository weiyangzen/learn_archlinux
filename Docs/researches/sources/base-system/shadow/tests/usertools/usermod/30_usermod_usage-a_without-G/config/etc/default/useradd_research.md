# Research: sources/base-system/shadow/tests/usertools/usermod/30_usermod_usage-a_without-G/config/etc/default/useradd

Source group: `group-008132-9395d0338a06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/30_usermod_usage-a_without-G/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow tools: a synthetic `/etc/default/useradd` used to control default account-creation parameters during this `usermod` test scenario.
- Provides deterministic defaults so behavior in the test environment does not depend on host system settings.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for checking whether code reads/preserves configured defaults rather than assuming common shells.
- `GROUP=10`: default primary group ID when `-n` semantics apply in `useradd`.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented optional settings: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Parsed by Shadow `useradd`-related config loading logic (the `/etc/default/useradd` reader).
- Indirectly relevant to `usermod` tests because account state/attributes may be created from these defaults before modification steps.

**Integration role**
- Lives under a test-local `config/etc/default/` tree, indicating it is injected into an isolated test root/chroot-like environment.
- Supports the `30_usermod_usage-a_without-G` test by fixing baseline account defaults for reproducibility.

**Risks / edge cases**
- Hardcoded past date (`EXPIRE=2007-12-02`) may force immediate expiry behavior if account creation paths are exercised.
- Fake shell path (`/bin/foobar`) can trigger failures if any step validates shell existence.
- Assumes group `10` exists/has expected meaning in the test environment; mismatch can cause setup noise.

**Study notes**
- Confirm which test steps actually consume this file (`useradd` setup vs `usermod` action).
- Track parser behavior for missing vs commented keys (`SKEL`, `CREATE_MAIL_SPOOL`) to understand default fallbacks.
- If investigating failures, first verify whether fixture values are intentional stress inputs versus expected production-like defaults.

