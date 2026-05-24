# Research: sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/data/userdel.out

Source group: `group-008012-4df13d5cc079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/data/group`
- Purpose: Test fixture for `/etc/group` in a `userdel` scenario about whether a user-private group (`foo`) should be removed.
- Important symbols/configuration: `foo:x:1000:foo2` is the critical line; it shows group `foo` still has member `foo2`. `foo2:x:1001:` defines `foo2`’s primary group separately.
- Dependencies: Must be read alongside `passwd` (user existence/primary GID) and `gshadow` (shadow group metadata). Consistency is intentionally partial.
- Integration role: Supplies the “other members exist” condition that should block group deletion during `userdel` cleanup.
- Risks: If test logic used only `gshadow` members, this case could misbehave because `gshadow` for `foo` is empty while `group` is not.
- Study notes: This file appears to be the authoritative source for supplementary membership in this test path.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/data/gshadow`
- Purpose: Fixture for `/etc/gshadow` companion data.
- Important symbols/configuration: `foo:*::` has no admins and no members; `foo2:*::` also empty. Most system groups are locked (`*`) or have placeholder `x`.
- Dependencies: Paired with `group`; membership fields can diverge from `/etc/group` in crafted tests.
- Integration role: Encodes the “no other members in gshadow” side of the case name.
- Risks: Deliberate mismatch with `/etc/group` can expose parser precedence bugs or sync assumptions.
- Study notes: Useful for verifying `userdel` behavior when `group` and `gshadow` disagree on membership.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/data/passwd`
- Purpose: Fixture for `/etc/passwd` account state.
- Important symbols/configuration: `foo2:x:1001:1001:::/bin/false` exists; no `foo` entry is present in this snapshot.
- Dependencies: Name alignment with `shadow`; GID relationships with `group`.
- Integration role: Keeps `foo2` as a valid account while `foo` group still references `foo2` as supplementary member.
- Risks: Without harness context, this could be pre- or post-operation data; absence of `foo` may be intentional expected state.
- Study notes: Presence of `foo2` supports the expected warning that `foo` group cannot be removed.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/data/shadow`
- Purpose: Fixture for `/etc/shadow` authentication metadata.
- Important symbols/configuration: `foo2:!:` indicates locked password; no `foo` shadow entry exists.
- Dependencies: Must match usernames in `passwd`.
- Integration role: Secondary to group-removal logic; primarily ensures account DB completeness for the test environment.
- Risks: If passwd/shadow name sets drift, tests may fail for unrelated reasons.
- Study notes: This file mainly stabilizes account-state realism rather than driving the key assertion.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/data/userdel.out`
- Purpose: Expected `userdel` stderr/stdout diagnostic for this case.
- Important symbols/configuration: Exact message text: `userdel: group foo not removed because it has other members.`
- Dependencies: Assertion output depends on membership interpretation from group databases.
- Integration role: Primary oracle for pass/fail of this test case.
- Risks: Exact-string matching is brittle to localization, punctuation, or wording changes across shadow versions.
- Study notes: Confirms intended behavior: group retention is triggered by “other members,” even when `gshadow` member list is empty.

