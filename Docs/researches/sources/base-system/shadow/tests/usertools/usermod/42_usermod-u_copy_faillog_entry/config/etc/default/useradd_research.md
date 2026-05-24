# Research: sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/config/etc/default/useradd

Source group: `group-008180-ecf8758675cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used by the `usermod` test case `42_usermod-u_copy_faillog_entry`.
- Provides deterministic default-account settings so the test can run in a controlled environment.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to verify config propagation/parsing without relying on host defaults.
- `GROUP=10`: fixed default group id when `useradd -n` behavior is involved.
- `HOME=/tmp`: test-local default home base.
- `INACTIVE=12`: default inactive days after password expiry.
- `EXPIRE=2007-12-02`: explicit account expiry date (historical/past date).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented examples, not active settings.

**Dependencies**
- Consumed by shadow tooling that reads `/etc/default/useradd` semantics (notably `useradd`; indirectly relevant to `usermod` test setup).
- Depends on test harness mounting/overlaying this file into a test rootfs-like config path.
- Interacts with faillog-copy behavior only through user/account metadata setup context.

**Integration role**
- Part of the per-test config tree under `tests/usertools/usermod/.../config`.
- Supports reproducible preconditions for a `usermod -u` scenario related to copying faillog entries.

**Risks / edge cases**
- Hardcoded unusual values (`/bin/foobar`, past `EXPIRE`) may cause failures if test logic unexpectedly validates real shell existence or date state.
- If parser behavior changes around deprecated/legacy defaults formats, this fixture could become brittle.
- Comments imply optional knobs; future maintainers might wrongly assume commented settings are active.

**Study notes**
- Compare this fixture with sibling `usermod` test configs to identify which fields are intentionally varied for this specific case.
- Verify in test driver whether `useradd` is invoked directly or only its defaults are parsed as background state.
- Track whether `EXPIRE` participates in assertions; if not, it may just ensure date parsing coverage.

