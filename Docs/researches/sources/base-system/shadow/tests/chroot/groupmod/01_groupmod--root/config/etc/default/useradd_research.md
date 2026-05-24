# Research: sources/base-system/shadow/tests/chroot/groupmod/01_groupmod--root/config/etc/default/useradd

Source group: `group-004701-7f67f97c8904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/groupmod/01_groupmod--root/config/etc/default/useradd`

**Purpose**
- Test-fixture version of `/etc/default/useradd` used inside the chroot test setup for `groupmod --root`.
- Provides explicit, non-default values so account-default parsing/behavior is deterministic in the test environment.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for `useradd` (intentionally unusual path).
- `GROUP=10`: default primary group when `useradd -n` behavior applies (per file comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented knobs:
  - `SKEL` (skeleton files source).
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle).

**Dependencies**
- Consumed by Shadow’s `useradd(8)` default-config reader (`/etc/default/useradd` semantics).
- Indirectly depends on chroot test filesystem layout (`config/etc/default/...`).
- Behavioral assumptions tied to system paths/groups inside test root (e.g., shell path, GID presence).

**Integration role**
- Serves as baseline account-default config in this test root; even though work item is under `groupmod`, this fixture helps keep the chroot environment complete and reproducible for related account/group tool interactions.

**Risks / edge cases**
- `SHELL=/bin/foobar` may be nonexistent; useful for robustness testing but risky if a test unexpectedly requires executable shell validation.
- `EXPIRE=2007-12-02` is long-expired; can trigger date-sensitive behavior if any test path consults account expiry defaults.
- `GROUP=10` is distro-convention-sensitive; mismatch with chroot `/etc/group` could change outcomes.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) mean tests won’t cover those branches unless overridden elsewhere.

**Study notes**
- Verify which test steps actually invoke `useradd` vs only `groupmod`; this file may be environmental scaffolding.
- Cross-check parser expectations against Shadow source handling of `SHELL/GROUP/HOME/INACTIVE/EXPIRE` and invalid/nonexistent shell behavior.
- Inspect sibling fixture files in the same test directory to see whether group IDs, passwd/group entries, and dates are intentionally coordinated.

