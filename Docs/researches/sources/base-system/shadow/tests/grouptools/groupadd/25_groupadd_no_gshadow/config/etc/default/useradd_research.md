# Research: sources/base-system/shadow/tests/grouptools/groupadd/25_groupadd_no_gshadow/config/etc/default/useradd

Source group: `group-006108-bfaf1c92040b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/25_groupadd_no_gshadow/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults inside a `groupadd` test scenario (`25_groupadd_no_gshadow`).
- Provides deterministic, non-default values so tests can detect whether `/etc/default/useradd` is being read and applied.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell value.
- `GROUP=10`: default group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented options:
  - `SKEL` (skeleton files source).
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle).

**Dependencies**
- Parsed by `useradd(8)` logic in shadow tools.
- Semantics depend on account/group creation codepaths and test harness filesystem layout under `config/etc/default/`.

**Integration role**
- Part of a test environment under `tests/grouptools/groupadd/...`, likely mounted/copied into isolated test root.
- Helps validate behavior under “no gshadow” conditions while keeping user defaults explicit and controlled.

**Risks / edge cases**
- `EXPIRE` is a historical date; if interpreted literally, created accounts may be immediately expired.
- `SHELL=/bin/foobar` may be invalid in real systems; good for detecting accidental shell validation/use.
- `GROUP=10` is distro-sensitive in meaning; tests should rely on numeric value, not group name assumptions.

**Study notes**
- Confirm whether this fixture is consumed directly in this test or inherited from shared harness setup.
- Check whether the test asserts any `useradd` side effects, or only ensures `groupadd` behavior is unaffected by missing `/etc/gshadow`.
- Compare with neighboring test fixtures to understand which fields are intentionally varied vs baseline defaults.

