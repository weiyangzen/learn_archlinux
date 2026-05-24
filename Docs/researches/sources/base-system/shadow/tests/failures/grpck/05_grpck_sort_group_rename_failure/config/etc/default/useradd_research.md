# Research: sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/config/etc/default/useradd

Source group: `group-005341-b4c962a7c276`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure-case test suite (`grpck` path) providing a synthetic `/etc/default/useradd` config.
- Supplies deterministic `useradd(8)` defaults so test behavior is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for negative-path or robustness testing.
- `GROUP=10`: fixed default primary group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: redirects default home base to a test-safe writable location.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: hard-coded expiry date (historical/past), likely to force predictable aging/expiration semantics.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented references, documenting optional behavior but disabled in this fixture.

**Dependencies**
- Consumed by Shadow utilities that parse `/etc/default/useradd` (primarily `useradd`; indirectly relevant to account/group validation flows under test).
- Depends on test harness mounting/using this file as `etc/default/useradd` within the fixture root.

**Integration role**
- Part of `tests/failures/grpck/.../config`, so it likely participates as environment setup for a `grpck` failure scenario.
- Works with other fixture files in the same test case to emulate system state during group-check/sort/rename operations.

**Risks / edge cases**
- Nonexistent shell (`/bin/foobar`) can trigger failures if code path assumes executable shell exists.
- Past `EXPIRE` date may cause account-state side effects unrelated to the target group-check logic if tests accidentally invoke account creation/auth paths.
- `HOME=/tmp` could mask permission/path issues that would appear with normal `/home` defaults.

**Study notes**
- Compare this fixture against neighboring `grpck` failure fixtures to identify which values are intentionally varied for this specific case.
- Trace parser handling for `/etc/default/useradd` in Shadow to confirm which keys actually affect `grpck`-adjacent code paths versus being inert background config.
- Verify whether `GROUP=10` ties to a corresponding fixture group entry; mismatches may be intentional to provoke failure behavior.

