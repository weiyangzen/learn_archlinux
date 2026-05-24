# Research: sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/default/useradd

Source group: `group-004706-f72c15b5672f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/default/useradd`

**Purpose**
- Test-fixture `useradd` defaults file inside a chrooted `shadow` test scenario (`grpck/01_grpck--root`).
- Provides deterministic account-creation defaults so test behavior is reproducible and isolated from host `/etc/default/useradd`.

**Important Symbols / Configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for validating config parsing/propagation without relying on a real shell.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for created users.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date).
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)` behavior in `shadow` tooling.
- Semantics depend on `/etc/default/useradd` parsing rules and date handling in the shadow utilities.
- Test harness depends on this file being present at chroot path `config/etc/default/useradd`.

**Integration Role**
- Part of chroot rootfs config for a `grpck`-focused test case.
- Likely supports broader end-to-end test environment consistency (even if `grpck` itself does not directly read this file), ensuring account/group related helper actions run with controlled defaults.

**Risks / Edge Cases**
- `EXPIRE` date is in the past; account creation defaults may immediately produce expired accounts if exercised.
- Fake shell path (`/bin/foobar`) can break login/shell validation paths if tests unexpectedly require executable shells.
- Behavior around `GROUP=10` depends on chroot `/etc/group` consistency; mismatch can cause failures unrelated to target assertion.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) mean default compiled behavior may vary across builds/configs.

**Study Notes**
- Cross-check where this specific fixture is referenced in the `grpck` test script to confirm whether it is active input or passive environment scaffolding.
- Verify whether tests assert on account expiration/shell fields; if not, these values may mainly serve parser coverage.
- Compare with sibling chroot fixtures to identify which defaults are intentionally varied per test.

