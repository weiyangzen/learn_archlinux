# Research: sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/config/etc/default/useradd

Source group: `group-007963-e1f542ba1aa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/67_useradd_locked_gshadow/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults in Shadow’s test suite (`67_useradd_locked_gshadow`).
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic and not host-dependent.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell (intentionally nonstandard path; likely for assertion of config consumption).
- `GROUP=10`: default group when `-n` is used; comments explain normal primary-group behavior when `-n`/`-g` are absent.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical value for predictable outcomes).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options (documenting optional behavior but disabled here).

**Dependencies**
- Parsed by `useradd(8)` logic that reads `/etc/default/useradd`.
- Interacts with command-line flags (`-n`, `-g`) and account creation policy in Shadow utilities.
- Behavior also depends on passwd/group/gshadow handling in the surrounding test scenario.

**Integration role**
- Acts as environment input for this specific test case, ensuring `useradd` uses known defaults while the test focuses on locked `gshadow` behavior.
- Helps isolate whether failures come from gshadow locking flow versus default-parameter resolution.

**Risks / edge cases**
- Nonexistent shell path (`/bin/foobar`) can cause side effects if test expectations don’t explicitly account for invalid shells.
- Fixed old `EXPIRE` date may produce immediately expired accounts; this is useful for testing but brittle if assertions assume “active” users.
- `HOME=/tmp` may collide with parallel tests or cleanup expectations if isolation is weak.

**Study notes**
- Check precedence rules: CLI args should override these defaults.
- In this test family, verify which fields are asserted versus merely set, especially `SHELL` and `EXPIRE`.
- Compare with adjacent `useradd` test fixtures to identify which defaults are varied specifically for locked-`gshadow` coverage.

