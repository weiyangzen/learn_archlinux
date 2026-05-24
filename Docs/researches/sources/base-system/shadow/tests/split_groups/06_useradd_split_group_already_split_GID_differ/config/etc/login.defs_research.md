# Research: sources/base-system/shadow/tests/split_groups/06_useradd_split_group_already_split_GID_differ/config/etc/login.defs

Source group: `group-006925-1ef10548d689`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary fixture for the split-group edge case. It defines a pre-split logical group `foo` across two lines with different GIDs (`998` and `999`), matching the test name `already_split_GID_differ`.
- **Important symbols/config:** `foo:pass:998:foo1,foo2` and `foo:pass:999:foo3` are the key records; standard system groups are baseline noise; `foo1/foo2/foo3` groups exist as separate primary groups.
- **Dependencies:** Consumed with `login.defs` (`MAX_MEMBERS_PER_GROUP=2`) and cross-checked against `gshadow`, `passwd`.
- **Integration role:** Drives how `useradd`/group parsing logic handles duplicate group names with inconsistent GID during split-group operations.
- **Risks:** Ambiguous group identity resolution (name collision + GID divergence), possible tool-dependent behavior (first match vs merge), and intentional inconsistency against `gshadow`.
- **Study notes:** Verify whether the tested code rejects, normalizes, or silently extends one `foo` entry; inspect expected test output for chosen conflict policy.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion file for the same fixture.
- **Important symbols/config:** Single `foo:*::foo1,foo2,foo3` entry contrasts with split `foo` lines in `/etc/group`; `foo3:!::` indicates locked group password state for group `foo3`.
- **Dependencies:** Must stay semantically aligned with `/etc/group`; parsed by shadow utilities for secure group metadata.
- **Integration role:** Tests behavior when `/etc/group` is split/inconsistent but `/etc/gshadow` is consolidated.
- **Risks:** Group membership drift between files; update operations may desynchronize further if code assumes 1:1 name/GID mapping.
- **Study notes:** Check if test asserts reconciliation behavior or only `/etc/group` mutation behavior.

### `config/etc/login.defs`
- **Purpose:** Global shadow/useradd policy config used by the test environment.
- **Important symbols/config:** `MAX_MEMBERS_PER_GROUP 2` is the critical setting enabling split-group behavior; `UID_MIN 1000`, `GID_MIN 100` define allocation ranges.
- **Dependencies:** Read by `useradd`/`groupadd`/related shadow tools during account/group changes.
- **Integration role:** Creates deterministic conditions where group member overflow triggers split logic.
- **Risks:** If parser ignores or mishandles `MAX_MEMBERS_PER_GROUP`, this test scenario becomes invalid; distro defaults could differ if file not loaded in isolated test harness.
- **Study notes:** Confirm harness explicitly points tools at this `login.defs` (not host `/etc/login.defs`).

### `config/etc/passwd`
- **Purpose:** Account database fixture providing users referenced by group memberships.
- **Important symbols/config:** `foo1`/`foo2`/`foo3` users (UID/GID 1000/1001/1002); `foo3` has real shell/home (`/bin/sh`, `/home/foo3`), while `foo1`/`foo2` are non-login (`/bin/false`).
- **Dependencies:** Referenced with `/etc/shadow` for auth state and `/etc/group` for supplementary memberships.
- **Integration role:** Supplies concrete principals for membership operations against `foo`.
- **Risks:** Behavioral differences if test commands require login-capable users; heterogeneous shell/home fields may affect side effects in some workflows.
- **Study notes:** Track whether tested operation targets existing users (`foo1-foo3`) or creates a new one, since that changes expected group mutation.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth backend for users in `passwd`.
- **Important symbols/config:** `foo1`, `foo2`, `foo3` are locked (`!`), consistent with non-interactive test users; standard aging fields present.
- **Dependencies:** Paired by username with `passwd`; interpreted by shadow-aware account tools.
- **Integration role:** Ensures account records are complete/valid for user-management commands under test.
- **Risks:** Mostly low for split-group logic, but malformed shadow entries could cause unrelated command failures and mask group-handling bugs.
- **Study notes:** Since split-group tests are group-centric, treat this file as environmental validity scaffolding unless failures indicate auth/account parsing issues.

