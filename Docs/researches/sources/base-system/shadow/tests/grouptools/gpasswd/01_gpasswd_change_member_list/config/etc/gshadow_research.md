# Research: sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/config/etc/gshadow

Source group: `group-005747-f0095e14a97e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `gpasswd` test case focused on changing supplementary member lists.
- **Important symbols/configuration:**  
  - `users:x:100:foo` is the key test target: group `users` initially contains member `foo`.  
  - `foo:x:1000:` defines a private group for user `foo` (GID 1000).  
  - System groups (`root`, `daemon`, `sudo`, etc.) provide realistic noise and parsing coverage.
- **Dependencies:** Consistency with `gshadow` (`users:*::foo`) and `passwd` (user `foo` must exist).
- **Integration role:** `gpasswd` should mutate member fields here and mirror changes in `gshadow`; this file is one side of that synchronization contract.
- **Risks:**  
  - If only `group` is updated and `gshadow` is not, membership state diverges.  
  - Numeric IDs are Debian-like; behavior may vary if test harness assumes different distro defaults.
- **Study notes:** Track before/after diff for `users` and possibly `foo` groups to confirm exact mutation semantics.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/config/etc/gshadow`
- **Purpose:** Baseline `/etc/gshadow` fixture paired with `group` for privileged group metadata and authoritative member/admin lists.
- **Important symbols/configuration:**  
  - `users:*::foo` mirrors `/etc/group` membership for the target group.  
  - Most entries are `*` (no valid group password), while `crontab:x::` and `Debian-exim:x::` use `x` placeholders.
- **Dependencies:** Must stay aligned with `/etc/group` group names and membership fields.
- **Integration role:** `gpasswd` primarily edits this file for group password/admin/member operations, then keeps `/etc/group` compatible.
- **Risks:**  
  - Desync between `group` and `gshadow` is a core failure mode this test likely guards against.  
  - Unusual password markers (`*`, `x`) can expose parser/serialization edge cases.
- **Study notes:** Verify whether test assertions check both files or only one; robust tests should assert both.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/config/etc/passwd`
- **Purpose:** User/account fixture so group-member operations have valid principals.
- **Important symbols/configuration:**  
  - `foo:x:1000:1000:::/bin/false` is the member referenced by target group entries.  
  - Broad set of system users provides realistic account database context.
- **Dependencies:**  
  - `foo` must exist here for `gpasswd` member validation.  
  - Primary GID `1000` should map to group `foo` in `/etc/group`.
- **Integration role:** Supplies identity resolution when `gpasswd` validates member names being added/removed.
- **Risks:**  
  - If `foo` were missing/renamed, test could fail for “unknown user” rather than membership logic.  
  - Shells like `/bin/false` are irrelevant to membership but useful to confirm tool ignores unrelated fields.
- **Study notes:** Confirm whether test intentionally uses only local flat files (no NSS/LDAP) to keep deterministic behavior.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture completing a realistic local account database.
- **Important symbols/configuration:**  
  - `root` has a legacy hash string; most system users are locked (`*`), `foo` is locked (`!`).  
  - Standard aging fields (`lastchg`, `min`, `max`, `warn`) are populated.
- **Dependencies:** Coupled to `/etc/passwd` usernames; required by many shadow-suite tools even if this specific test is about groups.
- **Integration role:** Provides environment completeness so shadow/gpasswd code paths can run in a normal account context.
- **Risks:**  
  - Weak/old hash format for `root` is acceptable in fixture context but should never be production-like guidance.  
  - If tooling unexpectedly requires authentication state, locked `foo` could affect secondary scenarios.
- **Study notes:** For this work item, `shadow` appears supportive rather than primary; main behavioral assertions should remain on `group`/`gshadow` membership updates.

