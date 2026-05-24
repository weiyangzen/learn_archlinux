# Research: sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/config/etc/login.defs

Source group: `group-006004-5d1e1d586156`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `gpasswd` test case; defines group names, GIDs, and visible membership list.
- **Important symbols/config**:
  - `foo:x:1000:` creates target-like non-system group `foo` (GID 1000).
  - `users:x:100:` exists but has no member list here.
  - Most entries use `x` in password field (shadowed group password model).
- **Dependencies**:
  - Must stay coherent with `/etc/gshadow` for same group names.
  - Primary group linkage depends on `/etc/passwd` GID fields (not only member list in this file).
- **Integration role**:
  - Supplies public group DB for `gpasswd`/NSS lookup during test execution.
  - Works with `/etc/passwd` where `foo` and `myuser` both have primary GID `1000`.
- **Risks/edge cases**:
  - Membership can appear “missing” here while still effective via primary GID in `/etc/passwd`.
  - Drift vs `/etc/gshadow` can cause test failures or ambiguous behavior.
- **Study notes**:
  - In this fixture, direct member lists are sparse; identity relationships are mostly via GID mapping and gshadow admin/member fields.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/config/etc/gshadow`
- **Purpose**: Secure group database fixture for `gpasswd` behavior (group password/admin/member control).
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - `users:*:myuser:` makes `myuser` a **group admin** of `users`.
  - `foo:*::` has no admins/members configured.
  - Most groups use `*` (group password disabled/locked for normal use in practice).
- **Dependencies**:
  - Must align group names with `/etc/group`.
  - `myuser` account must exist in `/etc/passwd`/`/etc/shadow`.
- **Integration role**:
  - Core authz data for non-root `gpasswd` operations (especially admin path).
  - Likely central to this “3 tries” scenario by controlling who can attempt group password changes.
- **Risks/edge cases**:
  - Admin/member mismatch with `/etc/group` can produce confusing test outcomes.
  - If test actor is not `myuser` (or root), permissions may differ from expected.
- **Study notes**:
  - The only explicit delegated privilege here is `myuser` on `users`; that is probably intentional test setup.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/config/etc/login.defs`
- **Purpose**: Shadow suite runtime policy fixture; provides defaults that may influence `gpasswd` behavior.
- **Important symbols/config**:
  - `LOGIN_RETRIES 4` present.
  - `SYSLOG_SG_ENAB yes` may affect logging for `sg/newgrp` paths.
  - `PASS_CHANGE_TRIES` appears only in **obsoleted-by-PAM** commented section (inactive).
  - UID/GID ranges: `UID_MIN 1000`, `GID_MIN 1000`.
- **Dependencies**:
  - Consumed by shadow tools (`gpasswd`, `passwd`, etc.) as configuration input.
  - Real behavior may still be overridden by PAM in normal systems (commented in file).
- **Integration role**:
  - Provides deterministic policy backdrop for test harness; prevents host defaults from leaking into test.
- **Risks/edge cases**:
  - Because many knobs are PAM-obsoleted, test behavior can diverge if harness accidentally uses host PAM stack.
  - Retry semantics in this test may be tool-internal, not driven by `PASS_CHANGE_TRIES` (not active here).
- **Study notes**:
  - For this case name (“3 tries”), inspect test script expectations rather than assuming `login.defs` directly sets the count.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/config/etc/passwd`
- **Purpose**: User account fixture for the test environment.
- **Important symbols/config**:
  - `foo:x:1000:1000:::/bin/false` and `myuser:x:1001:1000:::/bin/bash`.
  - `myuser` primary GID is `1000` (`foo` group).
  - Service/system accounts mostly non-login shells (`/bin/sh` or `/bin/false`).
- **Dependencies**:
  - Password state in `/etc/shadow`.
  - Group mapping in `/etc/group`/`/etc/gshadow`.
- **Integration role**:
  - Defines runnable principal (`myuser`) that can execute `gpasswd` in tests.
  - Links identities to group IDs used by group fixtures.
- **Risks/edge cases**:
  - `myuser` has login shell and is a group admin in gshadow; if test isolation is weak, privilege path may be broader than intended.
  - Empty GECOS/home fields for custom users can affect unrelated tooling but likely irrelevant here.
- **Study notes**:
  - Primary-group relationship (`gid=1000`) is significant even without explicit member entries in `/etc/group`.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/70_gpasswd_change_passwd_3_tries/config/etc/shadow`
- **Purpose**: Secure password-aging fixture for user authentication in the test sandbox.
- **Important symbols/config**:
  - `myuser::12977:0:99999:7:::` has **empty password field**.
  - `foo:!:` and `Debian-exim:!:` are locked.
  - `root` has an old-style `$1$...` MD5 hash (test data, not production guidance).
- **Dependencies**:
  - Paired with `/etc/passwd` user list/order.
  - Authentication behavior depends on PAM/tool invocation mode in harness.
- **Integration role**:
  - Controls whether test users can authenticate when `gpasswd` prompts for credentials.
  - Supports retry-path testing by establishing known account password states.
- **Risks/edge cases**:
  - Empty password for `myuser` can allow passwordless auth in some configurations; this can alter retry-flow expectations.
  - Locked accounts (`!`/`*`) must remain consistent with intended non-login actors.
- **Study notes**:
  - For retry-focused assertions, verify whether failures come from bad group-password confirmation flow vs account-auth failure path.

