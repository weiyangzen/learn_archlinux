# Research: sources/base-system/shadow/tests/grouptools/gpasswd/29_gpasswd_lock_password-no_shadow_group/config/etc/default/useradd

Source group: `group-005852-8aa6f4b690c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/29_gpasswd_lock_password-no_shadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in this `gpasswd` test scenario.
- Provides explicit, non-default account-creation defaults so test behavior is deterministic if `useradd` is invoked during setup/teardown.

**Important symbols/configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful for detecting whether defaults are being consumed.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical/static).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, leaving those defaults unset here.

**Dependencies**
- Parsed by `useradd(8)` from Shadow’s user-management tools.
- Effective behavior depends on whichever test harness mounts/copies this file into the test rootfs/chroot as `/etc/default/useradd`.

**Integration role**
- Although this is in a `gpasswd` test path, it anchors base account policy defaults for the environment.
- Helps ensure group/password tool tests are insulated from host distro defaults.

**Risks / edge cases**
- Invalid shell path (`/bin/foobar`) can break account creation if shell existence is validated.
- Stale `EXPIRE` date may cause immediate-expiry behavior if applied literally.
- `GROUP=10` is distro-specific and may not map to expected group semantics outside fixture-controlled environments.

**Study notes**
- Verify where this fixture is injected in the test harness for `29_gpasswd_lock_password-no_shadow_group`.
- Check whether the test actually calls `useradd`; if not, this file may be inherited boilerplate for consistent sandbox config.
- Compare with neighboring test fixtures to identify which fields are varied intentionally vs copied baseline.

