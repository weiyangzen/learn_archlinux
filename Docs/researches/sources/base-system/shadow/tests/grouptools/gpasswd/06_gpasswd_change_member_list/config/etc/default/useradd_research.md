# Research: sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/config/etc/default/useradd

Source group: `group-005768-b8806733e469`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults, placed under a `gpasswd` test case directory.
- Provides deterministic account-creation defaults so group-member-list behavior can be tested with controlled user metadata.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path (likely intentional to avoid relying on host defaults).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical, intentionally explicit).
- Commented toggles:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Parsed by `shadow` `useradd` tooling (`/etc/default/useradd` semantics).
- Depends on test harness staging this file into a test root (`config/etc/default/useradd`).
- Indirectly connected to `gpasswd` tests through users/groups created before membership edits.

**Integration role**
- Not a `gpasswd` command config itself; it shapes the user objects that `gpasswd` later manipulates.
- Ensures predictable defaults across environments so membership-list tests don’t drift with distro/useradd defaults.

**Risks / edge cases**
- `EXPIRE=2007-12-02` can make created accounts immediately expired in modern test dates.
- `SHELL=/bin/foobar` may fail in flows that validate shell existence.
- `GROUP=10` is distro-specific and may not map to expected group semantics outside controlled test roots.
- `HOME=/tmp` can introduce permission/cleanup side effects if isolation is weak.

**Study notes**
- Verify in the corresponding test script whether `useradd` is invoked with flags that actually consume these defaults (`-D`, `-n`, etc.).
- Check whether account expiry/shell validity is part of expected behavior or just inert fixture noise.
- Compare with sibling test fixtures to see which defaults are intentionally varied for scenario coverage.

