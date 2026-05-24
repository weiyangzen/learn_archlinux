# Research: sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/data/gshadow

Source group: `group-007497-47724ddb3e19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/data/group`

**Purpose**  
Seed `/etc/group` test data for `usermod -l` behavior when shadow support/files are constrained (`no_shadow_file` scenario).

**Important symbols / configuration**  
- Standard system groups with fixed GIDs (`root:0`, `daemon:1`, …, `nogroup:65534`).
- Target-relevant regular groups and memberships:
  - `foo:x:1000:` (group name matches likely user namespace under test).
  - `adm`, `lp`, `fax`, `floppy`, `users` include `foo2` in member lists.
- Group password field is `x` (expecting shadow group info in `gshadow`).

**Dependencies**  
- Must stay aligned with companion `gshadow` for same group names and membership/admin semantics.
- Interacts with `passwd` via usernames referenced in member lists (`foo2`, `root`).

**Integration role**  
Provides non-shadow group membership ground truth for assertions around rename effects (e.g., whether `foo2` references are updated/retained correctly when login name changes).

**Risks**  
- Inconsistency with `gshadow` can produce ambiguous failures unrelated to `usermod -l`.
- Presence of `foo` group vs `foo2` user may mask assumptions if test logic naively matches prefixes/names.

**Study notes**  
- Compare member/admin updates across both `group` and `gshadow` after rename.
- Track whether primary group mapping is name- or GID-driven in test expectations.

---

## FILE: `sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/data/gshadow`

**Purpose**  
Seed `/etc/gshadow` state for the same `usermod -l` test fixture, including group admins/members and lock markers.

**Important symbols / configuration**  
- Format: `group:passwd:admins:members`.
- Mostly locked groups (`*`), with a few `x` entries (`crontab`, `Debian-exim`).
- Explicit admin/member entries involving `foo2`:
  - `tty:*::foo2`
  - `fax:*:foo2:foo2`
  - `cdrom:*:foo2:foo2`
  - `floppy:*::foo2`
- `foo:*::` exists, matching `group` namespace.

**Dependencies**  
- Must correspond one-to-one with `group` entries (same group names).
- Username references depend on `passwd` identities (notably `foo2` as pre-rename login).

**Integration role**  
Captures shadow-group-side rename impact; validates whether `usermod -l` updates admin/member fields consistently, especially when no shadow *user* file is present.

**Risks**  
- Divergent memberships vs `group` can hide whether failure is parser/sync behavior vs rename logic.
- Mixed password markers (`*` vs `x`) may trigger code paths unrelated to rename if test harness is sensitive.

**Study notes**  
- Inspect expected post-operation transformations for both admin and member columns.
- Verify if tool updates only exact username tokens (no accidental partial replacements).

---

## FILE: `sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/data/passwd`

**Purpose**  
Seed `/etc/passwd` for the rename test, defining baseline accounts and the user under modification.

**Important symbols / configuration**  
- System accounts are standard Debian-like fixtures.
- Key test account: `foo2:blahblahblah:1000:1000::/home/foo:/bin/false`
  - Login name `foo2` is likely rename source.
  - UID/GID both `1000`.
- No `foo2` group entry in `group`; instead `foo:x:1000:` exists, creating a name/GID contrast.

**Dependencies**  
- Username `foo2` is referenced in `group`/`gshadow` member/admin fields.
- Primary GID `1000` ties to group file where name is `foo`, not `foo2`.

**Integration role**  
Primary identity source for `usermod -l`; used to verify rename while preserving UID/GID/home/shell and coordinating secondary membership updates elsewhere.

**Risks**  
- `foo2` has `/home/foo` already; tests must avoid assuming home path equals login name.
- Pre-hashed placeholder password string (`blahblahblah`) may be irrelevant but can confuse tests that expect shadow-managed auth fields.

**Study notes**  
- Distinguish rename-of-login from rename-of-home/group; this fixture intentionally decouples them.
- Check whether assertions verify unchanged numeric IDs and only intended string-field mutations.

