# Research: sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/config/etc/gshadow

Source group: `group-007191-5867479d1526`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/config/etc/group`
- **Purpose**: Group database fixture for a `shadow` test case centered on deleting user `foo` with subordinate IDs.
- **Important symbols/config**:
  - `foo:x:1000:` defines primary group `foo` (GID 1000).
  - Multiple supplementary memberships include `foo` (for example `adm`, `lp`, `fax`, `floppy`, `users`).
  - Standard system groups are present to resemble a realistic `/etc/group`.
- **Dependencies**:
  - Must align with `passwd` (`foo` has primary GID 1000).
  - Should correspond to `gshadow` membership/admin fields.
- **Integration role**: Provides baseline group state so user deletion logic can update/remove `foo`-related group references.
- **Risks**:
  - Some group/gshadow membership mismatches exist (for example `tty` differs), which can hide whether failures come from subgid cleanup vs group sync behavior.
- **Study notes**: Track which groups reference `foo` before/after the test to separate account deletion effects from subid effects.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture paired with `/etc/group`.
- **Important symbols/config**:
  - Many entries use `*` (locked/no direct group password).
  - `foo:*::` defines group `foo` with no listed members/admins.
  - Several entries include `foo` in admin/member fields (for example `disk:*:foo:`, `fax:*:foo:foo`, `cdrom:*:foo:foo`).
- **Dependencies**:
  - Coupled to `/etc/group` for group names and effective memberships.
- **Integration role**: Lets the test exercise whether user deletion handles both visible group file and secure group file references.
- **Risks**:
  - Deliberate or accidental divergence from `/etc/group` can complicate expected outcomes.
- **Study notes**: Compare line-by-line with `/etc/group` to identify intended inconsistencies versus fixture drift.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/config/etc/passwd`
- **Purpose**: User account fixture including target user `foo`.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` (UID/GID 1000, non-login shell).
  - Mostly Debian-style system accounts plus `Debian-exim`.
- **Dependencies**:
  - Primary GID ties to `/etc/group` entry `foo:x:1000:`.
  - Password state is in `/etc/shadow`.
- **Integration role**: Source of account identity for `userdel`; determines what account record should be removed.
- **Risks**:
  - Non-login shell and locked password may mask login-related behavior, but that is likely irrelevant for deletion-focused testing.
- **Study notes**: Confirm whether test expects removal of just `foo` or any collateral changes to shared system accounts (likely not).

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture for users listed in `/etc/passwd`.
- **Important symbols/config**:
  - `foo:!:` indicates locked password.
  - `Debian-exim:!:` also locked; most system users use `*`.
  - Root has a hash; aging fields are populated uniformly.
- **Dependencies**:
  - Must stay aligned with `/etc/passwd` usernames.
- **Integration role**: Ensures `userdel` path includes shadow entry removal for `foo` in addition to subid handling.
- **Risks**:
  - If account removal logic differs for `!` vs `*`, fixture may exercise only one branch for `foo`.
- **Study notes**: Verify post-test whether `foo` shadow line is removed and ordering/format of remaining lines stays stable.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/config/etc/subgid`
- **Purpose**: Core subordinate GID fixture for this case.
- **Important symbols/config**:
  - Single mapping: `foo:100000:10000` (one contiguous subgid range).
- **Dependencies**:
  - Depends on existence of user `foo` in `/etc/passwd`.
  - Complementary with `/etc/subuid` (which is empty here).
- **Integration role**: Primary trigger for “one subgid range” behavior when deleting `foo`.
- **Risks**:
  - Only one range is covered; does not exercise multi-range merge/split behavior.
- **Study notes**: This is the key assertion surface: confirm exact deletion of this line without touching unrelated data.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/config/etc/subuid`
- **Purpose**: Subordinate UID fixture, intentionally empty in this case.
- **Important symbols/config**:
  - No entries.
- **Dependencies**:
  - Contrasts with `subgid` having one `foo` range.
- **Integration role**: Isolates the test to subordinate GID cleanup, reducing cross-effects from subordinate UIDs.
- **Risks**:
  - Empty file handling can vary (preserve empty file vs recreate/remove), which may affect strict fixture comparisons.
- **Study notes**: Ensure expected outputs distinguish “no-op on subuid” from “cleanup on subgid”.

