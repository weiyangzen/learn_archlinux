# Research: sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config/etc/login.defs

Source group: `group-005641-37c79063bdaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config/etc/group`
- Purpose: Group database fixture for the test environment.
- Important symbols/configuration: Standard system groups plus `foo:x:1000:`; `users:x:100:`; `nogroup:x:65534:`.
- Dependencies: Must align with `passwd` primary GIDs and `gshadow` group names/order.
- Integration role: Baseline group state that `usermod` reads/writes while handling account updates.
- Risks: Any `group`/`gshadow` mismatch can cause unrelated failures and hide the intended `subgid`-open failure path.
- Study notes: Verify that the target account (`foo`) has a valid primary group entry and no accidental supplemental memberships.

### FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config/etc/gshadow`
- Purpose: Secure group metadata companion to `/etc/group`.
- Important symbols/configuration: Mostly `*`-locked entries; `crontab`, `Debian-exim`, `foo` use `x` in password field; empty admin/member lists.
- Dependencies: One-to-one name mapping with `/etc/group`.
- Integration role: Keeps group state structurally complete so test behavior focuses on subordinate GID handling.
- Risks: Drift from `/etc/group` can trigger parser/consistency errors before reaching `subgid` logic.
- Study notes: Confirm the same group set exists in both files; test likely does not depend on group passwords.

### FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config/etc/login.defs`
- Purpose: Shadow utilities policy defaults for account/group operations.
- Important symbols/configuration: `UID_MIN 1000`, `GID_MIN 100`, `USERGROUPS_ENAB yes`, password aging defaults, logging toggles, environment paths.
- Dependencies: Consumed by shadow tools (`usermod`, `useradd`, etc.); PAM may override some runtime behavior.
- Integration role: Provides realistic distro-like defaults so the fixture resembles a normal system.
- Risks: Policy side effects (UID/GID allocation, logging behaviors) can subtly affect tests if commands rely on defaults.
- Study notes: For this case, most relevant is that config exists and is parseable; failure focus is likely file-open handling of `/etc/subgid`.

### FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config/etc/passwd`
- Purpose: Account identity fixture (UID/GID/shell/home).
- Important symbols/configuration: `foo:x:1000:1000::/home/foo:/bin/false`; typical system service accounts; `nobody` and `Debian-exim`.
- Dependencies: `foo` UID/GID must align with `/etc/shadow` and `/etc/group`.
- Integration role: Provides an existing non-root user for `usermod` operations.
- Risks: Inconsistent UID/GID or missing user across files can fail early and mask the intended subordinate-GID error path.
- Study notes: `foo` as test subject is plausible because it is regular UID 1000 and already present across identity files.

### FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config/etc/shadow`
- Purpose: Password/aging fixture paired with `/etc/passwd`.
- Important symbols/configuration: `root` has hash; most system users are `*`; `foo:!` (locked password); standard aging fields.
- Dependencies: Must include same usernames as `/etc/passwd`.
- Integration role: Satisfies shadow-file prerequisites so `usermod` can proceed into subordinate ID handling.
- Risks: Missing or malformed shadow entries can stop command execution before the `subgid` open failure branch.
- Study notes: `foo` being locked is fine for metadata edits; login capability is not required for `usermod` tests.

### FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config/etc/subgid`
- Purpose: Subordinate GID allocation file fixture.
- Important symbols/configuration: File content is empty (no mappings).
- Dependencies: Used by `usermod -w` (`--add-subgids`) path.
- Integration role: Central to this failure case; test name indicates an “open `/etc/subgid` failure” scenario.
- Risks: Empty file is valid structurally, but if file permissions/availability are manipulated by harness, open/write failures are expected.
- Study notes: Differentiate “empty but openable” from “not openable”; this test likely targets the latter at runtime.

### FILE: `sources/base-system/shadow/tests/failures/usermod/15_usermod_-w_open_subgid_failure/config/etc/subuid`
- Purpose: Subordinate UID allocation companion file.
- Important symbols/configuration: Empty content.
- Dependencies: Relevant to `usermod -v` paths; less directly tied to `-w` failure case.
- Integration role: Keeps fixture complete for subordinate ID ecosystem while this test targets `subgid`.
- Risks: If code validates both files in shared routines, `subuid` state may still influence control flow.
- Study notes: Check whether test harness or source path touches `subuid` during `-w` operations (implementation-dependent).

