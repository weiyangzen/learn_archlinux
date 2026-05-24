# Research: sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/config/etc/gshadow

Source group: `group-007511-fe8ab062892b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/config/etc/group`
- **Purpose:** Fixture for `/etc/group` state before a `userdel`-focused test, including both system groups and test users/groups.
- **Important symbols/config:**  
  `users:x:100:foo` gives `foo` supplementary membership; `foo:x:1000:` and `foo2:x:1001:` define per-user private groups.
- **Dependencies:** Must stay numerically consistent with `/etc/passwd` GIDs (`foo`→1000, `foo2`→1001, `Debian-exim`→102).
- **Integration role:** Drives expectations for group cleanup behavior when deleting `foo` (own group handling + supplementary membership removal).
- **Risks:** Debian-like baseline may be assumed by test harness; changing group order/content can break golden-output comparisons.
- **Study notes:** Key assertion target is whether `foo` is removed from group member lists and whether group `foo` is deleted/retained per userdel policy.

### `sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for group metadata validation paths.
- **Important symbols/config:** Most entries are `*::`; `crontab`/`Debian-exim` use `x::`; includes `foo2` and extra `foo3`, but no `foo`.
- **Dependencies:** Normally mirrors `/etc/group` group names; here it is intentionally non-identical (`foo3` only in gshadow), useful for robustness testing.
- **Integration role:** Exercises behavior when group and gshadow are desynchronized, relevant to “no gshadow” or degraded-group-database scenarios.
- **Risks:** Fixture name suggests missing gshadow, but file exists; test likely manipulates/removes it at runtime. Misreading this can cause incorrect test expectations.
- **Study notes:** Track whether code path tolerates absent/stale gshadow and still updates `/etc/group` correctly.

### `sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/config/etc/passwd`
- **Purpose:** Account database fixture including two test users targeted by user-management operations.
- **Important symbols/config:**  
  `foo:x:1000:1000:::/bin/false` and `foo2:x:1001:1001:::/bin/false`; both non-login shells.  
  System accounts use expected low UIDs/GIDs.
- **Dependencies:** Usernames must align with `/etc/shadow`; primary GIDs must exist in `/etc/group`.
- **Integration role:** Primary source for user existence checks and UID/GID ownership when `userdel foo` is executed.
- **Risks:** Any UID/GID drift versus group fixtures can shift behavior from “delete user” to “data inconsistency” handling.
- **Study notes:** For this scenario, expected post-delete focus is disappearance of `foo` line and downstream group membership effects.

### `sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/config/etc/shadow`
- **Purpose:** Password-aging/lock-state fixture paired with passwd entries.
- **Important symbols/config:** `foo` and `foo2` use `!` (locked password); root has hash; most system accounts use `*`.
- **Dependencies:** One-to-one name mapping with `/etc/passwd` is required (`foo`, `foo2`, `Debian-exim`, etc.).
- **Integration role:** Validates that `userdel` removes the shadow entry for deleted users even when group-side metadata is irregular.
- **Risks:** If shadow/passwd names diverge, test may exercise wrong failure path (consistency errors instead of deletion semantics).
- **Study notes:** Confirm deletion workflow updates both passwd and shadow atomically for `foo`; `foo2` should remain untouched.

