# Research: sources/base-system/shadow/tests/grouptools/gpasswd/21_gpasswd_change_passwd-root-no_gshadow_file/config/etc/login.defs

Source group: `group-005825-fbdea4ec8e80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`
**Purpose**
Defines primary group database for the test fixture used by `gpasswd` behavior checks.

**Important symbols/configuration**
- Standard system groups (`root`, `daemon`, `sudo`, etc.) with fixed low GIDs.
- `users:x:100:foo` makes `foo` a supplementary member of `users`.
- `foo:x:1000:` defines the user-private group for account `foo`.
- Group password field is mostly `x`, meaning real group auth data is expected in `gshadow`.

**Dependencies**
- Coupled to `/etc/passwd` for user existence and primary GID mapping.
- Coupled to `/etc/gshadow` for secure group password/admin/member shadow fields.

**Integration role**
Acts as the visible group map that `gpasswd` will read/update; membership and group identity outcomes are validated against this file.

**Risks**
- Name/fixture mismatch risk: test directory says “no_gshadow_file” but a `gshadow` fixture is present; behavior depends on harness setup, not this file alone.
- Inconsistent membership between `group` and `gshadow` can cause ambiguous expected results.

**Study notes**
- Key cases to track in this fixture: target group `foo` and member relationship via `users`.

---

### FILE: `config/etc/gshadow`
**Purpose**
Provides secure/shadowed group metadata for the same fixture.

**Important symbols/configuration**
- Most groups: `*` in password field (locked/no group password login).
- `crontab` and `Debian-exim` use `x` here, unlike most entries.
- No explicit admin/member lists populated (`::` tail in all entries).
- Entry exists for `foo`.

**Dependencies**
- Must stay aligned with `/etc/group` group names.
- Read by `gpasswd` for password/admin/member operations.

**Integration role**
If present at runtime, `gpasswd` typically prefers `gshadow` for protected group operations and mirrors/validates against `group`.

**Risks**
- `x` vs `*` heterogeneity may exercise edge parsing paths.
- Empty member/admin lists can diverge from `/etc/group` supplementary membership expectations.

**Study notes**
- For a “no gshadow” scenario, confirm whether harness deletes/renames this file before invoking `gpasswd`.

---

### FILE: `config/etc/login.defs`
**Purpose**
Global shadow/login tool defaults used by many account-management utilities in the fixture environment.

**Important symbols/configuration**
- Identity ranges: `UID_MIN/GID_MIN=1000`, `UID_MAX/GID_MAX=60000`.
- Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
- Logging/su behavior enabled (`SYSLOG_SU_ENAB`, `SYSLOG_SG_ENAB`).
- `USERGROUPS_ENAB yes` and standard `ENV_PATH`/`ENV_SUPATH`.

**Dependencies**
- Parsed by shadow suite tools (`useradd`, `login`-adjacent utilities; possibly indirectly by test helpers).
- Interacts conceptually with PAM, with many options marked obsolete-by-PAM.

**Integration role**
Mostly environmental baseline; may not be central to `gpasswd` password-change logic, but keeps fixture realistic and deterministic.

**Risks**
- Broad config file can introduce incidental behavior if test harness invokes additional tools.
- Obsolete keys are present as comments only, but real runs depend on parser tolerance.

**Study notes**
- Nothing here directly encodes group-password policy; likely low-impact for this specific `gpasswd` case.

---

### FILE: `config/etc/passwd`
**Purpose**
User account database fixture aligned to the group/shadow data.

**Important symbols/configuration**
- `root` is active shell account (`/bin/bash`), UID/GID 0.
- `foo:x:1000:1000:::/bin/false` is a non-login test user with matching private GID 1000.
- Service accounts and `nobody` included to mimic a Debian-like baseline.

**Dependencies**
- Must align with `/etc/group` primary GIDs and usernames.
- Password hashes/status are in `/etc/shadow`.

**Integration role**
Supplies principal identities that `gpasswd` membership and permission checks rely on (notably `root` and `foo`).

**Risks**
- `foo` non-login shell can affect tests that assume interactive auth paths.
- Any UID/GID mismatch against `group` would invalidate fixture semantics.

**Study notes**
- `foo` appears intentionally constrained (`/bin/false`, locked password in shadow) to isolate group-tool behavior from login behavior.

---

### FILE: `config/etc/shadow`
**Purpose**
Secure password/aging database paired with `passwd` entries.

**Important symbols/configuration**
- `root` has an MD5-style hash (`$1$...`), not locked.
- Most system users are `*` (disabled password auth).
- `Debian-exim` and `foo` use `!` (locked).
- Aging fields are uniform (`:12977/12991:0:99999:7` pattern).

**Dependencies**
- Must match usernames in `/etc/passwd`.
- Auth state can affect `gpasswd` flows that request user authentication vs privileged execution.

**Integration role**
Defines whether non-root actor credentials are usable during group password change tests; root remains operable.

**Risks**
- Legacy MD5 hash for root is weak cryptographically (acceptable in test fixtures, risky in real systems).
- Locked `foo` means tests involving `foo` password prompts must not assume successful auth.

**Study notes**
- Combined with `passwd`, this strongly suggests privileged-path (`root`) testing rather than normal-user auth-path testing.

