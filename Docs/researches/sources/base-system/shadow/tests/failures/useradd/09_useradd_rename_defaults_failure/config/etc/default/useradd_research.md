# Research: sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/config/etc/default/useradd

Source group: `group-005496-2ec33072b094`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/config/etc/default/useradd`

### Purpose
Test fixture for `shadow`’s `useradd` failure scenario (`09_useradd_rename_defaults_failure`).  
It provides a controlled `/etc/default/useradd` with nonstandard defaults so the test can verify behavior when default-account metadata is read during a failing rename/defaults flow.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual/nonexistent shell path; useful for exercising validation/error paths.
- `GROUP=10`: fixed default primary group when `-n` is used.
- `HOME=/tmp`: default home base path for new users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: hardcoded default account expiration date (already historical).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so built-in/runtime defaults should apply.

### Dependencies
- Parsed by `useradd(8)` (from `shadow`) as the defaults file.
- Behavior depends on system/useradd parsing rules for:
  - shell path validity,
  - date parsing (`YYYY-MM-DD`),
  - group existence/permissions in the test environment.

### Integration role
- Lives under a `tests/failures/.../config` tree, so it is likely injected into an isolated test root/config overlay.
- Supports deterministic reproduction of a failure case by overriding host defaults and forcing edge/default values.

### Risks
- If parser behavior changes (stricter shell/date/group validation), this fixture may fail for a different reason than intended.
- Historical `EXPIRE` can cause immediate-expired-account semantics, potentially masking rename-specific assertions.
- Reliance on `GROUP=10` assumes predictable group mapping inside test setup.

### Study notes
- Correlate with the matching test script/case for `09_useradd_rename_defaults_failure` to confirm which field is the intended trigger.
- Check whether failure assertion targets rename logic specifically or generic defaults validation.
- Verify how `useradd -D`/rename-defaults operations consume this file versus normal account creation paths.

