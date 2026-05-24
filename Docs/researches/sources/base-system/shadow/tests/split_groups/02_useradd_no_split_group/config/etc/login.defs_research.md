# Research: sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/config/etc/login.defs

Source group: `group-006910-bc4078dd9fda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/config/etc/group`
- **Purpose:** Baseline group database fixture for a Shadow test case named `02_useradd_no_split_group`; establishes initial supplementary-group membership state.
- **Important symbols/configuration:** `foo:x:999:foo1,foo2` is the key record; `foo1` and `foo2` also exist as standalone groups (`gid 1000/1001`), and standard system groups are preloaded.
- **Dependencies:** Must stay aligned with `gshadow` (same group names/membership semantics) and `passwd` (users `foo1`, `foo2` must exist).
- **Integration role:** Input state for `useradd` behavior validation when group splitting is disabled.
- **Risks:** Membership drift between `group` and `gshadow`; hardcoded IDs can collide with assumptions in other tests; implicit reliance on parser behavior for comma-separated members.
- **Study notes:** Track how the test asserts post-`useradd` handling of `foo` membership and whether any additional `foo`-prefixed split lines are forbidden.

## `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/config/etc/gshadow`
- **Purpose:** Secure group database counterpart to `group`, used to validate group administration/member lists under the same fixture.
- **Important symbols/configuration:** `foo:*::foo1,foo2` mirrors the public group file; most entries use `*` (locked/no group password), some use `x`.
- **Dependencies:** Must be semantically consistent with `etc/group`; consumed by Shadow tools that read/write group metadata.
- **Integration role:** Ensures test covers both visible and shadow group stores, not only `/etc/group`.
- **Risks:** Inconsistency with `group` can produce false failures unrelated to split-group logic.
- **Study notes:** Verify whether test compares both files after mutation; if only one is checked, hidden regressions in `gshadow` may pass unnoticed.

## `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/config/etc/login.defs`
- **Purpose:** Global Shadow configuration fixture controlling `useradd`/`groupadd` behavior in the test sandbox.
- **Important symbols/configuration:** `MAX_MEMBERS_PER_GROUP 0` is the central switch (no split-group enforcement); `UID_MIN 1000`, `GID_MIN 100`; `USERGROUPS_ENAB yes`.
- **Dependencies:** Parsed by Shadow utilities (`useradd`, `groupadd`, etc.); interacts with existing passwd/group ID ranges in this fixture.
- **Integration role:** Encodes the expected policy for this specific scenario: no automatic split-group line creation.
- **Risks:** If defaults change upstream, test intent can be obscured unless this value is explicit (it is); broad config file includes many unrelated knobs that can distract from the test’s true control.
- **Study notes:** For this case, prioritize `MAX_MEMBERS_PER_GROUP` over other legacy/login settings; many PAM-obsoleted keys are noise for this test.

## `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/config/etc/passwd`
- **Purpose:** User account fixture backing group membership references and UID/GID allocation behavior.
- **Important symbols/configuration:** Users `foo1` (`uid/gid 1000`) and `foo2` (`1001`) exist and are locked/non-login (`/bin/false`); system users fill low UID space.
- **Dependencies:** Must match `shadow` for password state and `group` for membership references.
- **Integration role:** Provides preexisting principals likely used to test whether `useradd` alters supplementary groups without split behavior.
- **Risks:** Any mismatch with `shadow` entries or missing users referenced in groups can invalidate test setup.
- **Study notes:** Confirm whether tested `useradd` invocation creates a new user near `UID_MIN` and whether primary group creation interacts with existing GIDs.

## `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/config/etc/shadow`
- **Purpose:** Password-aging and lock-state fixture corresponding to `passwd`.
- **Important symbols/configuration:** `foo1`/`foo2` use `!` (locked passwords); standard aging fields (`0:99999:7`) are uniform; root has a hash.
- **Dependencies:** One-to-one name mapping with `passwd`; interpreted by Shadow account tools.
- **Integration role:** Completes account database realism so `useradd`/related operations run in a consistent NSS-style environment.
- **Risks:** Legacy hash/aging values are test-stable but not security-modern; accidental name/date mismatches with `passwd` can cause unrelated failures.
- **Study notes:** This file is likely peripheral for split-group semantics, but necessary to keep fixture internally valid for account tool execution paths.

