# Research: sources/base-system/shadow/tests/grouptools/gpasswd/12_gpasswd_change_member_list-no_shadow_group/config/etc/gshadow

Source group: `group-005791-c704ed9f71c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary group database fixture for `gpasswd` test case `12_gpasswd_change_member_list-no_shadow_group`; defines the group membership state before mutation.
- **Important symbols/configuration:**  
  - `users:*:100:foo,bin` is the focal record: GID `100`, members `foo,bin`, group password field `*` (not usable for password auth).  
  - `foo:x:1000:` is a separate group for user `foo` (typical user-private-group pattern).  
  - Many standard system groups are present to mimic realistic `/etc/group`.
- **Dependencies:** Member names (`foo`, `bin`) must exist in `/etc/passwd` for coherent test semantics; GID mappings align with account primary groups from `/etc/passwd`.
- **Integration role:** Source of truth for `gpasswd` member-list edits when the corresponding `gshadow` entry is intentionally absent.
- **Risks:**  
  - Missing `users` entry in `gshadow` can trigger fallback/error paths depending on tool behavior.  
  - Nonexistent members would blur intent, but here members are valid accounts.
- **Study notes:** This file establishes the “group exists in `/etc/group`” half of the mismatch condition.

### `config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `/etc/group`; used to test behavior when a normal group lacks a matching shadow-group record.
- **Important symbols/configuration:**  
  - No `users` entry exists, while `users` does exist in `/etc/group` (core condition of this test).  
  - Most groups have `*::` (disabled/locked group password, empty admins/members).  
  - `crontab:x::` and `Debian-exim:x::` use `x` in password field, showing mixed fixture values.
- **Dependencies:** Must be interpreted alongside `/etc/group`; absence/presence matching by group name is the key dependency.
- **Integration role:** Forces `gpasswd` into “no shadow-group entry for target group” code path for member-list change operations.
- **Risks:**  
  - Behavior may differ by build/runtime policy: auto-create missing gshadow entry vs fail.  
  - Mixed password-field markers (`*`, `x`) can expose parser/validation differences.
- **Study notes:** The test’s name is directly reflected here: the target group is intentionally missing from `/etc/gshadow`.

### `config/etc/passwd`
- **Purpose:** Account database fixture ensuring user identities referenced by group membership are resolvable.
- **Important symbols/configuration:**  
  - `foo:x:1000:1000:::/bin/false` provides the user `foo`.  
  - `bin:x:2:2:...` provides user `bin`, which is also listed in `users` members.  
  - System/service users are included for realistic baseline.
- **Dependencies:** Cross-file linkage with `/etc/group` member lists and primary GID assignments.
- **Integration role:** Prevents false negatives from unknown usernames during `gpasswd` membership handling.
- **Risks:**  
  - Shell/login flags (`/bin/false`, `/bin/sh`) are mostly irrelevant here but can affect broader test harness behavior if reused.  
  - UID/GID collisions would be risky; none are apparent in this snippet.
- **Study notes:** Validates that membership edits target existing principals, isolating the test to group/shadow-group consistency logic.

### `config/etc/shadow`
- **Purpose:** Password-shadow fixture for accounts; mostly background context for a `gpasswd` group-membership test.
- **Important symbols/configuration:**  
  - Service accounts mostly use `*` (non-login), while `Debian-exim` and `foo` use `!` (locked).  
  - Root has a hash entry; aging fields are populated.
- **Dependencies:** Tied to `/etc/passwd` usernames; not directly tied to `/etc/group` membership logic.
- **Integration role:** Completes a realistic NSS/auth fileset so test environment resembles a real system.
- **Risks:**  
  - If test harness accidentally invokes user-auth logic, lock/hash states could influence side effects.  
  - Stale/legacy hash formats may matter only in unrelated auth tests.
- **Study notes:** For this work item, `/etc/shadow` is supportive fixture data; the primary behavioral trigger remains the `/etc/group` vs `/etc/gshadow` mismatch for `users`.

