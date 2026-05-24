# Research: sources/base-system/shadow/tests/grouptools/gpasswd/18_gpasswd_change_member_list-no_gshadow_file/config/etc/gshadow

Source group: `group-005815-892257713cef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
Defines baseline group database for a `gpasswd` test case focused on member-list changes when `gshadow` is absent/unusable.

**Important symbols/config**
- Canonical `name:x:GID:members` structure.
- Key test target: `users:x:100:foo,bin` (pre-seeded member list).
- Supporting account/group for mutation checks: `foo:x:1000:`.
- Large set of standard system groups to keep fixture realistic and avoid edge effects from minimal DBs.

**Dependencies**
- Parsed by libc/NSS group APIs and shadow-utils group handling in `gpasswd`.
- Must align with `passwd` identities (`foo`, `bin`) for valid member references.

**Integration role**
Primary source of group membership truth in this scenario; likely used to verify whether `gpasswd` can update members without relying on `gshadow`.

**Risks**
- Nonexistent member references would invalidate assertions (not present here).
- Drift with paired fixture files (`passwd`, `gshadow`) can cause false failures.
- Duplicate GID semantics are not exercised; this fixture keeps IDs mostly clean.

**Study notes**
- `users` group is the main assertion surface.
- Presence of many system groups suggests the test wants realistic parser behavior, not synthetic minimal cases.

---

### `config/etc/gshadow`
**Purpose**
Shadow-group fixture corresponding to `group`, carrying admin/member fields and password markers.

**Important symbols/config**
- Format: `name:passwd:admins:members`.
- `users:*::foo,bin` mirrors `group` membership.
- Most entries use `*` (locked/disabled group password); `crontab` and `Debian-exim` use `x`.

**Dependencies**
- Consumed by shadow-utils when `gshadow` is present.
- Cross-checked against `group` entries by tools that enforce consistency.

**Integration role**
Reference parity file for normal operation; in this test family (`no_gshadow_file`), it likely represents the file that is removed/withheld to force fallback behavior.

**Risks**
- Test naming vs file presence can confuse readers unless harness setup is known.
- `group`/`gshadow` mismatch would change `gpasswd` behavior and test intent.

**Study notes**
- Mirror of `users` membership is intentional baseline before mutation.
- The fixture implies the test likely validates behavior difference between dual-file mode and group-only mode.

---

### `config/etc/passwd`
**Purpose**
User account fixture backing group-member resolution and identity existence checks.

**Important symbols/config**
- Critical principals:
  - `foo:x:1000:1000:::/bin/false`
  - `bin:x:2:2:bin:/bin:/bin/sh`
- System accounts included for realistic `/etc/passwd` shape.
- `Debian-exim` and `nobody` present to match other fixture files.

**Dependencies**
- `gpasswd` and libc account lookups use this for name-to-UID/GID mapping.
- Must remain consistent with `group`/`gshadow` member names.

**Integration role**
Ensures member names in the `users` group correspond to actual passwd entries, preventing test noise from invalid users.

**Risks**
- If `foo`/`bin` were missing or renamed, member-list tests could fail for wrong reason.
- Shell/login fields are mostly irrelevant here but still potential accidental coupling in broader harness logic.

**Study notes**
- `foo` appears purpose-built for mutation tests (non-login shell, isolated UID/GID 1000).

---

### `config/etc/shadow`
**Purpose**
Password-shadow fixture for account completeness in a chrooted/integration-style shadow-utils test environment.

**Important symbols/config**
- Standard `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has a real hash; most system users are locked with `*`.
- `Debian-exim` and `foo` use `!` (disabled password).

**Dependencies**
- Read by authentication/account-management paths; often required by tools expecting coherent `/etc` state.
- Should align 1:1 with `passwd` usernames.

**Integration role**
Not the primary target for `gpasswd` membership logic, but supports a complete and consistent account database so tests isolate group-tool behavior.

**Risks**
- Credential-format quirks are likely out of scope but can still break setup validation in strict environments.
- Username drift against `passwd` can introduce unrelated fixture failures.

**Study notes**
- This file mainly stabilizes environment realism; no direct group-member assertions appear to depend on password aging fields.

