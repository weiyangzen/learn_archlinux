# Research: sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/config/etc/default/useradd

Source group: `group-005385-8e4db05117c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` in a `shadow` failure scenario (`newusers_open_gshadow_failure`).
- Provides deterministic `useradd` defaults so test behavior is reproducible while exercising a gshadow-related failure path.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value (likely useful for fixture distinctness and parser coverage).
- `GROUP=10`: default primary group only when `-n` behavior applies, per comments.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: explicit account expiry default (historical fixed date).
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional defaults but are inactive in this fixture.

**Dependencies**
- Consumed by `useradd(8)`/`newusers` default-reading logic in `shadow` (via `/etc/default/useradd` parsing path).
- Behavior depends on parser semantics for key/value lines and comments.

**Integration role**
- Lives under `tests/failures/.../config/etc/default/useradd`, so it is part of a per-test filesystem/config overlay.
- Helps isolate failure testing by controlling baseline account defaults while the test targets inability to open/update `gshadow`.

**Risks / gotchas**
- Invalid shell path (`/bin/foobar`) could cause side effects if this fixture is reused outside its intended test.
- Very old fixed `EXPIRE` date can trigger expiry-related behavior if test logic unexpectedly touches account aging paths.
- If test harness leaks this config into other cases, failures may be misattributed.

**Study notes**
- Verify where `newusers` reads this file relative to the gshadow-open failure point; this clarifies whether values are merely parsed or materially applied.
- Compare with neighboring failure fixtures to see which fields are intentionally varied versus copied boilerplate.


