# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/04_chgpasswd_no_gshadow_entry/config/etc/login.defs

Source group: `group-005666-848b49febb02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Primary group database fixture for `chgpasswd` test case `04_chgpasswd_no_gshadow_entry`.
- Defines system groups with classic Debian-like IDs and empty member lists.

**Important symbols/configuration**
- Format is `group:passwd:gid:members`.
- Most entries use `x` in passwd field (shadowed group password model).
- Includes `nogroup:x:65534:`.

**Dependencies**
- Must align with `gshadow` for group names when secure group data exists.
- GIDs are referenced by `passwd` (for example `nobody` uses GID `65534`).

**Integration role**
- This is the source of truth for group existence during the test.
- The key condition appears to be that `nogroup` exists here but has no corresponding `gshadow` entry.

**Risks**
- Cross-file drift can invalidate test intent.
- If harness assumes strict `group`/`gshadow` parity, behavior may vary by implementation.

**Study notes**
- `nogroup` is the likely trigger for “no gshadow entry” behavior.

---

### `config/etc/gshadow`
**Purpose**
- Secure group database fixture paired with `group` for `chgpasswd` behavior under partial metadata.

**Important symbols/configuration**
- Format is `group:passwd:admins:members`.
- Most passwd fields are `*` (locked/no usable group password), with empty admin/member lists.
- `crontab` and `Debian-exim` use `x` instead of `*`.
- `nogroup` is absent.

**Dependencies**
- Name-level linkage with `group`.
- Consumed by group-management tools (`chgpasswd`, `gpasswd`) when present.

**Integration role**
- Encodes the test’s missing-entry condition: one group from `group` does not exist in `gshadow`.

**Risks**
- Mixed passwd markers (`*` vs `x`) may influence tool-specific update logic.
- Missing entry behavior can differ across shadow versions if not normalized by test harness.

**Study notes**
- Validate expected outcome specifically for the absent group entry path (create, skip, or error).

---

### `config/etc/login.defs`
**Purpose**
- Global shadow/login policy fixture used by account/group tooling during test execution.

**Important symbols/configuration**
- `MAIL_DIR /var/mail`, logging toggles, PATH defaults.
- UID/GID allocation ranges: `UID_MIN 1000`, `GID_MIN 100`.
- Password aging defaults (`PASS_MAX_DAYS 99999`, etc.).
- `ENCRYPT_METHOD DES` is explicitly set.

**Dependencies**
- Parsed by shadow utilities at runtime.
- Interacts with PAM-era behavior (many options marked obsolete/by-PAM).

**Integration role**
- Provides deterministic policy environment so `chgpasswd` behavior is not host-dependent.

**Risks**
- `ENCRYPT_METHOD DES` is cryptographically weak (acceptable for fixture, unsafe for real systems).
- Some options are legacy/ignored depending on build/PAM integration, which can reduce portability of expectations.

**Study notes**
- For this test, policy file is likely incidental but stabilizes tool defaults and warning behavior.

---

### `config/etc/passwd`
**Purpose**
- User account fixture providing UID/GID mappings and shell/home metadata.

**Important symbols/configuration**
- Format `user:x:uid:gid:gecos:home:shell`.
- System-style accounts only; no normal interactive users.
- `nobody` uses `gid 65534`, linking to `nogroup` in `group`.

**Dependencies**
- GIDs must exist in `group`.
- Password auth state is delegated to `shadow`.

**Integration role**
- Supports consistency of identity database during group-password operations.
- Ensures `nogroup` is referenced by at least one account (`nobody`), making missing `gshadow` entry more realistic.

**Risks**
- Inconsistent UID/GID/name mappings across fixtures can mask or confound group-tool failures.

**Study notes**
- Presence of `/bin/false` for `Debian-exim` and many `/bin/sh` system users reflects a minimal, non-login-focused test base.

---

### `config/etc/shadow`
**Purpose**
- Secure password-aging fixture corresponding to `passwd`.

**Important symbols/configuration**
- Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an actual hash (`$1$...` MD5-crypt style); many service users are locked with `*`; `Debian-exim` uses `!`.
- Aging fields are consistent (`0:99999:7`) across most entries.

**Dependencies**
- Entry names must match `passwd`.
- Password format/aging interpretation depends on shadow library/tooling.

**Integration role**
- Completes the account database so group-tool tests run in a realistic NSS/shadow context without auth-related side effects.

**Risks**
- Legacy hash formats and lock markers may trigger warnings under stricter modern policies.
- Any mismatch with `passwd` would cause unrelated failures.

**Study notes**
- This file is mostly environmental scaffolding; the core test condition is in `group` vs `gshadow` parity.

