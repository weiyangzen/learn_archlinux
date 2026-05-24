# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/data/gshadow

Source group: `group-005697-fdad6cef2764`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/14_chgpasswd_password_encrypted/data/gshadow`

**Purpose**
- Test fixture for `chgpasswd` group-password behavior in case `14_chgpasswd_password_encrypted`.
- Represents the initial `/etc/gshadow`-style state used by the test harness.

**Important symbols / configuration**
- File format is standard `gshadow`: `group:password:admins:members`.
- Most groups use `*` in password field (typically non-usable/locked group password).
- Two notable non-default entries:
  - `lp:test2::`
  - `nogroup:test::`
- Also includes `x` password markers for:
  - `crontab:x::`
  - `Debian-exim:x::`
- Admin/member fields are empty across entries in this fixture.

**Dependencies**
- Semantically tied to shadow-utils `chgpasswd` parser/logic for gshadow records.
- Likely paired with sibling fixture files (for example `/etc/group` test data) in the same test case, though not shown here.

**Integration role**
- Serves as deterministic input data for regression/behavior testing.
- Lets the test verify how `chgpasswd` handles existing password markers (`*`, `x`, literal tokens like `test`/`test2`) when encrypted-password mode is exercised.

**Risks / edge cases**
- Ambiguity between marker values (`*`, `x`) and literal strings can cause parser/expectation mismatches if test assumptions drift.
- If fixture ordering/content diverges from related fixture files, tests may fail for setup reasons rather than real logic regressions.
- Plain tokens (`test`, `test2`) may be misread by maintainers as real hashes unless test intent is documented.

**Study notes**
- Useful to review alongside the test script/assertions for this case to confirm expected post-`chgpasswd` transformation per group.
- When studying failures, focus first on handling differences for `*` vs `x` vs literal password-field values.

