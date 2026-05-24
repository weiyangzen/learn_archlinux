# Research: sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/config/etc/gshadow

Source group: `group-005448-3fa6eef4cb7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/config/etc/group`

- **Purpose**: Test fixture for `/etc/group` in a `pwconv` failure scenario (`05_pwconv_time_0`), providing group membership and GID mapping inputs.
- **Important symbols/config**:
  - Canonical group format: `name:x:GID:members`.
  - Service/system groups plus user-defined group `foo:x:1000:`.
  - Membership examples used for cross-file checks: `adm` includes `foo`, `lp` includes `foo,root`, `users` includes `foo`.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs (e.g., `foo` user uses GID `1000`, matching group `foo`).
  - Should be compared with `/etc/gshadow` for admin/member parity.
- **Integration role**: Baseline group database consumed by shadow utilities; used with `gshadow` to validate merge/sync behavior under failure-focused test conditions.
- **Risks**:
  - Deliberate inconsistencies vs `gshadow` can trigger expected failures but may obscure unrelated regressions.
  - Legacy distro-specific group set can make assumptions brittle if test harness expects different defaults.
- **Study notes**:
  - `users:x:100:foo` exists while `foo` also has its own private group `1000` (mixed shared/private-group model).
  - Several groups have empty member lists in `group` but non-empty admin/member fields in `gshadow`.

---

### FILE: `sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture for the same failure case, used to test reconciliation with `/etc/group`.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Password markers vary (`*`, `x`) for specific groups (`crontab`, `Debian-exim`), which may be significant for conversion logic.
  - Intentional field population differences: e.g., `tty:*::foo` while `group` has no `tty` members; `fax`/`cdrom` include both admin/member `foo`.
- **Dependencies**:
  - Strongly coupled to `/etc/group`; same group name set is expected.
  - Parsed by tools handling shadowed group security semantics.
- **Integration role**: Exercises edge handling where membership/admin data diverges from non-shadow group file.
- **Risks**:
  - Mismatched membership/admin data can cause tool-specific conflict paths; good for failure tests, risky if reused as “normal” fixture.
  - Mixed password token usage (`*` vs `x`) may behave differently across implementations.
- **Study notes**:
  - `users:*::` conflicts with `/etc/group` (`users` has member `foo`), likely intentional.
  - `foo:*::` exists and matches group presence in `/etc/group`.

---

### FILE: `sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/config/etc/passwd`

- **Purpose**: Primary account database fixture containing placeholder or legacy password field values before/alongside shadow data.
- **Important symbols/config**:
  - Format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Most accounts use `*` in passwd field (disabled/placeholder), but `foo` uses literal `abc` (non-shadow style password field).
  - `foo:abc:1000:1000::/nonexistent:/bin/sh` is likely the key trigger entry.
- **Dependencies**:
  - Cross-checks with `/etc/shadow` for password migration/synchronization by `pwconv`.
  - GIDs map back to `/etc/group` (notably GID `1000` for `foo`).
- **Integration role**: Input state for conversion logic; likely represents a malformed/inconsistent precondition for failure testing.
- **Risks**:
  - Plaintext-like passwd token (`abc`) can intentionally violate expected hardened states.
  - Service-account-heavy fixture may hide issues specific to interactive-user accounts.
- **Study notes**:
  - Includes both locked/system-style users and one custom user `foo`, suggesting targeted edge-case around user conversion.
  - `Debian-exim` shell `/bin/false` and many service shells `/bin/sh` reflect Debian-like baseline fixture.

---

### FILE: `sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/config/etc/shadow`

- **Purpose**: Secure password aging/auth fixture paired with `passwd` for `pwconv` failure behavior validation.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - `root` has real hash and `lastchg=12991`; most accounts use `*`; `Debian-exim` and `foo` use `!` (locked).
  - Aging defaults mostly `0:99999:7`, with empty trailing fields.
- **Dependencies**:
  - Must correspond 1:1 with `/etc/passwd` usernames.
  - `pwconv` logic depends on whether passwd file’s 2nd field and shadow file’s hash/lock markers agree.
- **Integration role**: Provides the post-shadow authority that should supersede passwd-field credentials, central to testing conversion conflict/failure paths.
- **Risks**:
  - `foo` mismatch is strong: `passwd` has `abc`, `shadow` has `!`; behavior may vary by implementation/version if conflict resolution changes.
  - Date values are fixed historical day counts; time-related tests may be sensitive to interpretation and timezone-independent day math.
- **Study notes**:
  - Case name `time_0` plus explicit day values suggests this fixture participates in a time-handling edge path.
  - Consistent locked/system entries reduce noise, isolating `foo` and marker discrepancies as likely focal points.

