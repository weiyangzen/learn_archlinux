# Research: sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/config/etc/default/useradd

Source group: `group-008210-d8dd323a7943`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` utilities: a controlled `/etc/default/useradd` used inside the `usermod` test scenario (`change_gid + move_homedir` across devices).
- Forces deterministic account-default behavior during test setup (likely when helper code creates users before running `usermod`).

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell to verify defaults are read from config, not host environment.
- `GROUP=10`: fixed default primary group when `useradd -n` is used.
- `HOME=/tmp`: redirects default home base away from normal `/home`.
- `INACTIVE=12`: password inactive grace period default.
- `EXPIRE=2007-12-02`: explicit account expiry default (intentionally old/static for predictable behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented, so behavior falls back to tool defaults.

**Dependencies**
- Consumed by `useradd(8)` logic in shadow-utils.
- Depends on test harness mounting/overlaying this file at expected path (`/etc/default/useradd`) in the test root.

**Integration role**
- Supports this `usermod` test indirectly by shaping initial user properties and filesystem paths before `usermod` operations.
- Helps isolate test from distro/host defaults, especially for home-directory location and account metadata.

**Risks / edge cases**
- Values are intentionally unrealistic (`/bin/foobar`, expired date), so reuse outside isolated test env would break account usability.
- If test setup does not actually use `useradd` or does not bind this config into runtime root, expectations may silently drift.
- Commented options (`SKEL`, mail spool) mean behavior may vary if shadow default behavior changes upstream.

**Study notes**
- In this test family, treat `config/etc/default/useradd` as an environment-control artifact, not production config.
- When debugging failures, verify whether user creation path used `useradd` and whether this fixture was active in the sandboxed root.

