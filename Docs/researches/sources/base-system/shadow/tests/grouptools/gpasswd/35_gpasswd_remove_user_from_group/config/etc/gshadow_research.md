# Research: sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/config/etc/gshadow

Source group: `group-005875-34bf3b4861a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/config/etc/group`
- **Purpose:** Primary group membership fixture for the `gpasswd` test case that removes a user from a group.
- **Important symbols/configuration:** `users:x:100:foo,root` and `daemon:x:1:foo` are the key memberships containing `foo`; `foo:x:1000:` defines a dedicated `foo` group with no members.
- **Dependencies:** Must stay consistent with `gshadow` group names/member lists and with `passwd` account names (`foo`, `root`).
- **Integration role:** `gpasswd` updates this file when dropping a member; test assertions likely diff this file (and `gshadow`) before/after command execution.
- **Risks:** Inconsistency with `gshadow` can hide or misattribute failures; multiple memberships for `foo` can make expected-output checks ambiguous if target group is not explicit.
- **Study notes:** Focus on member-list parsing/editing (`foo,root` ordering, delimiter handling, empty member field behavior).

### `sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/config/etc/gshadow`
- **Purpose:** Secure-group companion fixture to `/etc/group` for the same removal scenario.
- **Important symbols/configuration:** `users:*::foo,root` and `daemon:*::foo` mirror group memberships from `/etc/group`; password/admin fields are mostly `*` or `x`, with empty admin lists.
- **Dependencies:** Strong 1:1 dependency on `/etc/group` entries for name and member coherence.
- **Integration role:** `gpasswd` should mutate member lists here in lockstep with `/etc/group`; tests can validate synchronization behavior.
- **Risks:** Divergence between `group` and `gshadow` member sets is a high-value failure mode; password-field heterogeneity (`*` vs `x`) may affect edge-path parsing.
- **Study notes:** Verify whether the test checks only membership removal or also exact preservation of non-member fields.

### `sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/config/etc/passwd`
- **Purpose:** Account database fixture providing user identities referenced by group membership files.
- **Important symbols/configuration:** Includes `root` and `foo` accounts; `foo:x:1000:1000:::/bin/false` is present and valid for membership resolution.
- **Dependencies:** Supplies canonical usernames used in `/etc/group` and `/etc/gshadow`; aligns with `/etc/shadow` entries.
- **Integration role:** Enables `gpasswd`/libshadow lookup of account existence during membership edits.
- **Risks:** Missing or mismatched user records would change failure semantics (invalid user vs successful membership edit).
- **Study notes:** For this case, account shell/home values are likely irrelevant; username/UID presence is what matters.

### `sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture backing `/etc/passwd` identities in the isolated test environment.
- **Important symbols/configuration:** Most system accounts are locked (`*`), while `Debian-exim` and `foo` use `!`; root has a hash.
- **Dependencies:** Must match usernames from `/etc/passwd`; not directly tied to member lists but required for a realistic shadow-enabled account set.
- **Integration role:** Provides complete NSS/shadow context so `gpasswd` runs against a standard-like account database layout.
- **Risks:** Authentication state differences (`*` vs `!`) could affect tests only if command path enforces auth checks; otherwise mostly inert.
- **Study notes:** Prioritize group/gshadow diffs for this scenario; shadow aging fields are likely incidental unless the harness invokes privileged checks.

