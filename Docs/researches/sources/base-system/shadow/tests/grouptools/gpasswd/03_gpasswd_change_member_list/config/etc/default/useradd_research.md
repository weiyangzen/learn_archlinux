# Research: sources/base-system/shadow/tests/grouptools/gpasswd/03_gpasswd_change_member_list/config/etc/default/useradd

Source group: `group-005756-3b4d9a43252f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/03_gpasswd_change_member_list/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` test scenario (`gpasswd` member-list change) providing a custom `/etc/default/useradd`.
- Forces deterministic `useradd` defaults so account/group behavior in tests is predictable.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard default shell, likely to verify defaults are read from config rather than assumed system shell.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base path for new users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: sets a fixed default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)` logic in `shadow` tools.
- Indirectly affects downstream test commands that create users/groups before/around `gpasswd` operations.

**Integration role in this test area**
- Lives under a specific `gpasswd` test case config tree, so it is likely injected into a sandbox/containerized test root.
- Helps validate interaction between group-management operations and preexisting user defaults (group, shell, home, expiry metadata).

**Risks / edge considerations**
- `SHELL=/bin/foobar` may fail if shell existence is validated in the runtime environment.
- Fixed past `EXPIRE` date can create already-expired accounts, which may alter behavior depending on test intent.
- `GROUP=10` assumes gid 10 semantics; portability risk across distros/test images.
- `HOME=/tmp` can cause collisions or cleanup sensitivity in parallel test runs.

**Study notes**
- Distinguish `useradd` behavior with/without `-n` and `-g` since comments explicitly call this out.
- Verify whether this fixture is bind-mounted/copied into an isolated root, versus modifying host defaults.
- When debugging failures, check if account expiry or invalid shell is the intentional trigger versus incidental breakage.

