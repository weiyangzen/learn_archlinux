# Research: sources/base-system/shadow/tests/failures/usermod/01_usermod_change_user_name_gshadow_rename_failure/config/etc/default/useradd

Source group: `group-005586-9dae1298236a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/usermod/01_usermod_change_user_name_gshadow_rename_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside a failure-case test scenario.
- Provides deterministic account-creation defaults in the test environment so behavior is reproducible and isolated from host `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for verifying raw config propagation rather than relying on real shells.
- `GROUP=10`: fixed default group when `useradd -n` is used.
- `HOME=/tmp`: predictable home base for test-created users.
- `INACTIVE=12`: post-password-expiry disable window.
- `EXPIRE=2007-12-02`: hardcoded expiry date (already historical), useful for edge/legacy handling.
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Parsed by Shadow’s `useradd` implementation and related libshadow config-reading paths.
- Consumed through the test harness’s staged `config/etc/default/useradd` (not system-global file directly).

**Integration role**
- Supports the `usermod` failure test directory by standardizing account defaults for any setup steps that create users/groups before triggering `gshadow` rename failure logic.
- Acts as environmental control data, not the direct fault trigger itself.

**Risks / gotchas**
- Historical `EXPIRE` and fake shell can cause surprising failures if reused outside this targeted test fixture.
- Semantics depend on how test harness mounts/copies `config/`; miswiring could accidentally read host defaults and invalidate test intent.
- `GROUP=10` is distro-sensitive if test assumptions expect a specific group meaning.

**Study notes**
- Check where this fixture is injected into runtime (`tests/*` setup scripts/chroot builder).
- Correlate with `useradd` option usage in the same scenario (`-n`, `-g`, home creation behavior).
- Verify whether assertions depend on these exact values or only on parse/load success.

