# Research: sources/base-system/shadow/tests/failures/useradd/05_useradd_rename_passwd_failure/config/etc/login.defs

Source group: `group-005479-500d1a2bbe28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `useradd` failure scenario, supplying canonical system groups and fixed GIDs.
- **Important symbols/configuration:** Standard low-numbered groups (`root`, `daemon`, `tty`, `sudo`, etc.), `users:x:100`, `nogroup:x:65534`, plus service groups like `crontab:101` and `Debian-exim:102`.
- **Dependencies:** Must stay consistent with `/etc/gshadow` (same group names) and with `/etc/passwd` primary GIDs for account entries.
- **Integration role:** `useradd`/`usermod` resolution of primary/supplementary groups depends on this map during rename/update flows.
- **Risks:** Name or GID drift against `gshadow` or `passwd` can cause test failure for the wrong reason (fixture inconsistency rather than rename-path behavior).
- **Study notes:** This file has no member lists populated; tests likely focus on account-record mutation semantics, not supplemental membership propagation.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for `/etc/group`, enabling locked/admin/member metadata checks in the same failure case.
- **Important symbols/configuration:** Most entries use `*` (locked), while `crontab` and `Debian-exim` use `x`; all admin/member fields are empty.
- **Dependencies:** One-to-one name alignment with `/etc/group` is required; tooling may update both files atomically.
- **Integration role:** Exercises whether account/group maintenance paths respect shadow-group state when user operations partially fail.
- **Risks:** If a group exists in one file but not the other, behavior may shift to validation errors, masking intended passwd-rename failure behavior.
- **Study notes:** Empty admin/member columns reduce confounders; fixture isolates structural consistency over policy complexity.

### `config/etc/login.defs`
- **Purpose:** Global policy fixture for shadow utilities in this test directory, providing deterministic defaults for `useradd` behavior.
- **Important symbols/configuration:** `MAIL_DIR=/var/mail`, `UID_MIN=1000`, `UID_MAX=60000`, `GID_MIN=100`, `GID_MAX=60000`, `PASS_*` aging defaults, `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`.
- **Dependencies:** Consumed by shadow tools (`useradd`, `userdel`, etc.); interacts with passwd/shadow generation choices during account creation/rename flows.
- **Integration role:** Defines allocation and policy baseline so failure reproduction is not dependent on host distro defaults.
- **Risks:** Policy keys can change semantics across shadow versions; obsolete/ignored fields may produce warnings but should not alter core rename-failure intent.
- **Study notes:** Heavy comments indicate Debian-style template; for this case, UID/GID ranges and user-group behavior are the likely impactful knobs.

### `config/etc/passwd`
- **Purpose:** Account database fixture representing pre-operation state before the tested failure path.
- **Important symbols/configuration:** System/service users only; no regular UID>=1000 user present. Key entries include `root`, `nobody`, `Debian-exim`; shells and homes are conventional.
- **Dependencies:** UID/GID references must match `/etc/group`; password placeholder field (`x`) defers secrets to `/etc/shadow`.
- **Integration role:** Primary target for rename/update attempts by user-management tooling; test name suggests a failure during passwd-file rename/commit phase.
- **Risks:** Any mismatch with `/etc/shadow` usernames or ordering assumptions can trigger unrelated parse/sync failures.
- **Study notes:** Absence of a normal user suggests the test likely creates/modifies one during execution, then forces failure on commit path handling.

### `config/etc/shadow`
- **Purpose:** Secret/aging companion fixture for `/etc/passwd`, required for authenticated account metadata consistency in test runs.
- **Important symbols/configuration:** `root` has hashed password, most system users are locked with `*`, `Debian-exim` locked with `!`; aging fields mostly `12977:0:99999:7`.
- **Dependencies:** Username set must match `/etc/passwd`; tools may require synchronized rewrites between passwd and shadow on account mutations.
- **Integration role:** Validates whether failure handling around passwd rename avoids corrupting or desynchronizing shadow state.
- **Risks:** Desync between passwd/shadow entries can cause hard failures and obscure the intended rename-failure assertion.
- **Study notes:** Uniform aging values simplify diffing after test execution; lock markers help avoid auth-path side effects.

