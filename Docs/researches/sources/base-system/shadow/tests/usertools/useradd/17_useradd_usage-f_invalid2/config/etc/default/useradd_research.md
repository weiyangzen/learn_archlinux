# Research: sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/default/useradd

Source group: `group-007763-308ac97ab7ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/17_useradd_usage-f_invalid2/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow `useradd` behavior in scenario `17_useradd_usage-f_invalid2`.
- Provides a controlled `/etc/default/useradd` so the test can validate option/usage handling (`-f` related case) under non-default account settings.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell; likely used to ensure parsing and fallback behavior are deterministic in tests.
- `GROUP=10`: sets default group ID used when `-n` behavior is relevant.
- `HOME=/tmp`: default parent home directory for created users in this fixture.
- `INACTIVE=12`: default inactive days after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical date for predictable behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented references (not active in this fixture).

**Dependencies**
- Consumed by `useradd(8)` test execution in Shadow’s usertools test harness.
- Semantics depend on Shadow’s parser for `/etc/default/useradd` and account-creation logic.
- Indirectly depends on filesystem/layout assumptions in the test environment (e.g., `/tmp`, shell path presence/absence).

**Integration role**
- Acts as test-local config input, isolating behavior from host defaults.
- Supports reproducible assertions in this specific test case by fixing defaults that could otherwise vary across systems.

**Risks / edge considerations**
- `SHELL=/bin/foobar` may be non-existent; this is useful for negative/robustness testing but could confuse interpretation if a test unexpectedly validates shell existence.
- `EXPIRE=2007-12-02` is long-expired; if expiry is evaluated, accounts may be immediately expired, affecting test outcomes.
- `GROUP=10` is distro/environment-sensitive if real group mappings leak into test context.

**Study notes**
- In this case, focus on how `useradd` combines CLI flags with defaults from this file, especially precedence and validation behavior.
- Compare with sibling test fixtures to see which fields are varied per case versus held constant across the `useradd` usage tests.

