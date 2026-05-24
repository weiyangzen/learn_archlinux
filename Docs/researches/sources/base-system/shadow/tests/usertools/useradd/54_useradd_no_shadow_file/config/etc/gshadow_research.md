# Research: sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/config/etc/gshadow

Source group: `group-007910-58f2b3b16c33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/config/etc/group`

- **Purpose:** Baseline `/etc/group` fixture for a `useradd` test scenario, defining system and service groups with fixed GIDs.
- **Important symbols/configuration:** `name:x:GID:members` format; notable groups include `root(0)`, `shadow(42)`, `users(100)`, `nogroup(65534)`, plus service groups like `www-data`, `crontab`, `Debian-exim`.
- **Dependencies:** Must stay aligned with `/etc/gshadow` (same group names) and `/etc/passwd` (primary GIDs referenced there should exist here).
- **Integration role:** Provides canonical group namespace so `useradd` behavior can be validated against realistic distro-like IDs and reserved ranges.
- **Risks:** Drift between group/gshadow entries can cause parser or account-management failures; changing numeric GIDs can invalidate test expectations.
- **Study notes:** This is a Debian-style seed set, useful for testing collisions, default-group selection, and behavior around low/system vs regular UID/GID spaces.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/config/etc/gshadow`

- **Purpose:** Companion secure-group database fixture for `/etc/group`.
- **Important symbols/configuration:** `group:passwd:admins:members`; mostly `*` (no valid group password), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Must mirror `/etc/group` one-for-one by group name to avoid inconsistency in shadow-utils operations.
- **Integration role:** Lets tests exercise paths that read/update secure group metadata while `useradd` modifies account state.
- **Risks:** Missing or extra group lines relative to `/etc/group` can break tooling assumptions; semantics of `*` vs `x` matter for auth behavior.
- **Study notes:** The empty admin/member fields keep focus on account creation logic rather than supplementary membership management.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/config/etc/passwd`

- **Purpose:** Baseline `/etc/passwd` fixture of system/service accounts for `useradd` tests.
- **Important symbols/configuration:** `user:x:UID:GID:gecos:home:shell`; password field is `x` (delegated to `/etc/shadow`), includes key accounts like `root`, `daemon`, `www-data`, `nobody`, `Debian-exim`.
- **Dependencies:** Primary GIDs must exist in `/etc/group`; usernames should have corresponding `/etc/shadow` records when shadow auth is enabled.
- **Integration role:** Establishes existing UID/name space so tests can validate new-user allocation and collision handling.
- **Risks:** UID/GID or shell/home edits can change account classification (system vs login-capable) and alter `useradd` outcomes.
- **Study notes:** Mix of login-disabled shells (`/bin/false`) and standard shells is useful for verifying non-interactive service-account conventions.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/config/etc/shadow`

- **Purpose:** Secure password-aging fixture corresponding to `/etc/passwd`.
- **Important symbols/configuration:** `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), most system users use `*`, `Debian-exim` uses `!` (locked).
- **Dependencies:** Username set should match `/etc/passwd`; `passwd` entries with `x` rely on this file for auth data.
- **Integration role:** Provides baseline shadow state for tests that mutate account creation behavior; despite test name `no_shadow_file`, this likely serves as a starting fixture before runtime removal/absence handling.
- **Risks:** Realistic hash material in fixtures can be a security hygiene concern if reused outside tests; aging fields can subtly affect login-policy code paths.
- **Study notes:** Distinguishing `*` vs `!` vs real hash is important when reasoning about account lock/auth semantics in shadow-utils tests.

