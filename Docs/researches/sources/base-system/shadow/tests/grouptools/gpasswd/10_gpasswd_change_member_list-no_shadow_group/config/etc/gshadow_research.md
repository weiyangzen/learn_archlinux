# Research: sources/base-system/shadow/tests/grouptools/gpasswd/10_gpasswd_change_member_list-no_shadow_group/config/etc/gshadow

Source group: `group-005783-863731c7178b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`
- **Purpose:** Primary group database fixture for the `gpasswd` test case `10_gpasswd_change_member_list-no_shadow_group`.
- **Key configuration/symbols:**
  - `users:password:100:bin` is the focal record: non-`x` group password and existing member `bin`.
  - `foo:x:1000:` provides a normal non-system group tied to user `foo`.
  - Most other entries are standard Debian-style system groups.
- **Dependencies:** Must align with `passwd` usernames (notably `bin`, `foo`) and mostly with `gshadow` group names.
- **Integration role:** Supplies the mutable source that `gpasswd` updates when member list changes; this file is critical when shadow-group metadata is missing.
- **Risks/edge cases:** `users` exists here but not in `gshadow`, so tools that assume strict parity may behave differently; plaintext-like group password field is intentional test data, not secure baseline.
- **Study notes:** This fixture appears designed to validate fallback/update behavior in `/etc/group` when no matching shadow-group entry exists.

### FILE: `config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `group` for the same `gpasswd` test.
- **Key configuration/symbols:**
  - Most groups are present with `*` or `x` password markers.
  - **Notably missing:** `users` group entry (the test’s core condition).
  - `foo:*::` exists, confirming not all non-system groups are omitted.
- **Dependencies:** Expected to correspond to `group` for normal operation; deliberate mismatch (`users` absent) is the scenario under test.
- **Integration role:** Exercises `gpasswd` behavior when shadow-group metadata is incomplete/inconsistent.
- **Risks/edge cases:** Missing `gshadow` entry can trigger fallback paths, error handling, or auto-creation logic depending on implementation.
- **Study notes:** The absence of `users` here is the strongest signal that this case targets “no shadow group entry” handling during member-list modification.

### FILE: `config/etc/passwd`
- **Purpose:** User account fixture backing group-member validity checks.
- **Key configuration/symbols:**
  - Contains `bin` user (member referenced by `users` group in `group`).
  - Contains `foo` user/group-id pair (`uid/gid 1000`) to represent a regular account.
  - Standard system accounts provide realistic baseline noise.
- **Dependencies:** Must stay consistent with `group` membership references and with `shadow` account rows.
- **Integration role:** Lets `gpasswd`/group tools resolve whether target members exist as valid users.
- **Risks/edge cases:** If a group member in `group` lacks a matching passwd entry, test outcomes could shift from shadow-group logic to user-validation failure.
- **Study notes:** Presence of `bin` is important; it prevents false negatives unrelated to the missing `gshadow` entry.

### FILE: `config/etc/shadow`
- **Purpose:** Shadow password fixture complementing `passwd`; mostly locked/system-style entries.
- **Key configuration/symbols:**
  - `root` has a real hash; many system users use `*`; `Debian-exim` and `foo` use `!` (locked).
  - Aging fields are populated uniformly (`...:0:99999:7...`) for deterministic parsing.
- **Dependencies:** One-to-one username correspondence with `passwd` is required for account database consistency.
- **Integration role:** Secondary for this specific `gpasswd` case, but keeps the test environment realistic and internally coherent.
- **Risks/edge cases:** Password/lock states are likely irrelevant to member-list editing, but malformed shadow rows would destabilize unrelated account lookups.
- **Study notes:** This file mainly stabilizes the fixture set; the primary test signal remains the `group` vs `gshadow` mismatch for `users`.

