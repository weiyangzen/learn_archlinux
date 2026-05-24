# Research: sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/default/useradd

Source group: `group-007971-918735b8d2be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults in shadow’s usertools test suite, specifically the case named `69_useradd_default_GROUPS_name`.
- Provides deterministic `/etc/default/useradd` values so the test can verify how `useradd` applies default fields (especially supplementary `GROUPS`) when creating users.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell value, likely deliberate to prove config ingestion rather than real-system validity.
- `GROUP=10`: default primary group used when relevant flags trigger default-group behavior.
- `GROUPS=bin,adm,man,cdrom`: core value under test; default supplementary groups list.
- `HOME=/tmp`: default base home path for created users.
- `INACTIVE=12`: password-expiry inactivity window.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date for reproducibility).
- Commented `SKEL` and `CREATE_MAIL_SPOOL` indicate optional defaults not active in this fixture.

**Dependencies**
- Consumed by `useradd(8)` logic that reads `/etc/default/useradd`.
- Depends on presence/interpretation of named groups (`bin`, `adm`, `man`, `cdrom`) in the test environment’s group database.
- Interacts with CLI option precedence (`-n`, `-g`, and default user-private-group behavior noted in comments).

**Integration role**
- Acts as test-local configuration input under `tests/usertools/useradd/.../config/etc/default/`.
- Ensures this test scenario isolates default-group parsing/assignment behavior from host machine defaults.

**Risks / edge cases**
- If required group names do not exist in test NSS/group data, behavior may differ (failure or skipped membership assignment depending on implementation).
- Historical `EXPIRE` date can force immediate-expired state if this fixture is reused outside intended assertions.
- Nonexistent shell path may fail in stricter validation paths if test assumptions change.

**Study notes**
- For this case, verify assertion focus is on `GROUPS` semantics: parsing comma-separated list, resolution to GIDs, and precedence against explicit command options.
- Cross-check nearby useradd tests for contrasting fixtures (`GROUP` numeric vs named, empty `GROUPS`, invalid group tokens) to map parser/precedence rules comprehensively.

