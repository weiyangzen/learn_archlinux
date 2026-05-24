# Research: sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/data/gshadow

Source group: `group-004698-c4c08af7751c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/data/group`

**Purpose**
- Test fixture for `/etc/group` inside a chroot-style `groupdel --root` test case.
- Provides a realistic baseline of system groups plus a target non-system group (`myuser`) to exercise deletion behavior.

**Important symbols/configuration**
- Standard group file format: `name:password_placeholder:gid:members`.
- Includes many canonical low-numbered system groups (`root`, `daemon`, `sudo`, etc.).
- Notable custom/test entry: `myuser:x:424242:` (high, non-system GID; empty member list).
- `nogroup` uses `65534`, matching common “nobody/nogroup” conventions.

**Dependencies**
- Paired with `data/gshadow`; group names must stay in sync across both files.
- Consumed by shadow test harness for `groupdel` with `--root` (chroot-rooted account DB operations).

**Integration role**
- Acts as the primary source of group identity/GID mapping for the test environment.
- Likely used to verify that deleting `myuser` removes the correct line without disturbing system groups.

**Risks**
- If `group` and `gshadow` diverge, test outcomes may reflect fixture inconsistency rather than command behavior.
- Reordering or changing canonical GIDs could make assertions brittle if tests depend on exact content.
- Duplicate GIDs/names would invalidate fixture assumptions.

**Study notes**
- For `groupdel` tests, focus on pre/post diff of this file and whether only intended entries are removed.
- Empty member fields are intentional and simplify deletion semantics (no membership edge cases here).

---

### FILE: `sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/data/gshadow`

**Purpose**
- Companion fixture for `/etc/gshadow` in the same chrooted `groupdel --root` test.
- Mirrors group namespace so privileged group metadata stays consistent during deletion tests.

**Important symbols/configuration**
- gshadow format: `name:passwd:administrators:members`.
- Most system groups use `*` (locked/no valid group password).
- `crontab`, `Debian-exim`, and `myuser` use `x` in password field; admin/member fields remain empty.
- Contains matching `myuser:x::` entry corresponding to `group` file’s `myuser`.

**Dependencies**
- Must remain one-to-one aligned with `data/group` group names for valid shadow-utils behavior.
- Used by shadow tools that update both group databases atomically/logically.

**Integration role**
- Ensures `groupdel` test validates full account DB consistency, not just `/etc/group`.
- Supports checks that deletion updates or removes gshadow entries for the target group.

**Risks**
- Name mismatches with `/etc/group` can produce false negatives or unexpected tool errors.
- Mixed password markers (`*` vs `x`) are realistic but can confuse expectations if tests assume one style.
- Missing target entry in gshadow would weaken coverage of dual-file update behavior.

**Study notes**
- Verify post-delete state removes/synchronizes `myuser` here and in `group`.
- Keep fixture edits mirrored between both files to preserve deterministic test behavior.

