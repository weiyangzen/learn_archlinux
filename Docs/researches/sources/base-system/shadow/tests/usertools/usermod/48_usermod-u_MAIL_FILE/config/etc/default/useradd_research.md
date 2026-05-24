# Research: sources/base-system/shadow/tests/usertools/usermod/48_usermod-u_MAIL_FILE/config/etc/default/useradd

Source group: `group-008206-d831a49c4116`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/48_usermod-u_MAIL_FILE/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd(8)` defaults, used by the `usermod` test case `48_usermod-u_MAIL_FILE`.
- Provides deterministic non-default values so test logic can verify behavior against known baseline config.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for newly added users.
- `GROUP=10`: default group when `useradd -n` is used.
- `HOME=/tmp`: base/default home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented guidance, not active settings.

**Dependencies**
- Consumed by Shadow user management tools reading `/etc/default/useradd` semantics (`useradd`, and potentially flows touched by `usermod` tests).
- Depends on parser behavior in Shadow handling key/value lines, comments, and disabled options.

**Integration role in tests**
- Acts as a controlled `/etc/default/useradd` under test config root (`config/etc/default/useradd`), isolating test behavior from host system defaults.
- Supports assertions around account metadata initialization and possibly mail-related behavior in this test suite area.

**Risks / edge cases**
- `SHELL=/bin/foobar` is intentionally nonstandard; if any test unexpectedly requires executable shell validation, this can cause failures.
- `EXPIRE=2007-12-02` is in the past; logic sensitive to current date may trigger immediate-expired-account behavior.
- `HOME=/tmp` may interact with test isolation if home creation side effects are not sandboxed.
- Commented `CREATE_MAIL_SPOOL` means mail spool behavior is implicit/default, which can make expectations brittle if upstream defaults change.

**Study notes**
- This file is a fixture, not production policy: unusual values are likely deliberate for coverage.
- For this work item, no active `MAIL_FILE` key appears here; mail-related test behavior likely comes from other fixture files or compile/runtime defaults in the same test directory.

