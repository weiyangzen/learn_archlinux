# Research: sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/default/useradd

Source group: `group-007188-549c4281b5f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults within the `shadow` test scenario `53_userdel_one_subuid_range`.
- Provides a controlled `/etc/default/useradd` so account-creation behavior is deterministic during test setup.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: default primary group only when `useradd -n` is used (per comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present but commented out, so defaults for those remain implicit.

**Dependencies**
- Parsed by `useradd` from Shadow utilities.
- Semantics depend on `useradd` option handling (`-n`, `-g`, default group creation behavior).
- Effective behavior may also depend on existence of referenced system entities/paths (e.g., group ID `10`, shell path).

**Integration role**
- Lives under test config path, indicating it is injected into a test environment rather than system-wide runtime config.
- Supports subids/user deletion test flow by shaping how test users are initially created.

**Risks / caveats**
- Values are unsafe for real systems (`/bin/foobar`, `/tmp` home base, historic `EXPIRE` date).
- If accidentally used outside test isolation, account creation/login behavior could break or produce misleading failures.
- Group-ID assumptions (`10`) are distro/environment-sensitive.

**Study notes**
- In this test family, treat this file as a scenario-specific input contract, not a recommended default policy.
- For debugging failures, verify whether test harness mounts/copies this file before invoking `useradd`, and whether command-line flags override these defaults.

