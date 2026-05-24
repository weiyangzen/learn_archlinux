# Research: sources/base-system/shadow/tests/usertools/usermod/46_usermod-u_checks_mailbox_owner/config/etc/gshadow

Source group: `group-008197-daa5aa2501e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Group database fixture for `usermod` test `46_usermod-u_checks_mailbox_owner`; provides deterministic GID/name mapping.

**Important symbols/configuration**
- System groups (`root`..`nogroup`) plus test-facing regular groups:
  - `foo:x:1000:`
  - `bar:x:1001:`
- `mail:x:8:` is present, relevant to mailbox ownership semantics.
- No supplemental memberships for `foo`/`bar` (empty member lists).

**Dependencies**
- Must align with `passwd` primary GIDs (`foo`→1000, `bar`→1001).
- Paired with `gshadow` for consistent group security metadata.

**Integration role**
- Lets `usermod -u` run in an isolated NSS-like fixture without host `/etc/group`.
- Supports assertions that UID changes do not implicitly corrupt group linkage.

**Risks**
- Any mismatch with `passwd`/`gshadow` can cause failures unrelated to mailbox-owner logic.
- Sparse memberships may hide bugs involving supplemental groups.

**Study notes**
- Good baseline fixture: mostly Debian-like defaults plus two synthetic users/groups for controlled UID-transition testing.

---

### `config/etc/gshadow`
**Purpose**
- Shadowed group-password fixture corresponding to `group` entries.

**Important symbols/configuration**
- One line per group; mostly `*` (locked/no group password).
- `crontab` and `Debian-exim` use `x` marker, but no admins/members listed.
- `foo:*::` and `bar:*::` exist and match `group`.

**Dependencies**
- Must remain entry-for-entry consistent with `group` names.
- Consumed by shadow utilities when validating full group state.

**Integration role**
- Ensures test environment resembles real `/etc/{group,gshadow}` pair so `usermod` exercises normal parsing paths.

**Risks**
- Drift from `group` (missing/extra names) can trigger parser or consistency errors before mailbox-owner checks execute.

**Study notes**
- No privileged group admins configured; fixture intentionally minimizes side effects from group admin logic.

---

### `config/etc/passwd`
**Purpose**
- User account fixture for testing UID modification behavior.

**Important symbols/configuration**
- Test principals:
  - `foo:x:1000:1000::/home/foo:/bin/false`
  - `bar:x:1001:1001::/home/bar:/bin/false`
- Service account `mail:x:8:8:/var/mail:/bin/sh` present, anchoring mailbox-related namespace.
- Typical Debian-style system users included for realism.
- `Debian-exim` uses `/var/spool/exim4` and `/bin/false` (non-login).

**Dependencies**
- Primary GIDs must exist in `group`.
- Password placeholders correspond to `shadow` entries.

**Integration role**
- Core identity source for `usermod -u`; likely target is `foo`/`bar` UID change while validating mailbox ownership checks.

**Risks**
- If test assumes existing mailbox files owned by old UID, fixture alone does not encode filesystem state; external setup must match.
- Non-login shells may mask behavior only visible for interactive accounts (likely intentional here).

**Study notes**
- Minimal custom users with high UIDs reduce collision risk with system accounts during UID mutation tests.

---

### `config/etc/shadow`
**Purpose**
- Password-aging/authentication fixture paired with `passwd`.

**Important symbols/configuration**
- `foo` and `bar` are locked (`!`), as is `Debian-exim`; system accounts mostly `*`.
- Uniform aging fields (`12977:0:99999:7`) simplify non-auth test behavior.
- `root` has a hash entry; others are non-usable for login.

**Dependencies**
- Username set must match `passwd`.
- Parsed by shadow tools invoked by `usermod`.

**Integration role**
- Keeps auth state valid while UID-change test focuses on account metadata/mailbox ownership, not password flows.

**Risks**
- Inconsistent usernames/order with `passwd` can fail early in account update operations.
- Historic day-count values are static fixtures; safe for deterministic tests but not semantically “current.”

**Study notes**
- Locked test users indicate test scope is account metadata mutation, not credential verification.

