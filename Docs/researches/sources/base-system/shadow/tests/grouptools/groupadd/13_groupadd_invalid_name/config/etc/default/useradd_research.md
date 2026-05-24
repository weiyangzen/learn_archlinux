# Research: sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/config/etc/default/useradd

Source group: `group-006060-7f1fbe2cec0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` test suite: provides a controlled `/etc/default/useradd` during `groupadd` invalid-name testing.
- Ensures tool behavior is evaluated with explicit defaults instead of host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: fixed default primary group ID when relevant flags are used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: inactive-day lockout after password expiry.
- `EXPIRE=2007-12-02`: explicit account expiry date.
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Parsed by `useradd(8)` defaults logic in shadow tools.
- Indirectly relevant to grouptools tests when shared test harness loads system-like config trees under `config/etc/...`.

**Integration role**
- Lives under a scenario-specific test directory (`groupadd/13_groupadd_invalid_name`), so it is likely mounted/copied into an isolated test root for this case.
- Supports deterministic test runs by pinning default account policy values.

**Risks / caveats**
- Old fixed date (`2007-12-02`) can trigger behavior that differs across implementations if date parsing or “already expired” handling changes.
- Nonexistent shell (`/bin/foobar`) may cause failures if a test unexpectedly exercises login-shell validation paths.
- If test harness accidentally uses host `/etc/default/useradd` instead, results may become non-reproducible.

**Study notes**
- For this work item, this file is configuration context, not core invalid-name logic; the primary behavior under test is likely in `groupadd` argument validation.
- When debugging failures, verify the test root actually points at this fixture before interpreting results.

