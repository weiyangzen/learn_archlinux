# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/login.defs

Source group: `group-005209-edb0eecd9281`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/group`
- **Purpose:** Group database fixture for a failure-oriented `chpasswd` PAM test case.
- **Important symbols/config:**
  - Standard system groups (`root`, `daemon`, `tty`, etc.) plus test-relevant regular groups (`users`, `foo`).
  - `foo:x:1000:` aligns with test user UID/GID namespace.
  - Uses classic `/etc/group` format: `name:passwd_placeholder:gid:members`.
- **Dependencies:** Must stay consistent with [`passwd`](sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/passwd) and [`gshadow`](sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/gshadow) for group names/GIDs.
- **Integration role:** Provides group resolution context while password update logic runs; helps ensure failures are isolated to password file handling, not identity lookup.
- **Risks:** Any mismatch with `passwd`/`gshadow` can turn an intended rename/write failure test into a generic account/group parsing failure.
- **Study notes:** `foo` is likely the primary mutable test principal; watch for UID/GID coupling (`1000`).

### FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/gshadow`
- **Purpose:** Secure group database counterpart to `/etc/group` in the same fixture.
- **Important symbols/config:**
  - Mostly `*` (locked/no group password), with `crontab` and `Debian-exim` using `x`.
  - Entry structure `group:passwd:admins:members` is present but admin/member lists are empty.
  - Contains `foo:*::` matching `/etc/group`.
- **Dependencies:** Must track group names exactly from [`group`](sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/group).
- **Integration role:** Completes NSS/shadow group state so PAM/shadow tools operate in a realistic filesystem snapshot.
- **Risks:** Inconsistent auth markers (`*` vs `x`) are intentional-looking legacy realism, but accidental edits may change behavior in parser or policy checks.
- **Study notes:** This file is likely not the direct failure trigger; it stabilizes environment fidelity.

### FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/login.defs`
- **Purpose:** Baseline `shadow`/login policy config used by the fixture so `chpasswd` and related tools run with deterministic defaults.
- **Important symbols/config:**
  - Password aging: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - ID ranges: `UID_MIN 1000`, `GID_MIN 100`.
  - Environment paths: `ENV_SUPATH`, `ENV_PATH`.
  - Logging/retry behavior: `FAILLOG_ENAB yes`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`.
  - `USERGROUPS_ENAB yes` and multiple PAM-obsoleted notes indicate Debian-style defaults.
- **Dependencies:** Consumed by shadow utilities (`chpasswd`, `useradd`, etc.); PAM stack may override parts, per comments.
- **Integration role:** Ensures test run has expected policy knobs and avoids host-environment leakage.
- **Risks:** If host/test harness ignores this file path and reads real `/etc/login.defs`, failure semantics may drift.
- **Study notes:** For this specific rename-failure scenario, `login.defs` is mostly ambient config, not likely the fault injection mechanism.

### FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/passwd`
- **Purpose:** Primary account database fixture for the failure test.
- **Important symbols/config:**
  - System accounts plus test users:
    - `foo:x:1000:1000:::/bin/false` (likely mutation target).
    - `nobody:foo:65534:65534:...` unusual second field (`foo`) instead of `x/*/!`.
  - Mostly non-login shells for service users.
- **Dependencies:** Must align with [`shadow`](sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/shadow) for account presence and with [`group`](sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/group) for GIDs.
- **Integration role:** Defines which accounts `chpasswd` can resolve/update during encrypted password input (`-e`) flows.
- **Risks:**
  - Nonstandard `nobody` password field may intentionally exercise parser/edge behavior.
  - Divergence from `shadow` (missing accounts) would cause lookup errors unrelated to rename failure.
- **Study notes:** `foo` appears as the controlled non-root account and should be tracked across passwd/shadow/group files in assertions.

### FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/shadow`
- **Purpose:** Secure password database fixture central to `chpasswd -e` behavior.
- **Important symbols/config:**
  - `root` has an MD5-crypt style hash (`$1$...`), others mostly `*` or `!` (locked/no login).
  - `foo:!:` indicates locked password before test mutation.
  - Standard aging fields populated (`lastchg`, `min`, `max`, `warn`).
- **Dependencies:** Must mirror account names in [`passwd`](sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config/etc/passwd).
- **Integration role:** Likely the direct write target for `chpasswd -e`; rename-failure scenario probably validates safe failure handling when replacing updated credential file.
- **Risks:**
  - Hash format choices can affect compatibility across libc/crypt backends.
  - If lock markers (`!`, `*`) are changed, test preconditions for account state may break.
- **Study notes:** This is the highest-sensitivity file in this work item; failure-path assertions should verify no partial/unsafe state after simulated rename failure.

