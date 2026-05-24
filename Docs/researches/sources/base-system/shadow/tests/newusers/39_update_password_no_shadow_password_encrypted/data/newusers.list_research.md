# Research: sources/base-system/shadow/tests/newusers/39_update_password_no_shadow_password_encrypted/data/newusers.list

Source group: `group-006744-2d7fc84057fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/39_update_password_no_shadow_password_encrypted/data/newusers.list`

- **Purpose**: Test input for `newusers` in a scenario where password data is stored in `passwd` (no shadow password path), using an already encrypted password string.
- **Important symbols/config**:
  - Single entry: `foo:fozvMZd6F6hFU:::User Foo - Gecos Field::/bin/sh`
  - `fozvMZd6F6hFU` is an encrypted-looking legacy `crypt` string (not plaintext).
  - Empty UID/GID/home fields signal `newusers` should resolve defaults/updates according to test setup.
- **Dependencies**: Consumed by the `newusers` test harness and interpreted against the companion `passwd` fixture.
- **Integration role**: Drives the mutation/update action for user `foo`; expected behavior is that encrypted password handling is preserved/accepted when shadow is not used.
- **Risks**:
  - Legacy hash format coverage may miss modern hash-prefix behavior (`$id$...` formats).
  - Ambiguous empty fields could hide parser edge cases if defaults differ across environments.
- **Study notes**:
  - Focus on how `newusers` distinguishes encrypted vs plaintext input in this test mode.
  - Compare pre/post `passwd` state for user `foo` to confirm no unintended field rewrites.

## FILE: `sources/base-system/shadow/tests/newusers/39_update_password_no_shadow_password_encrypted/data/passwd`

- **Purpose**: Baseline `passwd` fixture representing a system without shadow password replacement for user `foo`.
- **Important symbols/config**:
  - Standard system accounts plus target account:
    - `foo:fozvMZd6F6hFU:65535:65535:User Foo - Gecos Field::/bin/sh`
  - Password field for `foo` already contains encrypted-looking value directly in `passwd`.
  - UID/GID `65535` and empty home field are intentionally unusual and test-relevant.
- **Dependencies**: Used with `newusers.list` by the shadow test runner; likely paired with expected-output assertions elsewhere in this test case.
- **Integration role**: Acts as both initial state and verification surface for password-update logic when no shadow password path is active.
- **Risks**:
  - Fixture realism: `65535` UID/GID and empty home may not mirror typical production accounts.
  - If toolchain behavior changes around legacy `crypt`, this fixture may become brittle.
- **Study notes**:
  - Track whether `foo` password field is preserved as encrypted data rather than re-encoded incorrectly.
  - Watch for collateral edits to non-target accounts; fixture includes many baseline users to catch unintended writes.

