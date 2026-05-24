# Research: sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/config/etc/default/useradd

Source group: `group-007771-6c1280673515`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults, placed under a case named `19_useradd_usage-K_invalid1`.
- Provides a controlled `/etc/default/useradd` input so the test can exercise `useradd` option handling (likely around `-K` usage) against known baseline defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual/nonstandard shell path.
- `GROUP=10`: default primary group ID when `-n` behavior applies.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical, now long past).
- Commented knobs: `SKEL`, `CREATE_MAIL_SPOOL` (documented but inactive).

**Dependencies**
- Parsed by `useradd(8)` from Shadow utilities.
- Semantics depend on Shadow’s `/etc/default/useradd` parser and test harness wiring this file into runtime config.
- Assumes filesystem/user/group behavior in the test environment (e.g., path handling, group lookup).

**Integration role**
- Acts as deterministic config input for this specific test case, isolating behavior from host defaults.
- Helps verify how command-line/useradd logic interacts with default-file values during invalid `-K` usage scenarios.

**Risks / edge cases**
- `SHELL=/bin/foobar` may be nonexistent; behavior may vary if test expects validation vs. deferred acceptance.
- `EXPIRE=2007-12-02` is always in the past; can force account-expired outcomes and affect unrelated assertions.
- `GROUP=10` may map differently across distros/environments if not fully isolated.
- `HOME=/tmp` can interact with temp-dir policies/permissions in CI.

**Study notes**
- Correlate with the corresponding test script/assertions for `19_useradd_usage-K_invalid1` to see which defaults are expected to matter.
- Compare with sibling `useradd` test fixtures to identify which fields are intentionally mutated for this case.
- Confirm whether failures are about `-K` key validation itself or side effects from these defaults.

