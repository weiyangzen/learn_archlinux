# Research: sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/data/gshadow

Source group: `group-004688-543acf5f4818`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/data/group`

**Purpose**
- Static `/etc/group` fixture for a chrooted `gpasswd` test case run as `root`.
- Provides a realistic baseline of system groups plus a custom test group/user mapping.

**Important symbols / configuration**
- Format: `group_name:password_placeholder:GID:member_list`.
- Notable entries:
  - `users:x:100:root` gives a pre-existing membership to mutate/verify.
  - `myuser:x:424242:` introduces a high, nonstandard GID for edge coverage.
  - `nogroup:x:65534:` checks handling of special high-ID system group.
- Most groups have empty member lists, useful for testing add/remove behavior deterministically.

**Dependencies**
- Paired with matching `gshadow` fixture in same test data directory.
- Consumed by `gpasswd` and shadow-utils group parsing logic in chroot mode.

**Integration role**
- Serves as authoritative group database input before command execution.
- Test assertions likely compare post-run edits against this baseline (membership/order/content).

**Risks**
- File order differs from strict numeric GID sorting (intentional or incidental); brittle tests must not assume reordering.
- Presence of many distro-style groups may hide minimal required set; future fixture edits can accidentally change test surface.
- `password_placeholder` field is `x`, so tests must rely on `gshadow` for secure group password semantics.

**Study notes**
- Track how `gpasswd` updates only target lines vs. rewriting whole file.
- Verify whether member list normalization (spacing/order) is preserved or rewritten by tool behavior.

---

### FILE: `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/data/gshadow`

**Purpose**
- Static `/etc/gshadow` fixture paired with the `group` file for the same root/chroot `gpasswd` test.
- Defines secure group metadata (password/admin/member fields).

**Important symbols / configuration**
- Format: `group_name:passwd:admins:members`.
- Most entries use `*` in passwd field and empty admins/members (`::`), indicating locked/no group password.
- Notable exceptions:
  - `users:*::root` mirrors `group` membership.
  - `crontab:x::`, `Debian-exim:x::`, `myuser:x::` use `x` instead of `*`, which can exercise differing parser/update paths.

**Dependencies**
- Must stay name-aligned with `group`; group management tools expect cross-file consistency.
- Used by shadow-utils internals when validating/updating group auth data.

**Integration role**
- Acts as the secure-side companion state that `gpasswd` should update coherently with `/etc/group`.
- Enables verification of root-privileged edit behavior without touching host system files.

**Risks**
- Any mismatch with `group` entries can trigger failures unrelated to target behavior (false negatives).
- Mixed passwd markers (`*` vs `x`) can produce subtle behavior differences if tests assume one convention.
- Empty admin/member fields mean tests should explicitly check whether tool introduces/removes separators consistently.

**Study notes**
- Compare pre/post synchronization rules between `group` and `gshadow` for membership changes.
- Watch for whether `gpasswd` preserves existing passwd markers or normalizes them.

