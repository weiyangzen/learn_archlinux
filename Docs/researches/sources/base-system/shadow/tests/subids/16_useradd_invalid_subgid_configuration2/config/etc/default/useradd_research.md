# Research: sources/base-system/shadow/tests/subids/16_useradd_invalid_subgid_configuration2/config/etc/default/useradd

Source group: `group-007040-428fc70ebfdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/16_useradd_invalid_subgid_configuration2/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults in a `shadow` test scenario named `invalid_subgid_configuration2`.
- Provides deterministic `/etc/default/useradd` values so the test isolates behavior around subid/subgid handling from normal system defaults.

**Important symbols/configuration**
- `SHELL=/bin/foobar`: deliberately nonstandard shell path; useful to verify `useradd` reads config literally instead of assuming valid shell binaries.
- `GROUP=10`: fixed default group when `-n` behavior path uses configured group.
- `HOME=/tmp`: forces predictable home base for account creation logic.
- `INACTIVE=12`: password inactivity grace period default.
- `EXPIRE=2007-12-02`: explicit account expiry default (historical/static value for reproducibility).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as comments, so they are intentionally not active in this fixture.

**Dependencies**
- Consumed by `useradd(8)` config parsing logic (`/etc/default/useradd` reader).
- Interacts with test harness filesystem layout that mounts this file under `config/etc/default/useradd`.

**Integration role**
- Acts as environment input for the subids test case; supports reproducible user-creation defaults while another part of the case introduces invalid subgid-related configuration.
- Helps ensure failures/successes are attributable to subgid config under test rather than host defaults.

**Risks**
- Nonexistent shell (`/bin/foobar`) can trigger side effects if a test unexpectedly validates shell existence.
- Historical `EXPIRE` date can make account immediately expired in real runs; acceptable for fixtures but risky if reused outside tests.
- `HOME=/tmp` could collide with assumptions in tests expecting per-user home paths.

**Study notes**
- This file itself does not define subgid/subuid settings; the “invalid subgid” condition is likely injected elsewhere in the same test case directory.
- When tracing failures, correlate this fixture with the case’s `login.defs`/subid-related files and expected stderr/exit status.

