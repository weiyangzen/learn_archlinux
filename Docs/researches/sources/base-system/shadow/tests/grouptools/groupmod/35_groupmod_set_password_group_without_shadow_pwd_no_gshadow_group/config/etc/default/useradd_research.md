# Research: sources/base-system/shadow/tests/grouptools/groupmod/35_groupmod_set_password_group_without_shadow_pwd_no_gshadow_group/config/etc/default/useradd

Source group: `group-006291-1102a27fbe7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` in a Shadow test scenario.
- Provides explicit defaults that `useradd`-related code can read in an isolated test root, rather than host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path (useful to verify config parsing/propagation).
- `GROUP=10`: default primary group ID when `-n` behavior applies.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date (historical/past date).
- Commented options: `SKEL`, `CREATE_MAIL_SPOOL` (present but inactive).

**Dependencies**
- Consumed by Shadow `useradd(8)` defaults parser (`/etc/default/useradd` contract).
- Interacts with other account-policy sources (typically `login.defs`) if test harness includes them.

**Integration role in this test area**
- Lives under a `groupmod` test case fixture tree; likely part of a full synthetic `/etc` dataset reused by account/group tools in the test environment.
- Not obviously `groupmod`-specific by content, but relevant as environmental config for toolchain behavior.

**Risks / gotchas**
- Past `EXPIRE` date can cause surprising account-state outcomes if reused outside this exact fixture.
- Fake shell (`/bin/foobar`) and `HOME=/tmp` are unsafe for real systems; fixture-only values.
- If tests accidentally read host `/etc/default/useradd` instead of this file, results become nondeterministic.

**Study notes**
- Verify which keys are actually read in this test path vs ignored.
- Cross-check neighboring fixture files (`login.defs`, `passwd`, `group`, `gshadow`) to understand full policy resolution order.
- Compare with other Shadow test fixtures to see whether these “odd” values are used for assertion or only for isolation.

