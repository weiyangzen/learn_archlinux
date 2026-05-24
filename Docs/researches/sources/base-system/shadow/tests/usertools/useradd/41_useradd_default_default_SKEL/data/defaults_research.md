# Research: sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/data/defaults

Source group: `group-007860-f879f9d3b9bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/data/defaults`

**Purpose**
- Test fixture for `useradd` default settings in the Shadow test suite.
- Encodes baseline values that `useradd` should read/apply for this scenario (`41_useradd_default_default_SKEL`), especially around default skeleton handling and account defaults.

**Important symbols / configuration**
- `GROUP=10`: default primary group ID used for new users in this fixture.
- `HOME=/tmp`: default home directory base/path.
- `INACTIVE=42`: inactive-password grace period.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SHELL=/bin/foobar`: default login shell.
- `SKEL=/etc/skel`: skeleton directory source for home initialization.
- `CREATE_MAIL_SPOOL=no`: disables automatic mailbox spool creation.

**Dependencies**
- Consumed by the surrounding `useradd` test harness under `tests/usertools/useradd/...`.
- Semantics depend on Shadow `useradd` parsing logic for default config files (key/value format).
- Paths and values (`/etc/skel`, `/bin/foobar`) are test-controlled inputs, not necessarily valid host runtime defaults.

**Integration role**
- Acts as deterministic input for a specific regression/behavior test case.
- Helps verify that defaults are loaded exactly as specified and reflected in resulting account creation behavior.

**Risks / edge cases**
- Hard-coded historical date (`2007-12-02`) may intentionally trigger “expired by default” behavior; fragile if test expectations are unclear.
- Nonstandard shell (`/bin/foobar`) may fail on real systems, but in tests it likely validates config propagation rather than shell existence.
- `HOME=/tmp` is unusual and could mask assumptions in code that expects `/home/*`.

**Study notes**
- When tracing this test, correlate this fixture with:
  1. the specific test script/assertions in `41_useradd_default_default_SKEL`,
  2. any parser for `useradd` defaults (`/etc/default/useradd`-style handling),
  3. expected output/user properties after invocation.
- Distinguish “config accepted/parroted” checks from “system-valid account” checks.

