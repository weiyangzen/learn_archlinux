# Research: sources/base-system/shadow/tests/grouptools/gpasswd/59_gpasswd_remove_user_from_group-not_group_member/config/etc/default/useradd

Source group: `group-005971-feb943f56c4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/59_gpasswd_remove_user_from_group-not_group_member/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside a Shadow test scenario (`gpasswd` case).
- Provides deterministic account-creation defaults so tests run with controlled behavior instead of host-system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: deliberately nonstandard shell; useful as a sentinel to detect whether defaults are being applied.
- `GROUP=10`: fixed default primary group when `useradd -n` is used.
- `HOME=/tmp`: sets predictable default home base.
- `INACTIVE=12`: default days after password expiry before disablement.
- `EXPIRE=2007-12-02`: explicit account expiry default.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional behaviors but keep them inactive in this fixture.

**Dependencies**
- Consumed by Shadow’s `useradd` implementation/parser for `/etc/default/useradd`.
- Behavior depends on test harness mounting/copying this file into the test root (`config/etc/default/useradd`).

**Integration role**
- Supports a `gpasswd` test by stabilizing surrounding account defaults during user/group setup.
- Likely not the direct subject of the `gpasswd` assertion, but prevents environmental drift from affecting setup steps.

**Risks**
- Nonexistent shell path (`/bin/foobar`) can cause failures if account validation/path checks are strict in some paths.
- Hardcoded `GROUP=10` may encode distro-era assumptions.
- Old fixed date (`EXPIRE=2007-12-02`) can trigger expiry-related side effects if account aging paths are touched.
- Date parsing can be locale/format sensitive across implementations.

**Study notes**
- Verify in the specific test script which `useradd` flags are used (`-n`, `-g`, etc.) to know which defaults are actually exercised.
- Check whether this file is shared across multiple fixtures or unique to this case; shared use increases regression blast radius for edits.


