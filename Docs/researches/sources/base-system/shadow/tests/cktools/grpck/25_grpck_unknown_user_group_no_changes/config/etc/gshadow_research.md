# Research: sources/base-system/shadow/tests/cktools/grpck/25_grpck_unknown_user_group_no_changes/config/etc/gshadow

Source group: `group-004906-447ce18256ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/25_grpck_unknown_user_group_no_changes/config/etc/group`
- **Purpose:** Test fixture for `grpck` with a group containing an unknown member, under a scenario labeled `unknown_user_group_no_changes`.
- **Important symbols/config:**
  - Canonical `/etc/group` format: `name:passwd:gid:members`.
  - Key test record: `foo:x:1000:daemon,foo2,bin`.
  - `foo2` is present as a group member but not present in `passwd` (intentional inconsistency).
- **Dependencies:** Cross-checked against `passwd` for member existence and against `gshadow` for group/member alignment.
- **Integration role:** Primary input for `grpck` validation behavior; likely used to confirm detection/reporting without rewriting this file in this case.
- **Risks:** If member order/content changes or `foo2` is removed/added in `passwd`, the test intent changes. Auto-fix modes could invalidate “no changes” expectation.
- **Study notes:** Focus on how `grpck` handles unknown supplementary members (`foo2`) when group/gshadow are otherwise synchronized.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/25_grpck_unknown_user_group_no_changes/config/etc/gshadow`
- **Purpose:** Companion fixture to `/etc/group` for secure group metadata in the same test case.
- **Important symbols/config:**
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Key test record: `foo:*::daemon,foo2,bin` mirrors `/etc/group` membership exactly.
  - Most groups use `*`; some (`crontab`, `Debian-exim`) use `x`, showing mixed password field styles.
- **Dependencies:** Must stay aligned with `/etc/group` on group names and member lists; indirectly depends on `passwd` for member validity checks.
- **Integration role:** Ensures the test isolates “unknown user member” rather than “group/gshadow mismatch”.
- **Risks:** Any drift from `/etc/group` could trigger different error paths and obscure the target condition.
- **Study notes:** The mirrored `foo` membership is deliberate: inconsistency is only “member not found in passwd,” not “group vs gshadow divergence.”

### FILE: `sources/base-system/shadow/tests/cktools/grpck/25_grpck_unknown_user_group_no_changes/config/etc/passwd`
- **Purpose:** User database baseline used by `grpck` to validate group member existence.
- **Important symbols/config:**
  - `/etc/passwd` format: `name:x:uid:gid:gecos:home:shell`.
  - Includes `foo:x:1000:1000:::/bin/false`.
  - Does **not** include `foo2`, creating the intended unknown-member condition.
- **Dependencies:** Referenced by `/etc/group` and `/etc/gshadow` member lists during `grpck` checks.
- **Integration role:** Defines the authoritative set of valid usernames for membership validation.
- **Risks:** Adding/removing users (especially `foo2`) would nullify or alter the scenario.
- **Study notes:** Presence of many system accounts makes fixture realistic; only absence of `foo2` is the salient trigger.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/25_grpck_unknown_user_group_no_changes/config/etc/shadow`
- **Purpose:** Authentication shadow file baseline included with the fixture set.
- **Important symbols/config:**
  - `/etc/shadow` format with password hash/lock and aging fields.
  - `foo` and `Debian-exim` are locked (`!`), most system users use `*`.
- **Dependencies:** Primarily tied to `passwd` account names; not the core data source for group-member existence checks.
- **Integration role:** Provides a complete `/etc` account state for test environment realism/consistency.
- **Risks:** Account-name mismatches with `passwd` could introduce unrelated validation failures in broader tooling.
- **Study notes:** For this specific `grpck` case, `shadow` appears ancillary; the critical inconsistency is in `group/gshadow` vs `passwd` (`foo2`).

