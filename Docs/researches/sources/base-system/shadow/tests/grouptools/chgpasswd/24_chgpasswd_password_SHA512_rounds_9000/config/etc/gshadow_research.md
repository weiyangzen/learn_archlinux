# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/24_chgpasswd_password_SHA512_rounds_9000/config/etc/gshadow

Source group: `group-005723-6901626acc87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/24_chgpasswd_password_SHA512_rounds_9000/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `chgpasswd` grouptools test scenario.
- **Important configuration/symbols**:
  - Standard 4-field group format: `name:passwd_placeholder:gid:members`.
  - Broad set of system groups plus `crontab` (GID 101) and `Debian-exim` (GID 102).
  - Most entries use `x` in field 2, indicating group secret is expected in `/etc/gshadow`.
- **Dependencies**:
  - Must stay aligned with `/etc/gshadow` group names.
  - GIDs should align with primary GIDs referenced in `/etc/passwd`.
- **Integration role**:
  - Input state for group database parsing and rewrite by `chgpasswd` test flow.
  - Likely paired with test input that updates one or more group passwords using SHA-512 with rounds=9000.
- **Risks**:
  - Any name/GID mismatch with `gshadow` or `passwd` can produce false failures unrelated to hashing logic.
  - Empty member lists mean membership behavior is mostly out-of-scope in this fixture.
- **Study notes**:
  - Verify post-test whether targeted group entries keep `x` here while encrypted group passwords change only in `gshadow`.

---

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/24_chgpasswd_password_SHA512_rounds_9000/config/etc/gshadow`

- **Purpose**: Secure group database fixture where encrypted group passwords are stored/updated.
- **Important configuration/symbols**:
  - 4-field format: `group:passwd:admins:members`.
  - Most groups have `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` in password field (not a hash-looking value), which is atypical in real systems but valid as test data.
- **Dependencies**:
  - One-to-one group name correspondence with `/etc/group`.
  - Consumed by grouptools code paths that implement algorithm selection and rounds handling.
- **Integration role**:
  - Primary artifact expected to change in this test family (`chgpasswd` modifies group secrets here).
- **Risks**:
  - Nonstandard starter values (`x`) may mask assumptions if code expects `*`/`!`/hash formats.
  - If tests assert exact hash prefixes/round metadata, platform crypto backend differences can affect outcomes.
- **Study notes**:
  - For SHA-512 rounds=9000, expected outputs usually include `$6$rounds=9000$...`.
  - Confirm only intended groups are rewritten and admin/member fields remain untouched.

---

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/24_chgpasswd_password_SHA512_rounds_9000/config/etc/passwd`

- **Purpose**: Minimal account database fixture to provide a coherent NSS-style environment for the test sandbox.
- **Important configuration/symbols**:
  - 7-field format: `user:x:uid:gid:gecos:home:shell`.
  - Mostly system users; no broad interactive user population.
  - Primary GIDs map to groups defined in `/etc/group`.
- **Dependencies**:
  - Consistency with `/etc/group` (primary group IDs).
  - Typically required by shadow-utils test harness even when testing group-password behavior.
- **Integration role**:
  - Context file; likely not the direct target of `chgpasswd` updates.
- **Risks**:
  - Inconsistent UID/GID mappings could cause setup/tool failures that look unrelated to password-hash logic.
- **Study notes**:
  - Unless test explicitly touches account records, this file should remain unchanged after execution.

---

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/24_chgpasswd_password_SHA512_rounds_9000/config/etc/shadow`

- **Purpose**: Secure user password fixture accompanying `/etc/passwd` in the test environment.
- **Important configuration/symbols**:
  - 9-field shadow format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` currently has an MD5-style hash (`$1$...`), while most system accounts are locked (`*`) and `Debian-exim` is `!`.
- **Dependencies**:
  - Must match usernames from `/etc/passwd`.
  - Parsed by shared shadow-utils library code, even if current test focuses on group passwords.
- **Integration role**:
  - Supporting fixture for complete account DB presence; generally not the primary mutation target in `chgpasswd` group tests.
- **Risks**:
  - Test name indicates SHA-512 rounds for group passwords; presence of an MD5 user hash can confuse readers but is likely intentional pre-state.
- **Study notes**:
  - Check whether this file is expected to remain byte-identical post-test; if changed, that may indicate unintended side effects.

