# Research: sources/base-system/shadow/tests/failures/groupdel/04_groupdel_group_open_failure/config/etc/login.defs

Source group: `group-005285-81a16d5b66be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Fixture for `/etc/group` in the `groupdel` failure test case `04_groupdel_group_open_failure`.
- **Important symbols/config:**
  - Standard Debian-like system groups plus `foo:x:1002:`.
  - Format is `group_name:passwd_placeholder:gid:members`.
  - `foo` has no explicit members and a non-system GID (`1002`).
- **Dependencies:** Must stay consistent with `config/etc/gshadow` (same group names) and is cross-checked against `config/etc/passwd` for primary-GID usage.
- **Integration role:** Provides the group database that `groupdel` attempts to modify; `foo` looks like the deletion target candidate.
- **Risks:** Any mismatch with `gshadow` or hidden primary-GID references can change behavior; editing this file alone can invalidate test intent.
- **Study notes:** No passwd entry uses GID `1002`, so policy checks about “group is primary group of a user” should likely pass; failure is expected to come from open-path/error-path logic, not membership logic.

### `config/etc/gshadow`
- **Purpose:** Fixture for `/etc/gshadow`, companion to `group`.
- **Important symbols/config:**
  - Contains same group set including `foo:x::`.
  - Format `group:encrypted_passwd:admins:members`; admin/member lists are empty throughout.
- **Dependencies:** Must mirror `config/etc/group` entries 1:1 for group management tools to behave predictably.
- **Integration role:** `groupdel` and related shadow utilities may open/update both group databases; this file is part of the same transactional path.
- **Risks:** Desynchronization with `group` can trigger errors unrelated to the intended failure path.
- **Study notes:** `*` and `x` placeholders are mixed by group; test likely does not focus on group passwords, only file-access/update path.

### `config/etc/login.defs`
- **Purpose:** Global shadow-suite defaults used by account/group tools during test execution.
- **Important symbols/config (most relevant):**
  - `GID_MIN 100`, `GID_MAX 60000` (group allocation range).
  - `USERGROUPS_ENAB yes` (not a direct `groupdel` switch, but relevant to account/group lifecycle semantics).
  - Large Debian-style baseline with many comments and PAM-obsoleted options.
- **Dependencies:** Parsed by shadow utilities; behavior can vary if parser or defaults handling changes.
- **Integration role:** Provides environment realism so test runs with typical distro defaults rather than missing config.
- **Risks:** Noise-heavy file may hide parser edge cases (tabs, comments, obsolete keys) that affect startup/error handling.
- **Study notes:** For this specific case, likely secondary context; failure trigger appears tied to group file open failure rather than policy values in `login.defs`.

### `config/etc/passwd`
- **Purpose:** Fixture for `/etc/passwd`, used for user/group relationship checks.
- **Important symbols/config:**
  - Standard system users; no `foo` user.
  - No account shown with primary GID `1002`.
- **Dependencies:** Linked logically with `/etc/group` and `/etc/shadow`.
- **Integration role:** Enables `groupdel` to verify whether target group is a primary group of any user.
- **Risks:** If a user with GID `1002` were added, test behavior would shift from file-open failure path to policy rejection path.
- **Study notes:** Current content supports deletion eligibility of `foo` from a primary-GID perspective.

### `config/etc/shadow`
- **Purpose:** Fixture for `/etc/shadow`, account-auth metadata companion to `passwd`.
- **Important symbols/config:**
  - Locked/service-style entries (`*`, `!`) and one hashed root password.
  - Standard aging fields present for all listed users.
- **Dependencies:** Must align with usernames in `passwd`.
- **Integration role:** Mostly environmental completeness for shadow tools; not typically central to `groupdel` logic.
- **Risks:** Username mismatch with `passwd` can cause unrelated account-database errors in broader test setup.
- **Study notes:** Included to make the test rootfs coherent; likely not the direct lever for `groupdel_group_open_failure`.

