# Research: sources/base-system/shadow/tests/split_groups/01_useradd_split_group/config/etc/login.defs

Source group: `group-006906-b380ac848350`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/config/etc/group`
- Purpose: Test fixture for `/etc/group` state before `useradd` split-group behavior is exercised.
- Important symbols/configuration: `foo:x:999:foo1,foo2` is the key line; membership is already at 2 users (`foo1`, `foo2`). Separate groups `foo1` (GID 1000) and `foo2` (GID 1001) also exist.
- Dependencies: Must stay consistent with `gshadow` group names/members and with `passwd` users `foo1`/`foo2`.
- Integration role: Combined with `MAX_MEMBERS_PER_GROUP 2` in `login.defs`, this sets up the boundary condition for group-member splitting.
- Risks: Any mismatch between group membership and actual passwd users can produce misleading test failures unrelated to split logic.
- Study notes: Focus on how tools behave when adding a third member to `foo` under split constraints (new split entry vs failure vs rewrite behavior).

## FILE: `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/config/etc/gshadow`
- Purpose: Secure group database fixture parallel to `/etc/group`.
- Important symbols/configuration: `foo:*::foo1,foo2` mirrors the public group file; most groups use `*` (no valid group password), some use `x`.
- Dependencies: Must mirror group names and member lists from `group`; consumed by shadow-utils group/user management flows.
- Integration role: Ensures split-group tests validate behavior with both group databases present, not only `/etc/group`.
- Risks: Divergence from `/etc/group` can trigger consistency/locking errors and hide the real split-membership behavior.
- Study notes: Watch whether test updates both `group` and `gshadow` split records consistently.

## FILE: `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/config/etc/login.defs`
- Purpose: Global shadow-utils policy fixture; drives `useradd`/`groupadd` behavior.
- Important symbols/configuration: `MAX_MEMBERS_PER_GROUP 2` is the pivotal setting for this scenario; `UID_MIN 1000`, `GID_MIN 100` shape ID allocation.
- Dependencies: Parsed by shadow utilities (`useradd`, etc.); interacts with existing IDs in `passwd`/`group`.
- Integration role: Activates split-group path by capping members per group line at 2, making `foo` immediately boundary-full.
- Risks: If parser ignores/overrides this setting (or PAM/env differences in harness), split behavior may not trigger, causing false negatives.
- Study notes: This file is large and mostly baseline Debian defaults; for this test, prioritize `MAX_MEMBERS_PER_GROUP`, UID/GID ranges, and user/group creation knobs.

## FILE: `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/config/etc/passwd`
- Purpose: Account database fixture with system users plus test principals.
- Important symbols/configuration: `foo1` UID/GID 1000 and `foo2` UID/GID 1001 exist with `/bin/false`; no `foo` user, only `foo` group.
- Dependencies: Must match `shadow` entries and group references (`foo1`, `foo2` membership in `group`/`gshadow`).
- Integration role: Provides real user identities that populate the `foo` supplemental group, enabling split-member test operations.
- Risks: Missing or renamed users would invalidate group-member operations and produce unrelated failures.
- Study notes: Expect next auto UID from this baseline to be 1002 if a new test user is created.

## FILE: `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/config/etc/shadow`
- Purpose: Password-aging/authentication fixture aligned to `passwd`.
- Important symbols/configuration: `foo1:!` and `foo2:!` indicate locked passwords; standard aging fields are present.
- Dependencies: One-to-one name alignment with `passwd`; used by shadow-aware account tooling.
- Integration role: Keeps account creation/modification paths realistic (shadow-enabled environment) while preventing interactive login concerns.
- Risks: Name/order inconsistencies with `passwd` can break account tooling and obscure split-group test intent.
- Study notes: Not central to split logic, but required for coherent shadow-utils behavior in full-stack account tests.

