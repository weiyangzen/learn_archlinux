# Research: sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config/etc/login.defs

Source group: `group-005577-2bcba2bd0727`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config/etc/group`
- **Purpose:** Group database fixture for a `userdel` failure test case.
- **Important symbols/configuration:** Standard system groups plus `foo:x:1000:` (primary group for test user).
- **Dependencies:** Must align with `passwd` (`foo` GID 1000) and `gshadow` (`foo` group entry).
- **Integration role:** `userdel`/NSS-style parsers use this to validate group ownership and optional group cleanup behavior.
- **Risks:** Any GID/name mismatch with `passwd`/`gshadow` can shift failure cause away from the intended subid path.
- **Study notes:** `foo` has no listed supplementary members here; test likely focuses on account/subid handling, not group-member pruning.

### `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config/etc/gshadow`
- **Purpose:** Secure group shadow fixture paired with `group`.
- **Important symbols/configuration:** Mostly locked (`*`), with `foo:!::` indicating disabled group password.
- **Dependencies:** Must contain corresponding entries for groups in `group`, especially `foo`.
- **Integration role:** Ensures shadow tools can process group metadata consistently during deletion flows.
- **Risks:** Missing `foo` or malformed fields could cause early parse errors, masking the intended rename/subid failure.
- **Study notes:** Presence of `crontab`/`Debian-exim` with `x` stands out but is incidental unless test asserts exact file rewrites.

### `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config/etc/login.defs`
- **Purpose:** Policy/config fixture read by shadow utilities during account operations.
- **Important symbols/configuration:** `USERGROUPS_ENAB yes`, UID/GID ranges, mail/logging defaults; `USERDEL_CMD` is commented (no custom delete hook).
- **Dependencies:** Parsed by `userdel`; behavior may differ if defaults are overridden here.
- **Integration role:** Provides deterministic runtime policy context for the failure reproduction.
- **Risks:** Broad, distro-style config can introduce non-essential branches if parser behavior changes across shadow versions.
- **Study notes:** For this case, the most relevant bit is absence of custom `USERDEL_CMD` and standard user/group policy, keeping focus on native `userdel` logic.

### `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config/etc/passwd`
- **Purpose:** Account database fixture including target user.
- **Important symbols/configuration:** `foo:x:1000:1000::/home/foo:/bin/sh`; mostly standard service/system accounts.
- **Dependencies:** `foo` must match `shadow`, `group`, `subuid`, and `subgid` by username.
- **Integration role:** Primary identity source for `userdel` target resolution.
- **Risks:** If `foo` fields diverge (name/UID/GID), test may fail for lookup reasons rather than subid rename handling.
- **Study notes:** `foo` is a regular user (UID 1000), intentionally in normal allocation range from `login.defs`.

### `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture matching `passwd`.
- **Important symbols/configuration:** `foo:!:` (locked password), standard aging fields present.
- **Dependencies:** One-to-one name correspondence with `passwd` is required.
- **Integration role:** Validates account completeness so `userdel` proceeds through normal deletion path.
- **Risks:** Missing/extra entries can trigger account consistency checks and alter tested failure path.
- **Study notes:** Locked `foo` password is typical for test fixtures and should not block deletion semantics.

### `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config/etc/subgid`
- **Purpose:** Subordinate GID allocation fixture for the target user.
- **Important symbols/configuration:** `foo:100000:10000` (start/count range).
- **Dependencies:** Depends on `foo` existing in `passwd`; paired conceptually with `subuid`.
- **Integration role:** Critical to tests around `userdel` handling of subordinate ID metadata updates/removals.
- **Risks:** Single-line fixture makes tests sensitive to parser/rename semantics; malformed line would cause unrelated parse failure.
- **Study notes:** This is a key trigger file for the named failure scenario (`rename_subuid_failure` family).

### `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config/etc/subuid`
- **Purpose:** Subordinate UID allocation fixture for the target user.
- **Important symbols/configuration:** `foo:100000:10000`.
- **Dependencies:** Username must match `passwd` target; semantically coupled with `subgid`.
- **Integration role:** Central artifact for exercising `userdel` subid rewrite/rename failure behavior.
- **Risks:** If this entry is absent or name-mismatched, test no longer validates rename failure handling.
- **Study notes:** Minimal dataset isolates behavior to one user/range, reducing confounders when diagnosing file-update failure paths.

