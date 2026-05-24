# Research: sources/base-system/shadow/tests/usertools/useradd/42_useradd_default_default_CREATE_MAIL_SPOOL/data/defaults

Source group: `group-007864-f624529cd5ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/42_useradd_default_default_CREATE_MAIL_SPOOL/data/defaults`

**Purpose**
- Test fixture for Shadow `useradd` defaults behavior, specifically around `CREATE_MAIL_SPOOL` when set to `no`.
- Provides deterministic default values used by a test case (`42_useradd_default_default_CREATE_MAIL_SPOOL`).

**Important symbols / configuration**
- `GROUP=10`: default primary group ID for new users in this fixture context.
- `HOME=/tmp`: default home directory base/path.
- `INACTIVE=42`: default password inactivity period.
- `EXPIRE=2007-12-02`: account expiration date default (intentionally old/static for predictable test behavior).
- `SHELL=/bin/foobar`: default login shell set to a nonstandard path (likely to verify config propagation, not shell validity).
- `SKEL=/etc/skel`: skeleton directory source for home initialization.
- `CREATE_MAIL_SPOOL=no`: key toggle under test; useradd should avoid creating mail spool by default.

**Dependencies**
- Consumed by Shadow test harness and `useradd` default-loading logic.
- Depends on parser support for key-value defaults file format and date parsing.
- Implicitly tied to environment/filesystem assumptions in the test framework (e.g., behavior with `/tmp`, `/etc/skel`).

**Integration role**
- Acts as input state for a specific regression/behavior test validating default resolution in `useradd`.
- Helps isolate one behavior (`CREATE_MAIL_SPOOL`) while fixing other defaults to known values.

**Risks**
- Hardcoded past `EXPIRE` date could create confusing side effects if a test unexpectedly exercises account validity logic.
- Nonexistent/invalid `SHELL` path can fail tests if code path validates shell existence (unless intentionally expected).
- `HOME=/tmp` may collide with host/container policies or cleanup behaviors if tests are not sandboxed.

**Study notes**
- Compare this fixture with sibling `useradd` test data to see which keys vary per scenario.
- Verify whether the test asserts only mail-spool creation or also checks full default-field propagation.
- If debugging failures, inspect precedence rules between this defaults file and command-line options/system defaults.

