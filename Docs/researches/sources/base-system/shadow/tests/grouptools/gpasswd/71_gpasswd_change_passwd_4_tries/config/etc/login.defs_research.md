# Research: sources/base-system/shadow/tests/grouptools/gpasswd/71_gpasswd_change_passwd_4_tries/config/etc/login.defs

Source group: `group-006007-fb4375b900c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database for the `gpasswd` test fixture `71_gpasswd_change_passwd_4_tries`.
- **Important symbols/config:** Standard system groups plus test-specific `foo:x:1000:`. `users` group exists (`gid 100`) and is later linked to `myuser` via `gshadow`.
- **Dependencies:** Must stay consistent with `passwd`/`gshadow` group names and GIDs.
- **Integration role:** Provides the public group map that `gpasswd` updates while changing group passwords/members.
- **Risks:** Name/GID mismatch with `gshadow` can make behavior look like `gpasswd` bugs when fixture integrity is actually broken.
- **Study notes:** `foo` is the likely target test group; many default groups are noise but useful for realism.

### `config/etc/gshadow`
- **Purpose:** Secure group database fixture for group passwords/admin/member lists.
- **Important symbols/config:** `foo:*::` (no group password, no admins/members), `users:*:myuser:` (admin/member state for a non-target group), `crontab:x::` and `Debian-exim:x::` use `x` marker.
- **Dependencies:** Must align with `group` entries by group name; consumed by `gpasswd`.
- **Integration role:** Primary file impacted by `gpasswd` password-change logic and retry behavior.
- **Risks:** Mixed lock markers (`*`, `x`) may produce different semantics across tooling/build configs if parser assumptions differ.
- **Study notes:** For a “4 tries” scenario, this file is the key state artifact to diff before/after failed/successful password entry attempts.

### `config/etc/login.defs`
- **Purpose:** Shadow/login configuration fixture controlling fallback auth/account behavior in the test environment.
- **Important symbols/config:** `LOGIN_RETRIES 4` is the central knob matching test name; also `PASS_*`, `UMASK`, `UID/GID_MIN/MAX`, `ENV_PATH`.
- **Dependencies:** Read by shadow utilities and potentially overridden by PAM in real systems (explicitly documented in file comments).
- **Integration role:** Sets retry policy baseline so `gpasswd`/auth prompts can be validated against exactly 4 attempts.
- **Risks:** If PAM config is active in the harness, `LOGIN_RETRIES` may be ignored, causing flaky/false-negative expectations.
- **Study notes:** Comments explicitly warn about PAM override; this is likely intentional test context and should be checked in harness setup.

### `config/etc/passwd`
- **Purpose:** User account fixture for the same test scenario.
- **Important symbols/config:** Test actors include `foo:x:1000:1000:::/bin/false` and `myuser:x:1001:1000:::/bin/bash`; `myuser` primary GID is `1000` (group `foo`).
- **Dependencies:** Username linkage to `shadow`; GID linkage to `group`.
- **Integration role:** Defines identities that can invoke/own group operations in tests.
- **Risks:** `foo` user and `foo` group sharing numeric 1000 is valid but easy to misread during debugging.
- **Study notes:** `myuser` appears intended as an interactive principal; `/bin/bash` vs `/bin/false` distinctions likely matter for test execution paths.

### `config/etc/shadow`
- **Purpose:** Secure password-aging/auth fixture for users.
- **Important symbols/config:** `myuser::...` has an empty password field; `foo:!` is locked; root has a hash; most system users locked with `*`.
- **Dependencies:** Must match usernames in `passwd`; interacts with auth logic used during `gpasswd` prompts.
- **Integration role:** Determines whether test users can authenticate during group password change attempts.
- **Risks:** Empty password for `myuser` can alter prompt/verification flow depending on PAM or utility behavior, affecting retry-count expectations.
- **Study notes:** For debugging retry logic, confirm which account is used and whether empty-password auth is permitted in the harness.

