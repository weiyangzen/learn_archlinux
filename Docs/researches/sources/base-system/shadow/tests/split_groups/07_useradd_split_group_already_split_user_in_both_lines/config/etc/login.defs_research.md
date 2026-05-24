# Research: sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/config/etc/login.defs

Source group: `group-006928-6e02b7c70ad2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Test fixture for split-group behavior in `useradd` flows; establishes pre-existing duplicated `foo` group entries with the same GID (`999`).
- **Important symbols/config:**
  - `foo:x:999:foo1,foo2`
  - `foo:x:999:foo3,foo1`  
  - `foo1` appears in both split lines (key edge case suggested by directory name).
- **Dependencies:** Must align with `passwd` user identities (`foo1`, `foo2`, `foo3`) and with `login.defs` split policy (`MAX_MEMBERS_PER_GROUP 2`).
- **Integration role:** Primary NSS group source used by shadow tools; this file encodes the “already split + duplicate member” starting state for the test.
- **Risks:** Duplicate membership across split lines can trigger dedup/order bugs; parser/writer may collapse or corrupt split records.
- **Study notes:** Focus on how `useradd` updates supplementary groups when a target member already exists in multiple physical lines for one logical group.

### `config/etc/gshadow`
- **Purpose:** Secure group fixture companion to `group`, including admin/member lists and lock markers.
- **Important symbols/config:**
  - `foo:*::foo1,foo2,foo3` (single logical `foo` membership list)
  - `foo3:!::` (locked group password field for the `foo3` group entry itself).
- **Dependencies:** Paired with `group`; shadow utilities often expect logical consistency between `group` and `gshadow`.
- **Integration role:** Validates whether updates keep `gshadow` synchronized when `group` is physically split.
- **Risks:** `group` is split/duplicated while `gshadow` has a single `foo` line; mismatch can expose sync defects in `grpck`/`gpasswd`/`useradd`-adjacent codepaths.
- **Study notes:** Compare post-operation behavior: whether tools normalize to one logical member set or preserve split-line semantics safely.

### `config/etc/login.defs`
- **Purpose:** Global policy fixture for shadow utilities; drives UID/GID allocation and group splitting behavior.
- **Important symbols/config:**
  - `MAX_MEMBERS_PER_GROUP 2` (critical for split-group tests).
  - `UID_MIN 1000`, `UID_MAX 60000`; `GID_MIN 100`, `GID_MAX 60000`.
  - `USERGROUPS_ENAB yes`.
- **Dependencies:** Read by `useradd`/`groupadd` and related tools during account/group mutations.
- **Integration role:** Forces small max group member count, making split lines expected behavior rather than anomaly.
- **Risks:** Changing this value alters fixture meaning; tests can become flaky if tooling ignores or overrides `login.defs`.
- **Study notes:** This is the policy toggle that explains why one logical group may span multiple `/etc/group` records.

### `config/etc/passwd`
- **Purpose:** Account database fixture providing user identities referenced by group fixtures.
- **Important symbols/config:**
  - `foo1:x:1000:1000`, `foo2:x:1001:1001`, `foo3:x:1002:1002`.
  - `foo3` has `/home/foo3:/bin/sh`; `foo1`/`foo2` have disabled shell `/bin/false`.
- **Dependencies:** Cross-referenced by `/etc/group` and `/etc/shadow`.
- **Integration role:** Supplies existing users so group membership edits occur on real principals.
- **Risks:** Inconsistent UID/GID or missing users would invalidate group membership assertions.
- **Study notes:** Confirm test expectations do not assume identical login shell/home semantics across `foo*` users.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth fixture aligned with `passwd` entries.
- **Important symbols/config:**
  - `foo1`, `foo2`, `foo3` have `!` (locked password).
  - Standard aging fields populated (`:0:99999:7` style).
- **Dependencies:** Must stay in one-to-one correspondence with `passwd` usernames.
- **Integration role:** Ensures account records are complete enough for user-management tool execution in test harnesses.
- **Risks:** Missing/misaligned shadow entries can cause `useradd`/`pwck` failures unrelated to split-group logic.
- **Study notes:** Security/auth fields are mostly incidental here; main relevance is structural validity for account tools.

