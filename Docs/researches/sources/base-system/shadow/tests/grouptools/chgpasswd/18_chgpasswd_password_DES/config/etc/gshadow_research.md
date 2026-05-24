# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/18_chgpasswd_password_DES/config/etc/gshadow

Source group: `group-005705-5d296f75a506`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Seed `/etc/group` for `shadow` test case `chgpasswd/18_chgpasswd_password_DES` with a Debian-like system group set.

**Important symbols/configuration**
- Standard `group` format: `name:passwd:GID:members`.
- `passwd` field is `x` for all groups, indicating shadowed group passwords (expected in `/etc/gshadow`).
- Key IDs: `root` (0), `users` (100), `nogroup` (65534), plus service groups like `crontab` (101), `Debian-exim` (102).

**Dependencies**
- Must stay aligned with `/etc/gshadow` group names.
- GIDs must match primary GIDs referenced in `/etc/passwd`.

**Integration role**
- Base group database that `chgpasswd`/group tooling reads and may update alongside `gshadow`.

**Risks**
- Any name/GID drift vs `/etc/passwd` or `/etc/gshadow` can invalidate test behavior.
- `x` semantics are easy to mis-handle if parser logic is incorrect.

**Study notes**
- This file contains no explicit member lists; test likely focuses on password-field behavior, not membership edits.

---

## `config/etc/gshadow`
**Purpose**
- Provide shadowed group-password state for the same group set.

**Important symbols/configuration**
- `gshadow` format: `name:passwd:admins:members`.
- Most groups use `*` (non-usable/locked group password).
- `crontab` and `Debian-exim` use `x` in password field, which is a notable special case in this fixture.

**Dependencies**
- Must mirror `/etc/group` group names exactly.
- Consumed by `chgpasswd` when applying group password updates/hashes.

**Integration role**
- Primary storage target for group password hashes in shadow-group mode; central to a `chgpasswd_password_DES` test.

**Risks**
- `*` vs `x` semantics can cause edge-case behavior in tools.
- Missing or reordered entries vs `/etc/group` may produce lookup/update mismatches.

**Study notes**
- Given the test name, expected assertions are likely about hash format/placement in this file after `chgpasswd` runs.

---

## `config/etc/passwd`
**Purpose**
- Minimal system user database to make the fixture a coherent `/etc` environment.

**Important symbols/configuration**
- Standard `passwd` format: `name:passwd:UID:GID:gecos:home:shell`.
- Mostly system/service users; no normal interactive users besides `root`.
- `Debian-exim` has `/bin/false`; `nobody` is `65534:65534`.

**Dependencies**
- Primary GIDs here must exist in `/etc/group`.
- User list must correspond to `/etc/shadow` entries.

**Integration role**
- Not the direct `chgpasswd` target (group password tool), but required for consistent account/group resolution in test runtime.

**Risks**
- UID/GID inconsistencies can create misleading failures unrelated to group password hashing.

**Study notes**
- Fixture appears intentionally minimal and service-account heavy, reducing unrelated auth complexity.

---

## `config/etc/shadow`
**Purpose**
- Shadow password database paired with `/etc/passwd` for full account-state consistency in the test fixture.

**Important symbols/configuration**
- Standard `shadow` format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has a real hash (`$1$...`, MD5-crypt style); most others are `*`; `Debian-exim` is `!` (locked).
- Aging fields are populated (`min=0`, `max=99999`, `warn=7` pattern).

**Dependencies**
- One-to-one name alignment with `/etc/passwd`.

**Integration role**
- Likely ancillary for this case: test name references DES group password handling, while this file governs user passwords.

**Risks**
- Mixed lock markers (`*` vs `!`) may matter if test helpers perform auth checks.
- Legacy hash style on `root` is acceptable for fixture realism but not modern security guidance.

**Study notes**
- Presence of user-password data suggests this fixture is a complete baseline image, not a group-only mock.

