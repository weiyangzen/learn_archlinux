# Research: sources/base-system/shadow/tests/newusers/40_update_password_encrypted/config/etc/gshadow

Source group: `group-006746-e931b278aad9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/40_update_password_encrypted/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `newusers` test case `40_update_password_encrypted`.
- **Important symbols/config**
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with expected GIDs.
  - `foo:x:65535:foo` is the key test group entry (high GID, member `foo`).
  - Password field is `x`, meaning group secrets are delegated to `/etc/gshadow`.
- **Dependencies**
  - Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role**
  - Provides group database context while `newusers` updates user credentials; ensures existing user/group namespace is realistic.
- **Risks**
  - `foo` exists here but no matching `foo` entry in provided `gshadow`; if mismatch is not intentional, tools may warn/fail depending on strictness.
- **Study notes**
  - Verify whether this fixture intentionally tests tolerance for partial `group`/`gshadow` desynchronization.

---

### FILE: `sources/base-system/shadow/tests/newusers/40_update_password_encrypted/config/etc/gshadow`

- **Purpose**: Baseline `/etc/gshadow` fixture paired with `group`.
- **Important symbols/config**
  - Most entries use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x` in password slot (unusual vs `*`, likely fixture-specific).
  - Admin/member lists are empty (`::`).
- **Dependencies**
  - Expected to mirror group names in `/etc/group`.
- **Integration role**
  - Supplies secure-group side of NSS data while `newusers` operation runs.
- **Risks**
  - Missing `foo` entry while `group` contains `foo`; potential integrity edge case.
- **Study notes**
  - Check test harness expectations: whether it validates `grpck`-style consistency or only user password update behavior.

---

### FILE: `sources/base-system/shadow/tests/newusers/40_update_password_encrypted/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture defining users before `newusers` update.
- **Important symbols/config**
  - `foo:x:65535:65535:User Foo - Gecos Field::/bin/sh` is the target account candidate.
  - Password field is `x`, so real password data must be in `/etc/shadow`.
  - System/service users and shells are realistic (`/bin/false` for `Debian-exim`, etc.).
- **Dependencies**
  - UID/GID mapping must align with `/etc/group`.
  - Account names must align with `/etc/shadow`.
- **Integration role**
  - Establishes preexisting user records so test can verify password update (not just creation).
- **Risks**
  - `foo` uses UID/GID `65535` (boundary-like value); some tooling treats this specially.
- **Study notes**
  - Confirm expected behavior for updating an existing high-UID account and preserving non-password fields.

---

### FILE: `sources/base-system/shadow/tests/newusers/40_update_password_encrypted/config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture containing actual encrypted password state.
- **Important symbols/config**
  - Most service users are locked (`*`), `Debian-exim` is `!`.
  - `foo:eKzSSVkXDoVUM:13906:0:99999:7:::` is the critical entry.
  - `eKzSSVkXDoVUM` looks like a legacy 13-char `crypt` hash (inference), fitting an “already encrypted password” scenario.
- **Dependencies**
  - Usernames must match `/etc/passwd`; password field semantics are consumed by `newusers`/PAM-shadow logic.
- **Integration role**
  - Core verification target for this test: `newusers` should update encrypted password material correctly for existing user `foo`.
- **Risks**
  - Legacy hash formats can trigger algorithm-policy differences across libc/crypto configs.
  - Date/aging fields are static fixture values; accidental mutation can cause fragile assertions.
- **Study notes**
  - Track exactly what assertion the test makes: replacement of hash value, preservation of aging fields, and no collateral changes to other accounts.

