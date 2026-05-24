# Research: sources/base-system/shadow/tests/cktools/grpck/33_grpck_locked_group/config/etc/default/useradd

Source group: `group-004933-c65004edf525`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/33_grpck_locked_group/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `grpck` test scenario (`33_grpck_locked_group`) that supplies a non-default `/etc/default/useradd` configuration.
- Establishes deterministic account-creation defaults so test behavior around group/account metadata is reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell path; useful for validating parser/propagation behavior rather than real login usability.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for newly created users.
- `INACTIVE=12`: disables account 12 days after password expiration.
- `EXPIRE=2007-12-02`: default account expiration date (historical, already in the past).
- Commented optional knobs:
  - `SKEL` for skeleton files copy source.
  - `CREATE_MAIL_SPOOL` for mail spool creation behavior.

**Dependencies**
- Consumed by Shadow tools that read `/etc/default/useradd` semantics (primarily `useradd`; indirectly relevant to tests involving account/group consistency checks).
- Relies on parser support for key-value format and comment handling.

**Integration role**
- Lives under test config path, so it is part of test environment setup rather than production system defaults.
- Likely paired with other fixture files in the same test case to model a locked-group/account state while keeping `useradd` defaults explicit.

**Risks / edge cases**
- `SHELL=/bin/foobar` may point to a non-existent shell; acceptable for parser tests but risky if fixture accidentally reused outside isolated tests.
- `EXPIRE=2007-12-02` guarantees expired defaults; can cause account-creation side effects if a test unexpectedly exercises expiration logic.
- `GROUP=10` may not exist in all environments unless test harness provisions matching group data.

**Study notes**
- Treat this as a **behavior-shaping fixture**: values are chosen to stress default handling, not to represent sane deployment defaults.
- When tracing failures, check whether test invokes `useradd` with flags that bypass these defaults (`-g`, no `-n`, etc.), since comments indicate conditional applicability.

