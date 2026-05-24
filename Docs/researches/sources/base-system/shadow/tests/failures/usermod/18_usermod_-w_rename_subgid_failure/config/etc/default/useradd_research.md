# Research: sources/base-system/shadow/tests/failures/usermod/18_usermod_-w_rename_subgid_failure/config/etc/default/useradd

Source group: `group-005654-3b81bafc1409`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/18_usermod_-w_rename_subgid_failure/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults inside a **failure-case** test scenario (`usermod -w ... rename_subgid_failure`).  
It provides deterministic account-creation defaults so the test environment is controlled and reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual/nonstandard shell path; useful for ensuring logic does not assume `/bin/sh`/`/bin/bash`.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: redirects default home root away from `/home`.
- `INACTIVE=12`: account disable grace days after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date (very old date, likely deliberate for edge behavior).
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

### Dependencies
- Consumed by shadow utilities that read `/etc/default/useradd` (primarily `useradd`; possibly indirectly affecting tests that create/modify users before `usermod` checks).
- Depends on test harness mounting/overlaying this file at the expected in-test path.

### Integration role
- Part of a per-test `config/etc/default/` tree, indicating scenario-specific system defaults.
- Supports the `usermod` failure test by shaping user/account state creation defaults used earlier in test setup.

### Risks / edge cases
- `EXPIRE=2007-12-02` may force immediate-expired accounts; if test assumptions differ across code versions, this can create brittle outcomes.
- `SHELL=/bin/foobar` may fail on systems that validate shell existence more strictly.
- `HOME=/tmp` can introduce collisions or cleanup sensitivity in parallel test runs.
- Numeric `GROUP=10` assumes stable group mapping in fixture passwd/group databases.

### Study notes
- Verify in harness scripts whether `useradd` is invoked before `usermod -w` and whether these defaults materially affect the failure condition.
- Check neighboring failure-case fixtures for pattern consistency (`/etc/passwd`, `/etc/group`, `/etc/subgid`) to confirm this file’s specific contribution.
- If debugging flakiness, prioritize interactions of expired accounts + nonexistent shell + group id assumptions.

