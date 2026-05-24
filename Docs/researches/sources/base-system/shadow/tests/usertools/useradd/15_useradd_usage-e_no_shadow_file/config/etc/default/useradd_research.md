# Research: sources/base-system/shadow/tests/usertools/useradd/15_useradd_usage-e_no_shadow_file/config/etc/default/useradd

Source group: `group-007755-abf86c0251b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/15_useradd_usage-e_no_shadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` default settings in a Shadow test case (`15_useradd_usage-e_no_shadow_file`).
- Provides deterministic `/etc/default/useradd` inputs so the test can validate option handling (notably around `-e`) under a controlled config.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path to verify default-shell sourcing behavior from config.
- `GROUP=10`: default group ID when `-n` behavior is involved (as documented in comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: default inactivity period after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date; useful for predictable assertions).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented examples, so they should not be active in this fixture.

**Dependencies**
- Consumed by Shadow’s `useradd(8)` test harness.
- Semantics depend on Shadow’s parser for `/etc/default/useradd` and test runtime filesystem layout under `config/etc/default/`.

**Integration role**
- Acts as injected defaults for this specific test scenario, isolating behavior from host system defaults.
- Enables reproducible checks of how `useradd` interprets configured defaults when executing the test case named for `usage -e` with no shadow file.

**Risks / gotchas**
- `SHELL=/bin/foobar` may fail in environments that validate shell existence; this is likely intentional but can surprise readers.
- `EXPIRE=2007-12-02` is long in the past; tests must assert parser/usage behavior rather than “valid future account” semantics.
- Commented keys (`SKEL`, `CREATE_MAIL_SPOOL`) are easy to misread as active config.

**Study notes**
- Pay attention to precedence: CLI options vs `/etc/default/useradd` defaults.
- In this fixture, unusual values are signals for assertion visibility (easy to detect if defaults were applied).
- The file comments document expected `useradd` meaning and are part of test readability, not runtime behavior.

