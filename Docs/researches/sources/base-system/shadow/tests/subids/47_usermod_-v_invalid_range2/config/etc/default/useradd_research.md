# Research: sources/base-system/shadow/tests/subids/47_usermod_-v_invalid_range2/config/etc/default/useradd

Source group: `group-007164-31eca965ea71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/47_usermod_-v_invalid_range2/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` test environment: provides `/etc/default/useradd` defaults used when account-management commands (notably `useradd`) run during this scenario.
- In this `47_usermod_-v_invalid_range2` case, it helps define deterministic account defaults around a `usermod -v` invalid-range test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path (likely intentional for controlled test behavior).
- `GROUP=10`: fallback primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented examples (inactive).

**Dependencies**
- Consumed by `useradd(8)` behavior in the test runtime.
- Relies on surrounding test harness that maps `config/etc/default/useradd` into the environment where tools read `/etc/default/useradd`.

**Integration role**
- Acts as baseline account-policy input for this test’s command executions.
- Complements subid/usermod test data by fixing unrelated account defaults, reducing host-environment variability.

**Risks / edge cases**
- Very old `EXPIRE` date could cause immediate-expiry behavior if defaults are applied.
- Invalid shell path (`/bin/foobar`) may trigger failures in workflows that validate shell existence.
- `HOME=/tmp` can cause collisions or cleanup-sensitive behavior in parallel/dirty test runs.
- `GROUP=10` assumes group ID presence/meaning in the test image.

**Study notes**
- Cross-check with sibling test fixtures to see which defaults are intentionally varied per case.
- If debugging failures, inspect whether `usermod` path indirectly triggers `useradd` defaults or if this file is only environmental background for the scenario.

