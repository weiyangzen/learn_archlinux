# Research: sources/base-system/shadow/tests/usertools/useradd/21_useradd_usage-p_invalid1/config/etc/default/useradd

Source group: `group-007779-e821d30b0b44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/21_useradd_usage-p_invalid1/config/etc/default/useradd`

**Purpose**
Test fixture for `useradd(8)` defaults, scoped to this specific shadow test case. It provides a controlled `/etc/default/useradd` input so the test runs with deterministic account-creation defaults instead of host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual/nonstandard shell path.
- `GROUP=10`: fixed default group when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: hardcoded default account expiration date (in the past).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options, so not active.

**Dependencies**
- Consumed by shadow’s `useradd` default-config parser (`/etc/default/useradd` semantics).
- Behavior also depends on CLI flags (`-n`, `-g`, etc.) as noted in comments.
- Test harness must stage this file into the test environment as `/etc/default/useradd`.

**Integration role**
- Part of `tests/usertools/useradd/.../config/` fixture tree.
- Provides baseline defaults to isolate the behavior under test in `21_useradd_usage-p_invalid1` from machine-specific config.

**Risks / gotchas**
- If used outside isolated tests, values are unsafe/unrealistic (`/bin/foobar`, expired `EXPIRE`, `HOME=/tmp`).
- Comments describe conditional behavior (`GROUP` relevance with `-n`) that can be misread if test expectations ignore flag interactions.
- Hardcoded historical date can cause surprising failures if a test assumes non-expired defaults.

**Study notes**
- This file is configuration-only (no logic) but crucial for reproducibility.
- For deeper analysis, correlate with the matching test script/assertions in `21_useradd_usage-p_invalid1` to see which defaults are actually exercised.

