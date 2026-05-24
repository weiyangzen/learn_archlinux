# Research: sources/base-system/shadow/tests/failures/groupdel/02_groupdel_group_rename_failure/config/etc/login.defs

Source group: `group-005277-3782f39b857e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group` (`.../groupdel/02_groupdel_group_rename_failure`)
- **Purpose:** Baseline `/etc/group` fixture for a negative `groupdel` test where deletion fails after/around a group rename condition.
- **Important symbols/config:** Standard system groups plus test-relevant `foo:x:1002:`. `GID` space includes low system IDs and regular-user range (`users:100`, `foo:1002`).
- **Dependencies:** Must stay consistent with `gshadow` group-name set; interacts with `passwd` primary GIDs when deletion logic checks group usage.
- **Integration role:** Core target database for `groupdel`; this file is likely mutated/compared by the test harness to confirm failure handling and rollback behavior.
- **Risks:** Any mismatch with `gshadow` (missing/extra renamed entry) can convert a targeted rename-failure case into a generic DB inconsistency failure.
- **Study notes:** Track whether test logic references group name (`foo`) vs GID (`1002`) during rename/delete path.

### `config/etc/gshadow` (`.../groupdel/02_groupdel_group_rename_failure`)
- **Purpose:** Shadow-group companion fixture for `/etc/group` in the same failure scenario.
- **Important symbols/config:** Mirrors group names from `group`; most entries use `*` (locked), while `crontab`, `Debian-exim`, `foo` use `x`.
- **Dependencies:** Tight 1:1 dependency on `group` names/order semantics expected by shadow utilities; deletion/rename code typically updates both files atomically.
- **Integration role:** Validates multi-file transaction behavior: if rename/delete fails, `group` and `gshadow` should remain synchronized.
- **Risks:** Divergence between `group` and `gshadow` may trigger early parse/consistency errors, masking the intended rename-failure path.
- **Study notes:** Check whether failure test asserts lockfile/atomic-update cleanup when only one of the two files is changed.

### `config/etc/login.defs` (`.../groupdel/02_groupdel_group_rename_failure`)
- **Purpose:** Global shadow-tools config fixture to provide deterministic defaults for account/group tool behavior in tests.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `USERGROUPS_ENAB yes`, password-aging defaults, logging toggles.
- **Dependencies:** Read by shadow utilities at runtime; values influence boundary checks and auto-assignment behavior even when this test is about `groupdel`.
- **Integration role:** Stabilizes environment so failures are attributable to rename/delete logic, not host-specific defaults.
- **Risks:** If harness/environment ignores this file or uses host `/etc/login.defs`, test outcomes may drift across systems.
- **Study notes:** For this case, `USERGROUPS_ENAB` is notable but likely secondary; verify whether `groupdel` path under test actually consults it.

### `config/etc/passwd` (`.../groupdel/02_groupdel_group_rename_failure`)
- **Purpose:** User database fixture used to validate group deletion constraints (e.g., group as primary GID).
- **Important symbols/config:** No user has primary GID `1002` (`foo`), reducing confounders; includes standard service users and `Debian-exim` (`gid 102`).
- **Dependencies:** Coupled with `group` IDs; `groupdel` may scan this file to prevent deleting in-use primary groups.
- **Integration role:** Ensures failure scenario is about rename/state mismatch, not “group is primary for a user.”
- **Risks:** If any entry were changed to `gid 1002`, failure reason could flip and invalidate test intent.
- **Study notes:** Confirm whether test explicitly asserts “not primary group in passwd” as a precondition.

### `config/etc/shadow` (`.../groupdel/02_groupdel_group_rename_failure`)
- **Purpose:** Password-shadow fixture completing NSS/auth file set for a realistic chroot-like test environment.
- **Important symbols/config:** Locked system accounts (`*`), disabled `Debian-exim` (`!`), root hash present; consistent account name set with `passwd`.
- **Dependencies:** Primarily paired with `passwd`; not directly central to `groupdel`, but required for full tool behavior in some integration-style tests.
- **Integration role:** Prevents unrelated account-db errors when utilities initialize/parsing all account files.
- **Risks:** Name drift vs `passwd` can cause early validation failures unrelated to group rename/delete.
- **Study notes:** Low direct relevance to group rename failure; keep synchronized but prioritize `group`/`gshadow` when diagnosing this test.

