# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/config/etc/gshadow

Source group: `group-007575-a0e415b87cd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/config/etc/group`
**Purpose**: Baseline `/etc/group` fixture for a `chpasswd` PAM test case; provides deterministic group database state while testing error handling for missing password input.

**Important symbols/configuration**:  
- Standard Unix group format: `name:x:GID:members`.  
- Mostly empty member lists; includes system and service groups (`shadow`, `sudo`, `www-data`, `Debian-exim`, etc.).  
- GID mapping is Debian-like and must align with `passwd` primary GIDs.

**Dependencies**:  
- Coupled with `passwd` (user primary GID resolution).  
- Coupled with `gshadow` (same group names expected).  
- Read by NSS/libc and shadow tools during account/group validation paths.

**Integration role**:  
- Supports realistic account database context so `chpasswd` failure is attributable to input error (“no password”), not missing group metadata.

**Risks**:  
- Drift between `group` and `gshadow` names can cause unrelated failures.  
- GID mismatches with `passwd` can produce misleading test behavior.

**Study notes**:  
- Verify one-to-one group-name coverage against `gshadow`.  
- Confirm all `passwd` primary GIDs exist here.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/config/etc/gshadow`
**Purpose**: Companion secure group database fixture for the same test scenario.

**Important symbols/configuration**:  
- Format: `group:password:admins:members`.  
- Most entries use `*` (no valid group password).  
- `crontab` and `Debian-exim` use `x`, indicating password data delegation/placeholder semantics.

**Dependencies**:  
- Must stay name-synchronized with `/etc/group`.  
- Used by group-management paths that may be touched indirectly by PAM/shadow utilities.

**Integration role**:  
- Ensures complete group backend exists, preventing test pollution from incomplete security database files.

**Risks**:  
- Inconsistent password markers (`*` vs `x`) may matter if test harness unexpectedly exercises group-password logic.  
- Missing entries relative to `group` can trigger lookup errors unrelated to `chpasswd`.

**Study notes**:  
- Check exact group list parity with `/etc/group`.  
- Note that this case is not testing group auth, so values mostly serve fixture completeness.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/config/etc/passwd`
**Purpose**: User account fixture for `chpasswd` PAM error-path testing.

**Important symbols/configuration**:  
- Format: `user:x:UID:GID:GECOS:home:shell`.  
- Password field `x` indicates hashed credentials live in `/etc/shadow`.  
- Includes `root`, system/service users, `nobody`, and `Debian-exim`; most service shells are `/bin/sh`, exim is `/bin/false`.

**Dependencies**:  
- Requires matching `shadow` entries for each listed user.  
- GIDs depend on `/etc/group` definitions.  
- Consumed by `chpasswd` target-user resolution and PAM/account stack interactions.

**Integration role**:  
- Provides realistic target namespace for password-change attempts, isolating expected failure to malformed input lacking password data.

**Risks**:  
- User list mismatch with `shadow` causes false negatives/alternate errors.  
- Shell/home values are likely non-critical here but malformed fields could break parser assumptions.

**Study notes**:  
- Verify every username appears in `shadow`.  
- Confirm fixture does not accidentally include the specific malformed input account unless intended by test harness.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/config/etc/shadow`
**Purpose**: Secure password-aging fixture backing `passwd` entries for the error test.

**Important symbols/configuration**:  
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.  
- `root` has an MD5-crypt hash (`$1$...`), others mostly `*` (locked/no login), `Debian-exim` has `!` (locked).  
- Aging fields are populated (`min=0`, `max=99999`, `warn=7`) for consistent policy defaults.

**Dependencies**:  
- Must align user-for-user with `/etc/passwd`.  
- Parsed by shadow library and used by `chpasswd` during update/validation and PAM integration.

**Integration role**:  
- Supplies valid credential backend so the tested failure path (“no password provided”) is not confounded by missing shadow state.

**Risks**:  
- Any missing/misaligned user entry can convert expected input error into lookup/update errors.  
- Legacy hash style for `root` is test-fixture acceptable but could be flagged by stricter modern policy if policy checks are enabled.

**Study notes**:  
- Confirm username parity with `passwd` and stable field counts per line.  
- Distinguish lock markers: `*` and `!` can trigger different semantics in some tooling paths.

