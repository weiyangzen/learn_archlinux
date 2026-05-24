# Research: sources/base-system/shadow/tests/grouptools/gpasswd/60_gpasswd_add_long_user_to_group/config/etc/gshadow

Source group: `group-005974-531ee410a941`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for `gpasswd` test `60_gpasswd_add_long_user_to_group`.
- **Important symbols/config:** Standard system groups plus `useruseruseruseruseruseruseruser:x:1000:` (long group name, GID 1000, empty member list). Group passwords mostly `x` (shadowed).
- **Dependencies:** Must align with `passwd` (primary GID mappings) and `gshadow` (same group names/order expected by tools/parsers).
- **Integration role:** Input state before test action; `gpasswd` likely mutates a target group member list and test checks resulting `/etc/group` + `/etc/gshadow`.
- **Risks:**  
  - Name-length edge case (long user/group identifier) can expose truncation or buffer bugs.  
  - Any UID/GID/name mismatch with sibling fixtures can cause false failures unrelated to `gpasswd`.
- **Study notes:** Fixture resembles Debian-like defaults, giving realistic noise so the long-name case is tested in a non-minimal environment.

### `config/etc/gshadow`
- **Purpose:** Shadow group database companion to `group` fixture.
- **Important symbols/config:** Same group set, mostly `*` locked entries; `crontab` and `Debian-exim` use `x`; long-name group exists as `useruseruseruseruseruseruseruser:*::`.
- **Dependencies:** Coupled 1:1 with `/etc/group` group names; `gpasswd` updates often require synchronized edits in both files.
- **Integration role:** Validates that member/admin changes for long usernames are propagated to shadow-group metadata, not just plain group file.
- **Risks:** Divergence from `/etc/group` can break parser behavior or produce misleading test outcomes.
- **Study notes:** Empty admin/member fields (`::`) provide clean baseline to detect exact additions made by the test.

### `config/etc/passwd`
- **Purpose:** User account fixture containing the long username account.
- **Important symbols/config:** `useruseruseruseruseruseruseruser:x:1000:1000:::/bin/false` (long login, UID/GID 1000, disabled shell). Includes common system/service accounts.
- **Dependencies:**  
  - Must match `/etc/shadow` login names.  
  - GID 1000 must exist in `/etc/group`.
- **Integration role:** Ensures `gpasswd` can resolve the long username as an existing user before adding to group membership.
- **Risks:** If username exists in group files but not here, test may fail at user lookup rather than membership handling.
- **Study notes:** Empty GECOS/home fields reduce irrelevant variability; shell `/bin/false` indicates non-login test account.

### `config/etc/shadow`
- **Purpose:** Shadow password fixture backing `/etc/passwd`.
- **Important symbols/config:** Long user present as `useruseruseruseruseruseruseruser:!:...` (locked password); most system accounts `*`; root has an actual hash.
- **Dependencies:** Strict name parity with `/etc/passwd`; aging fields in standard `lastchg:min:max:warn` layout.
- **Integration role:** Completes account database realism so account existence/locking state is valid during `gpasswd` operations.
- **Risks:** If shadow entry missing for long user, tools that validate shadow consistency may fail before target behavior is exercised.
- **Study notes:** Lock markers (`!`/`*`) keep authentication out of scope, isolating group-management behavior.

