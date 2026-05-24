# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/config/etc/gshadow

Source group: `group-005711-d7183b7c3170`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/config/etc/group)

- **Purpose**: Baseline `/etc/group` dataset for the `chgpasswd` test fixture; defines group names, GIDs, and member lists used during test execution.
- **Important symbols/configuration**:
  - Format is `group_name:password_placeholder:gid:members`.
  - Most groups use `x` in field 2 (placeholder, with secure group password data expected in `/etc/gshadow`).
  - Includes key system groups plus `crontab` (GID 101) and `Debian-exim` (GID 102).
  - Member lists are empty for all entries in this fixture.
- **Dependencies**:
  - Must align with `/etc/gshadow` group names.
  - GIDs should remain coherent with primary GIDs referenced in `/etc/passwd`.
- **Integration role**:
  - Provides the non-secret group catalog that `grouptools/chgpasswd` operates against.
  - Used with `gshadow` to validate group password update behavior without ambiguous group membership noise.
- **Risks**:
  - Any mismatch with `gshadow` (missing group, reordered assumptions, GID drift) can cause test failures unrelated to hashing logic.
  - Empty member fields reduce coverage for membership-side effects.
- **Study notes**:
  - For `chgpasswd`, focus on how this public group table pairs with secret/lock state in `gshadow`, not on user login passwords.

### FILE: [sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/config/etc/gshadow)

- **Purpose**: Secure group database fixture for the same test; this is the primary target surface for group password changes.
- **Important symbols/configuration**:
  - Format is `group_name:password_or_lock:admins:members`.
  - Most groups use `*` (non-usable/locked password state).
  - `crontab` and `Debian-exim` use `x` in the password field (distinct placeholder state from `*`).
  - Admin/member columns are empty throughout.
- **Dependencies**:
  - Must stay in one-to-one name alignment with `/etc/group`.
  - Behavior under test likely depends on shadow hashing policy elsewhere in test configs (not shown in this chunk).
- **Integration role**:
  - Canonical storage for group password hashes/locks that `chgpasswd` modifies and verifies.
  - Enables assertions about algorithm/round handling by inspecting resulting password field mutations.
- **Risks**:
  - Mixed initial states (`*` vs `x`) can introduce branchy behavior in parser/update logic.
  - If test assertions assume uniform starting state, this fixture can expose brittle expectations.
- **Study notes**:
  - Track per-group second-field transitions before/after test run; that is the highest-signal artifact for this case.

### FILE: [sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/config/etc/passwd)

- **Purpose**: Baseline user account registry for fixture completeness and UID/GID resolution.
- **Important symbols/configuration**:
  - Format is `user:passwd_placeholder:uid:gid:gecos:home:shell`.
  - System/service users dominate; only `root` has interactive shell (`/bin/bash`).
  - `Debian-exim` uses `/bin/false`; `nobody` uses UID/GID `65534`.
- **Dependencies**:
  - Primary GIDs should map to entries in `/etc/group`.
  - Password placeholders (`x`) imply actual credential state in `/etc/shadow`.
- **Integration role**:
  - Supports account/group consistency for tools that consult NSS-style local files during test setup.
  - Not the direct password-hash target for `grouptools/chgpasswd`, but prevents unrelated identity resolution failures.
- **Risks**:
  - Incomplete user/group coherence can produce false negatives in grouptools tests.
  - Minimal user set may not cover edge cases around non-system users or supplementary memberships.
- **Study notes**:
  - Treat this as scaffolding data; inspect only when a grouptools failure hints at UID/GID lookup issues.

### FILE: [sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/config/etc/shadow)

- **Purpose**: Secure user password/aging fixture paired with `/etc/passwd`; mainly environmental context for account tools.
- **Important symbols/configuration**:
  - Format is `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has `$1$...` hash (MD5-crypt marker), many service users use `*` (locked/non-login), `Debian-exim` uses `!` (locked).
  - Aging values are mostly `12977/12991`, `min=0`, `max=99999`, `warn=7`.
- **Dependencies**:
  - Name alignment required with `/etc/passwd`.
  - Hash algorithm policy for this file is separate from group password hashing in `gshadow`.
- **Integration role**:
  - Provides stable auth/account-aging context so grouptools tests run in a realistic `/etc` dataset.
  - Helps ensure no accidental user-password-path regressions while testing group-password behavior.
- **Risks**:
  - Presence of MD5-style root hash can confuse readers in a test named for SHA256 rounds unless scope is kept clear.
  - Lock marker diversity (`*` vs `!`) may trigger different code paths if user-account tools are invoked.
- **Study notes**:
  - For this work item, interpret `/etc/shadow` as background fixture data; primary assertions should remain on group password handling (`group` + `gshadow`).

