# Research: sources/base-system/shadow/tests/failures/usermod/12_usermod_change_uid_passwd_unlock_passwd_failure/config/etc/default/useradd

Source group: `group-005630-cbfb13deb994`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/usermod/12_usermod_change_uid_passwd_unlock_passwd_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure-case scenario around `usermod`/`passwd` unlock behavior.
- Provides a controlled `/etc/default/useradd` so account-creation defaults are deterministic during test setup.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: fixed default primary group when `useradd -n` path applies.
- `HOME=/tmp`: overrides default home base.
- `INACTIVE=12`: default inactive-days-after-password-expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical/past).
- Commented options document optional behavior:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

**Dependencies**
- Consumed by Shadow `useradd(8)` defaults parser (runtime config in `/etc/default/useradd`).
- Indirectly relevant to tests that create/modify users before exercising `usermod`/`passwd` failure paths.

**Integration role**
- Acts as environment input under test-specific `config/etc/default/useradd`.
- Helps isolate behavior from host distro defaults by pinning values inside the test fixture tree.

**Risks**
- `EXPIRE` set to a past date can trigger expiry-driven side effects, potentially coupling tests to account-aging logic.
- Invalid shell (`/bin/foobar`) may cause failures unrelated to the targeted `usermod` unlock case if shell validation is hit.
- Semantics may vary if different Shadow versions/distributions parse defaults differently.

**Study notes**
- Verify which test setup step actually reads this file (direct `useradd` invocation vs helper script).
- Cross-check whether the failure scenario depends on any of these fields, or only needs deterministic baseline config.
- Inspect neighboring fixtures to see which fields are intentionally varied across failure cases.

