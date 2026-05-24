# Research: sources/base-system/shadow/tests/grouptools/groupadd/22_groupadd_usage/config/etc/default/useradd

Source group: `group-006096-f737d6aa839f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/22_groupadd_usage/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` tooling, providing a controlled `/etc/default/useradd` config to validate `groupadd`/`useradd` usage behavior under non-default settings.
- Encodes intentionally unusual values (for example `SHELL=/bin/foobar`, past `EXPIRE`) to exercise parsing and option precedence paths.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell fallback for `useradd` when not overridden.
- `GROUP=10`: default primary group used when `-n` path relies on configured default group.
- `HOME=/tmp`: base home directory default.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical date, likely for deterministic test behavior).
- Commented knobs:
  - `SKEL` (skeleton dir copy source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)` logic in shadow test runs.
- Interacts with test harness filesystem layout that mimics `/etc/default/useradd`.
- Semantics depend on command-line flags (`-n`, `-g`, etc.) and shadow defaults parser.

**Integration role**
- Acts as an input artifact for usage tests in `groupadd` suite (`22_groupadd_usage`), likely verifying how defaults affect group/user creation workflows and whether CLI args correctly override file defaults.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail runtime checks if shell validation is enforced in certain code paths.
- `EXPIRE` is in the past; behavior may vary if tests depend on current date handling.
- `GROUP=10` assumes that GID presence/meaning is stable in test environment.
- Comment text references Debian/adduser conventions; potential mismatch if interpreted as active policy rather than documentation.

**Study notes**
- When reading related tests, track precedence order: CLI flags vs `/etc/default/useradd` vs compiled defaults.
- Verify whether parser ignores unknown/commented keys strictly and how date parsing handles legacy formats.
- Check if test assertions are about usage/help text only or about effective account/group attributes derived from this file.

