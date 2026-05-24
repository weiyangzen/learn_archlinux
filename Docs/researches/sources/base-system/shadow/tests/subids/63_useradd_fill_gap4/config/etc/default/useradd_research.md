# Research: sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/config/etc/default/useradd

Source group: `group-007228-bce9a45624d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` behavior, specifically under `tests/subids/63_useradd_fill_gap4`.
- Provides a controlled `/etc/default/useradd` input so the test can verify how defaults are consumed when creating users (likely in a subid allocation/gap-fill scenario).

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to assert `useradd` applies configured defaults verbatim.
- `GROUP=10`: default primary group when `-n` is used; comments clarify normal behavior differs (user-private group unless `-n`/`-g` alter it).
- `HOME=/tmp`: overrides default base home directory.
- `INACTIVE=12`: default days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: explicit default account expiration date (historical/static value, likely chosen for deterministic test behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, exercising “unset/default” paths for those options.

**Dependencies**
- Parsed by `useradd(8)` from Shadow’s config-loading path for `/etc/default/useradd`.
- Semantics depend on command-line options (`-n`, `-g`, etc.) and system account/group handling during test execution.

**Integration role**
- Acts as a deterministic config artifact in the test environment (`config/etc/default/useradd`), likely staged into a temporary root/chroot for test runs.
- Supports assertions around precedence: config defaults vs CLI flags vs built-in behavior.

**Risks / edge cases**
- `EXPIRE` fixed to a past date can make newly created accounts immediately expired; good for testing but easy to misread outside test context.
- `SHELL=/bin/foobar` may not exist; if test unexpectedly validates shell existence, behavior may vary.
- `HOME=/tmp` and `GROUP=10` are environment-sensitive if tests accidentally touch host state instead of isolated fixtures.
- Commented options rely on implementation defaults; upstream default changes could alter test expectations.

**Study notes**
- Confirm in the corresponding test script which fields are asserted (shell, expire, group, home, inactive) and whether values are expected in `/etc/passwd`/`/etc/shadow`.
- Check how the harness injects this file (copy, bind mount, chroot rootfs) to assess isolation guarantees.
- Review nearby `subids/63_useradd_fill_gap4` assets to understand why user defaults matter for the subid “fill gap” behavior.

