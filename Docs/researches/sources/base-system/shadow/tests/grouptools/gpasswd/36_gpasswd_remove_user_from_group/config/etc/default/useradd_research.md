# Research: sources/base-system/shadow/tests/grouptools/gpasswd/36_gpasswd_remove_user_from_group/config/etc/default/useradd

Source group: `group-005880-891106155473`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/36_gpasswd_remove_user_from_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used by Shadow’s `gpasswd` test scenario (`36_gpasswd_remove_user_from_group`).
- Provides deterministic `useradd(8)` defaults so account/group setup behavior is controlled during the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: deliberately nonstandard shell path; likely used to verify config consumption without relying on host defaults.
- `GROUP=10`: default primary group ID when `useradd -n` path is used.
- `HOME=/tmp`: forces home base to a predictable, writable test location.
- `INACTIVE=12`: post-password-expiry disable window.
- `EXPIRE=2007-12-02`: explicit account expiry default in `YYYY-MM-DD`.
- Commented optional knobs: `SKEL`, `CREATE_MAIL_SPOOL` (left unset to avoid side effects).

**Dependencies**
- Parsed by Shadow `useradd` logic and format expectations of `/etc/default/useradd`.
- Indirectly affects whichever test helper creates users before/around `gpasswd` operations.

**Integration role**
- Acts as environment input for account creation in this specific test fixture tree.
- Helps isolate test behavior from distro/host `/etc/default/useradd` values.

**Risks / fragility**
- Invalid shell path could fail on stricter validation paths (if test expects success, this can be brittle).
- `EXPIRE` is a fixed historical date; behavior may differ depending on whether test checks creation vs login/expiry semantics.
- `GROUP=10` assumes fixture-local group mapping; unsafe if test accidentally leaks to host context.

**Study notes**
- Cross-check this file with the test script/assertions in the same case to confirm which fields are actually exercised.
- Compare with sibling test fixtures to identify which defaults are intentionally varied for coverage.

