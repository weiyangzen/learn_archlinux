# Research: sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/config/etc/default/useradd

Source group: `group-007424-f00b0b748d20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults within the Shadow test case `29_usermod-c_locked_gshadow`.
- Provides deterministic account-creation defaults so test behavior is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard default shell value (useful for checking explicit config propagation vs hardcoded assumptions).
- `GROUP=10`: default primary group when `-n` path is used.
- `HOME=/tmp`: default home base directory override.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by Shadow tools that read `/etc/default/useradd` (primarily `useradd` behavior under test harness).
- Semantics depend on Shadow’s config parser and account-management tooling in the test environment.

**Integration role**
- Lives under test-local `config/etc/default/useradd`, indicating it is likely injected/mounted as fixture config for this scenario.
- Supports repository-wide source research by documenting how this test fixes baseline defaults independently of host system settings.

**Risks / edge cases**
- `EXPIRE` is a historical date; could force immediate-expired-account behavior if account creation paths are exercised.
- `SHELL=/bin/foobar` may be invalid on real systems; intentional in tests but risky if fixture leaks outside isolated test env.
- `HOME=/tmp` can create collisions or permission side effects if tests are not isolated.

**Study notes**
- In this fixture, comments are as important as values: they document expected `useradd` semantics (`-n`, group creation behavior).
- When interpreting related test results, treat these values as deliberate overrides, not production recommendations.

