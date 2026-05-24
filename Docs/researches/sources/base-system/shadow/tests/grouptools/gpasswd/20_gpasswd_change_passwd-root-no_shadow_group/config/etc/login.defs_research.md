# Research: sources/base-system/shadow/tests/grouptools/gpasswd/20_gpasswd_change_passwd-root-no_shadow_group/config/etc/login.defs

Source group: `group-005822-5b7eb9ada4d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `config/etc/group`
**Purpose**
Defines group database entries for the test environment used by `gpasswd`.

**Important symbols/configuration**
- Standard system groups plus test user group:
  - `users:x:100:foo`
  - `foo:x:1000:`
- Group password field is `x` (delegated to `/etc/gshadow` when present).

**Dependencies**
- Maps to users from `/etc/passwd` (`foo` exists with primary GID 1000, and is supplementary member of `users` here).
- Expected to pair with `/etc/gshadow`; mismatch is intentional in this case (see below).

**Integration role**
- Central input for `gpasswd` group lookup and membership update behavior.
- The case name (`no_shadow_group`) aligns with `users` existing here but missing in `gshadow`.

**Risks**
- Divergence from `gshadow` can trigger fallback/edge behavior in grouptools.
- Duplicate semantic meaning (`foo` user vs `foo` group name) can confuse assertions if tests are not explicit.

**Study notes**
- This file is likely the primary trigger for the scenario under test: group present in `/etc/group` but absent from `/etc/gshadow`.

---

## FILE: `config/etc/gshadow`
**Purpose**
Defines secure group metadata (password/admin/member fields) for groups in the test fixture.

**Important symbols/configuration**
- Most groups have locked password `*`.
- `crontab` and `Debian-exim` use `x` in password field.
- `foo:*::` exists.
- `users` entry is **absent** (key condition for “no_shadow_group”).

**Dependencies**
- Intended companion to `/etc/group`.
- Read by `gpasswd` for group password/admin/member operations.

**Integration role**
- Creates inconsistency condition used to validate how `gpasswd` behaves when target group metadata is missing from `gshadow`.

**Risks**
- Missing `users` shadow entry may cause tool-specific behavior:
  - error path,
  - auto-create entry,
  - or fallback to `/etc/group` only.
- Behavior may vary by shadow version/build options.

**Study notes**
- Confirm test assertions around creation/rejection of missing `gshadow` entries and privilege handling for `root`.

---

## FILE: `config/etc/login.defs`
**Purpose**
Global shadow/login policy config included in fixture to provide deterministic defaults.

**Important symbols/configuration**
- Authentication/logging:
  - `FAILLOG_ENAB yes`
  - `SYSLOG_SU_ENAB yes`
  - `SYSLOG_SG_ENAB yes`
- Password aging defaults:
  - `PASS_MAX_DAYS 99999`
  - `PASS_MIN_DAYS 0`
  - `PASS_WARN_AGE 7`
- UID/GID allocation ranges:
  - `UID_MIN 1000`, `UID_MAX 60000`
  - `GID_MIN 1000`, `GID_MAX 60000`
- Environment defaults:
  - `ENV_SUPATH`, `ENV_PATH`
- `USERGROUPS_ENAB yes`

**Dependencies**
- Consumed by shadow utilities (including grouptools context) for defaults/fallbacks.
- Coexists with PAM-managed behavior (many options marked obsolete-by-PAM in comments).

**Integration role**
- Mostly baseline environment; not the direct mismatch trigger, but stabilizes utility behavior across tests.

**Risks**
- Some options may be ignored depending on PAM/tool build, reducing portability of expectations.
- Historical/legacy comments indicate mixed relevance across versions.

**Study notes**
- For this test, likely secondary; useful mainly to ensure consistent runtime policy defaults.

---

## FILE: `config/etc/passwd`
**Purpose**
User account database for test identities referenced by group files.

**Important symbols/configuration**
- `root` account present with shell `/bin/bash`.
- Test principal `foo:x:1000:1000:::/bin/false`.
- System/service accounts included for realistic baseline.

**Dependencies**
- UID/GID linkage with `/etc/group` and `/etc/gshadow`.
- Password hashes are delegated to `/etc/shadow` (`x` in second field).

**Integration role**
- Provides user existence for membership semantics (e.g., `foo` in `users` group).
- Enables root-driven operations expected by test name (`...root...`).

**Risks**
- `foo` has `/bin/false`; interactive login irrelevant, but account validity for membership ops still matters.
- If tests assume writable home/shell behavior, this fixture would not support it.

**Study notes**
- The key relationship is identity existence, not authentication flow.

---

## FILE: `config/etc/shadow`
**Purpose**
Secure password/aging database for users in the fixture.

**Important symbols/configuration**
- `root` has an MD5-hash-style password entry (`$1$...`).
- Most system accounts are locked with `*`.
- `Debian-exim` and `foo` are locked with `!`.
- Aging fields align with `login.defs` defaults (`0:99999:7` pattern).

**Dependencies**
- Paired with `/etc/passwd` (same usernames).
- Indirectly relevant to privilege/auth checks when invoking `gpasswd`.

**Integration role**
- Supports authenticated root context and realistic account states during group password operations.

**Risks**
- Legacy hash format for root may differ from modern defaults; version-specific auth behavior can differ.
- Locked non-root accounts prevent accidental side-paths in tests, which is usually desirable.

**Study notes**
- For this case, user password state is mostly background context; the primary test edge is group vs gshadow inconsistency.

