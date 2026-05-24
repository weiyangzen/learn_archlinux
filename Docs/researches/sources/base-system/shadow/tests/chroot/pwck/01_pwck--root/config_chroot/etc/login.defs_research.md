# Research: sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config_chroot/etc/login.defs

Source group: `group-004732-f87bbea8fe9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `etc/group`
**Purpose**
- Baseline group database for `pwck` chroot test data (`01_pwck--root`), modeling a Debian-like system plus test users.

**Important symbols / configuration**
- Standard system groups (`root`, `daemon`, `tty`, `sudo`, etc.) with low GIDs.
- Custom/test entries: `myuser:x:424242:` and `nogroup:x:65534:`.
- Password field is `x` for all entries (shadowed group passwords expected in `gshadow`).

**Dependencies**
- Must align with [`etc/gshadow`](#etcgshadow) by group name.
- Primary GIDs referenced by [`etc/passwd`](#etcpasswd) should exist here (or intentionally violate expectations for test coverage).

**Integration role**
- Supplies group namespace and GID resolution for passwd consistency checks inside the chroot.

**Risks / notable test angles**
- No explicit groups for GIDs `424243`/`424244` used by `testsuite` users in passwd (likely intentional inconsistency target).
- `sync` user maps to GID `65534` (`nogroup`) rather than a `sync` group, which can trigger/report edge-case behavior depending on checker strictness.

**Study notes**
- Compare with `passwd` primary GIDs to identify expected warnings vs accepted Debian-style patterns.

---

### `etc/gshadow`
**Purpose**
- Shadowed group metadata paired with `group`, used to validate secure group password/admin/member fields.

**Important symbols / configuration**
- Format is `group:passwd:admins:members`.
- Most entries use `*` (locked/disabled group password).
- `crontab`, `Debian-exim`, `myuser` use `x` in password field with empty admin/member lists.

**Dependencies**
- One-to-one name alignment expected with [`etc/group`](#etcgroup).

**Integration role**
- Enables group/password consistency checks during `pwck`-related test runs in the chroot fixture.

**Risks / notable test angles**
- Mixed `*` vs `x` password tokens may be used to test parser/validator handling.
- Empty admin/member lists everywhere keep focus on structural consistency rather than membership logic.

**Study notes**
- Validate whether tool treats `x` in `gshadow` as normal, warning, or error in this fixture context.

---

### `etc/login.defs`
**Purpose**
- Global shadow/login defaults included in chroot fixture so account tools have a realistic policy environment.

**Important symbols / configuration**
- Required path/mail defaults present: `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`.
- Security/logging knobs: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`.
- Account defaults: `UMASK 022`, `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
- UID/GID allocation windows: `UID_MIN/GID_MIN 1000`, max `60000`.
- `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`, `TTYGROUP tty`, `TTYPERM 0600`.

**Dependencies**
- Read by shadow utilities (not all fields used by every command; many are PAM-obsoleted as comments note).

**Integration role**
- Provides deterministic defaults so tests don’t fail due to missing required defs or environment assumptions.

**Risks / notable test angles**
- Contains many legacy/obsoleted options in comments; parsing should ignore comments cleanly.
- Old defaults (e.g., permissive max password age, `UMASK 022`) are functional but not hardened.

**Study notes**
- For `pwck`-focused analysis, treat this mostly as supporting config completeness, not the primary inconsistency source.

---

### `etc/passwd`
**Purpose**
- Primary account database under test; likely the main source of intentional `pwck` findings.

**Important symbols / configuration**
- Standard system users plus `myuser` and test identities.
- `myuser:x:424242:424242::/home/:/bin/sh` aligns with custom group.
- Three test entries are key:
  - `testsuite::424243:424243::/home:/bin/bash`
  - `testsuite::424244:424244::/home:/bin/bash` (duplicate username)
  - `testsuite1::424243:424243::/home:/bin/bash` (UID reuse with first testsuite)
- Empty password fields for test users (`::`), with no matching shadow entries.

**Dependencies**
- Username/password policy coupling with [`etc/shadow`](#etcshadow).
- GID/name mapping with [`etc/group`](#etcgroup).

**Integration role**
- Drives user-account consistency checks (duplicate names, missing shadow entries, UID/GID anomalies).

**Risks / notable test angles**
- Duplicate login name (`testsuite`) is a strong integrity violation.
- Missing shadow entries for test users should trigger pwck diagnostics.
- Non-unique UID `424243` across different names tests account-identity ambiguity handling.

**Study notes**
- This file likely encodes expected negative cases for the test case; preserve exact ordering/content when reproducing.

---

### `etc/shadow`
**Purpose**
- Secure password/aging database paired with passwd entries.

**Important symbols / configuration**
- Root and `myuser` have MD5-style hashes (`$1$...`).
- System accounts mostly `*` (disabled login), `Debian-exim` uses `!` (locked).
- Aging fields commonly `:12977/12991:0:99999:7:::` pattern.

**Dependencies**
- Should have one entry per passwd user name for strict consistency.

**Integration role**
- Used by pwck to validate passwd-shadow synchronization and password field correctness.

**Risks / notable test angles**
- No entries for `testsuite`, duplicate `testsuite`, or `testsuite1` from passwd: expected mismatch findings.
- MD5 hash format is legacy/weak by modern standards, but likely intentional fixture data.

**Study notes**
- Cross-check missing-name set against passwd to infer expected pwck error outputs for this test case.

