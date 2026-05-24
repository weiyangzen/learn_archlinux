# Research: sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/config/etc/gshadow

Source group: `group-007159-67802638bb64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/config/etc/group`
- Purpose: Group database fixture for a `shadow` subids test case (`46_usermod_-V_no_subgid`), defining baseline GID map and memberships.
- Important symbols/configuration: Standard system groups plus `foo:x:1000:` as the target non-system group; `users:x:100:` and `nogroup:x:65534:` provide common boundary IDs.
- Dependencies: Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- Integration role: Used by test harness as `/etc/group` input before running `usermod` behavior under missing subgid conditions.
- Risks: Any mismatch with `passwd`/`gshadow` (missing group, shifted GID) can cause test failures unrelated to subid logic.
- Study notes: Membership lists are mostly empty; focus is identity mapping stability, not supplementary-group complexity.

### `sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/config/etc/gshadow`
- Purpose: Shadowed group security fixture parallel to `/etc/group`.
- Important symbols/configuration: One entry per group; most have `*` (locked/no group password); `crontab` and `Debian-exim` use `x`.
- Dependencies: Name parity with `/etc/group` is required; parser behavior may depend on password markers (`*` vs `x`).
- Integration role: Ensures `usermod` test runs with complete group-shadow state, not just plain group file.
- Risks: Inconsistent group sets/order with `/etc/group` can produce false negatives; unusual `x` entries may intentionally probe edge handling.
- Study notes: No admin/member lists are populated, minimizing side effects from group ownership logic.

### `sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/config/etc/passwd`
- Purpose: User account fixture defining UID/GID, shell, and home for system and test users.
- Important symbols/configuration: `foo:x:1000:1000::/home/foo:/bin/false` is the likely test subject; `root` and many low-UID service accounts model realistic baseline.
- Dependencies: Primary GIDs must exist in `/etc/group`; password state delegated to `/etc/shadow`.
- Integration role: Input identity database for `usermod` execution path in this scenario.
- Risks: Changing UID/GID assignments can alter which code paths are exercised (system vs regular user semantics).
- Study notes: Most service users have `/bin/sh`; test user `foo` has `/bin/false`, suggesting non-login account semantics are intentional.

### `sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/config/etc/shadow`
- Purpose: Password-aging/authentication fixture corresponding to `/etc/passwd`.
- Important symbols/configuration: `root` has a hash; most service users are `*` (locked); `Debian-exim` and `foo` are `!` (disabled login).
- Dependencies: Entry names must match `/etc/passwd`; account lock markers may affect usermod validation behavior.
- Integration role: Provides complete NSS-style account state so test conditions are realistic.
- Risks: Accidental password-field edits can change account usability and trigger unrelated auth checks.
- Study notes: Aging fields are uniform (`0:99999:7` style), reducing variability unrelated to subid behavior.

### `sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/config/etc/subgid`
- Purpose: Subordinate GID allocation file fixture.
- Important symbols/configuration: Empty file (no subgid ranges defined).
- Dependencies: Consumed by shadow subid logic; coupled with test name indicating “no_subgid”.
- Integration role: Core negative-condition input to validate `usermod` behavior when subordinate group IDs are absent.
- Risks: If populated accidentally, this test case no longer validates the intended missing-subgid path.
- Study notes: Empty-but-present file can exercise different logic than missing file, depending on implementation.

### `sources/base-system/shadow/tests/subids/46_usermod_-V_no_subgid/config/etc/subuid`
- Purpose: Subordinate UID allocation file fixture.
- Important symbols/configuration: Empty file (no subuid ranges defined).
- Dependencies: Parsed by the same subid subsystem as `subgid`.
- Integration role: Keeps subid environment minimal; likely isolates behavior tied specifically to absent `subgid` ranges.
- Risks: Adding ranges may mask failure mode under test; deleting file vs keeping empty may change code path.
- Study notes: Together with empty `subgid`, this fixture represents a “no subordinate IDs provisioned” baseline.

