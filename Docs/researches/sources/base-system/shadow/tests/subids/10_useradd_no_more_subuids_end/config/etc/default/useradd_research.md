# Research: sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config/etc/default/useradd

Source group: `group-007016-e435a8440b61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config/etc/default/useradd`

**Purpose**
Test fixture for `useradd(8)` defaults in a Shadow test scenario (`subids/10_useradd_no_more_subuids_end`).  
It forces nonstandard defaults so the test can verify `useradd` behavior under controlled configuration, especially interactions unrelated to normal distro defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual login shell default.
- `GROUP=10`: fixed default primary group when `-n` is used.
- `HOME=/tmp`: default parent home directory base.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting possible knobs but inactive in this fixture.

**Dependencies**
- Consumed by Shadow `useradd` logic reading `/etc/default/useradd`.
- Depends on test harness mounting/overlaying this file at the expected path for the test case.
- Semantic dependency on `useradd` option behavior (`-n`, default group creation rules, home/shell/expiry handling).

**Integration role**
- Part of test input data under `tests/subids/.../config/etc/default/`.
- Helps isolate the test from host system defaults by pinning deterministic values.
- Supports assertions in the `no_more_subuids_end` scenario by controlling account creation defaults while subid-related logic is exercised.

**Risks / edge cases**
- Hardcoded historical date (`2007-12-02`) can immediately produce expired-account semantics; this is likely intentional but easy to misread as stale data.
- `SHELL=/bin/foobar` may fail if test unexpectedly validates shell existence rather than config propagation.
- `GROUP=10` assumes predictable group mapping in test environment; mismatched fixtures can cause false negatives.

**Study notes**
- Distinguish between values used for behavior assertions vs. values used as “poison”/sentinel defaults.
- Check companion test scripts/expected outputs in the same test directory to see which fields are actually asserted.
- When debugging failures, verify whether config parsing, option precedence, or environment setup (fixture placement) is the break point.

