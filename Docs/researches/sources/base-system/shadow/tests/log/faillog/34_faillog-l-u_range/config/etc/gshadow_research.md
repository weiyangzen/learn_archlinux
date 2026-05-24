# Research: sources/base-system/shadow/tests/log/faillog/34_faillog-l-u_range/config/etc/gshadow

Source group: `group-006426-8aaeac3849a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Group database fixture for `shadow` test `faillog/34_faillog-l-u_range`, defining GID map and supplementary memberships used during faillog user-range filtering.

**Important symbols/configuration**
- Standard system groups (`root`, `daemon`, `adm`, `users`, `nogroup`, etc.) plus test-local group `foo:x:1000:`.
- Memberships for target test users are explicit: `foo` appears in `adm`, `lp`, `fax`, `floppy`, `users`; `root` appears in multiple admin-like groups.
- GID spread includes low system IDs and higher IDs (`100`, `101`, `102`, `1000`, `65534`), useful for boundary/range behavior.

**Dependencies**
- Parsed jointly with `/etc/passwd` (primary GIDs) and `/etc/gshadow` (secure group metadata).
- Semantics depend on libc/NSS and shadow-utils group parsing.

**Integration role**
- Provides group context while faillog enumerates users by UID range; ensures user records are realistic, not minimal.

**Risks**
- Intentional or accidental divergence from `gshadow` can create ambiguous expected behavior.
- Duplicate/legacy distro-style groups may hide which principals are actually relevant to the test assertion.

**Study notes**
- Track `foo`, `bar`, `baz`, `root` across all account files; these are likely the meaningful actors for this case.

---

## `config/etc/gshadow`
**Purpose**
- Secure group metadata companion to `/etc/group`, including group password/admin/member fields for parser behavior under test.

**Important symbols/configuration**
- Format: `group:passwd:admins:members`.
- Mostly `*` (disabled group password), but `crontab` and `Debian-exim` use `x`.
- Several entries assign admins/members differently from `/etc/group` (e.g., `tty:*::foo`, `fax:*:foo:foo`, `cdrom:*:foo:foo`).

**Dependencies**
- Must be interpreted alongside `/etc/group`; tools may reconcile or prioritize one source depending on operation.
- Consumed by shadow-utils group handling routines even when faillog itself is UID-focused.

**Integration role**
- Adds realistic security/group-state complexity to the test root, helping catch side effects from full account DB loading.

**Risks**
- Group/group-shadow mismatch can produce nondeterministic expectations if codepaths differ by build/runtime configuration.
- `x` vs `*` markers may trigger edge parser branches.

**Study notes**
- Compare each differing row with `/etc/group` to identify whether mismatch is intentional fixture stress.

---

## `config/etc/passwd`
**Purpose**
- Primary user account fixture for faillog range-listing behavior; defines usernames, UIDs, GIDs, shells, and homes.

**Important symbols/configuration**
- Key test users: `foo` (UID 1000), `bar` (1001), `baz` (1002).
- Mix of system users (UIDs 0–102) and regular users (1000+), ideal for `-u <range>` checks.
- `nobody` at UID/GID `65534` supplies high-ID boundary coverage.

**Dependencies**
- Joined with `/etc/shadow` for password state and aging.
- Group resolution depends on `/etc/group` via primary GID and supplementary memberships.

**Integration role**
- Likely the canonical source for which accounts faillog lists when applying UID range constraints.

**Risks**
- Test expectations can break if implicit UID range assumptions differ (e.g., whether system accounts are included by default).
- Shell/home diversity is mostly noise unless command behavior filters on login capability.

**Study notes**
- For range-specific assertions, anchor on UID ordering: `foo`/`bar`/`baz` contiguous block is likely deliberate.

---

## `config/etc/shadow`
**Purpose**
- Password/aging fixture complementing `/etc/passwd`; provides account lock states and credential representations for listed users.

**Important symbols/configuration**
- `root` has a real hash; many system users have `*` (non-login).
- `bar` and `Debian-exim` use `!` (locked).
- Test users include simple placeholders: `foo:a`, `baz:b`.
- Aging fields are largely uniform (`12977/12991`, min `0`, max `99999`, warn `7`).

**Dependencies**
- Requires `/etc/passwd` username alignment; parsers usually require one-to-one name mapping.
- Consumed by shadow-utils authentication/account-status codepaths that may be touched during user enumeration.

**Integration role**
- Ensures faillog test environment includes realistic account status diversity (hashed, locked, disabled, trivial passwords).

**Risks**
- Weak/plain placeholders (`a`, `b`) are fine for fixtures but dangerous if reused outside isolated tests.
- Any username drift from `/etc/passwd` would invalidate account joins.

**Study notes**
- Uniform aging suggests password-expiry is not the focus; lock/password markers are the likely behavior toggles.

