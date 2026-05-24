# Research: sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/config/etc/default/useradd

Source group: `group-007400-32bac79f8ae8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usertools` suite: a custom `etc/default/useradd` used to force deterministic defaults during a `usermod` scenario (`-a` supplementary-group handling plus rename). It simulates nonstandard site defaults so tests can verify behavior independent of host system config.

### Important symbols / configuration
- `SHELL=/bin/foobar`: deliberately unusual default shell to detect whether tooling reads/applies `useradd` defaults.
- `GROUP=10`: default primary group ID when `-n` is used.
- `HOME=/tmp`: default base/home path for new users.
- `INACTIVE=12`: password-expiry grace window before disable.
- `EXPIRE=2007-12-02`: explicit account default expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation policy)

### Dependencies
- Consumed by Shadow user-management tools that parse `/etc/default/useradd` semantics (primarily `useradd`; indirectly relevant for test setup around `usermod` flows).
- Depends on test harness mounting/pointing tools to this fixture config rather than real system `/etc/default/useradd`.

### Integration role
- Acts as controlled baseline input under `tests/usertools/.../config/etc/default/`.
- Enables repeatable assertions in the `23_usermod-a_existing_supplementary_group+rename` scenario by pinning defaults and preventing environment leakage from the host distro.

### Risks / edge cases
- Hardcoded historical `EXPIRE` date can trigger immediate-expiry behavior if accidentally reused outside isolated tests.
- Nonexistent shell path (`/bin/foobar`) may break real account creation if fixture escapes test boundary.
- GID `10` and `HOME=/tmp` are environment-sensitive and unsafe for production; valid here only as synthetic test data.

### Study notes
- Distinguish `useradd` defaults vs explicit CLI options: tests likely verify precedence.
- Review how this fixture is injected (chroot/env var/config root) to confirm isolation guarantees.
- For adjacent test analysis, compare expected outcomes when rename/group operations should remain unaffected by these defaults versus when defaults are intentionally exercised.

