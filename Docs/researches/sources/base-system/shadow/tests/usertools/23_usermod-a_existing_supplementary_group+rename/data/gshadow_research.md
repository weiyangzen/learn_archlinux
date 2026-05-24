# Research: sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/data/gshadow

Source group: `group-007401-96eed96af523`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `group` — `.../data/group`
**Purpose**
- Baseline `/etc/group` fixture for a `usermod` test focused on `-a` (append supplementary groups) plus account rename behavior.

**Important symbols / configuration**
- Format: `group_name:passwd:GID:member_list`.
- Target-relevant entries include `foo2` as supplementary member in many groups (`daemon`, `bin`, `adm`, `lp`, `fax`, `floppy`, `users`).
- A separate primary group `foo:x:1000:` exists, while user account in `passwd` is `foo2` with GID `1000`; this sets up rename/identity coupling.
- Mix of system groups and regular groups mirrors realistic distro defaults.

**Dependencies**
- Must align with `passwd` usernames and GIDs.
- Cross-checked against `gshadow` for membership/admin consistency.

**Integration role**
- Input state consumed by the shadow test harness before running the `usermod` command sequence.

**Risks**
- Intentional membership spread across many groups increases chance of partial-update bugs during rename.
- If tool updates `group` but not `gshadow` consistently, state divergence can be exposed.

**Study notes**
- Pay attention to groups where `foo2` appears as member because `-a` should append without dropping existing memberships.
- Presence of `foo` group with GID `1000` is likely central to rename edge handling.

---

## `gshadow` — `.../data/gshadow`
**Purpose**
- Baseline `/etc/gshadow` fixture paired with `group` to validate secure-group metadata updates during `usermod`.

**Important symbols / configuration**
- Format: `group_name:passwd:admins:members`.
- `foo2` appears in admin/member slots for some groups (`disk` admin, `fax` admin+member, `cdrom` admin+member, `tty` member, etc.).
- Entry `foo:*::` mirrors group `foo` with no members/admins.

**Dependencies**
- Must correspond to `group` group names and membership semantics.
- User identity linkage comes from `passwd`/`shadow` (`foo2` account).

**Integration role**
- Ensures test validates both public group file and shadow group file updates, not just `/etc/group`.

**Risks**
- There are visible asymmetries with `group` (for example `tty`/`disk` representation differs), which may be deliberate to test robustness but can complicate interpretation.
- Rename logic must update both admin and member lists where username tokens appear.

**Study notes**
- For this scenario, verify whether test expects normalization or only targeted token replacement.
- Admin-field updates are easy to miss compared with member-field updates.

---

## `passwd` — `.../data/passwd`
**Purpose**
- Baseline `/etc/passwd` fixture defining account identities used by the `usermod` test.

**Important symbols / configuration**
- Format: `user:passwd:UID:GID:GECOS:home:shell`.
- Key account: `foo2:x:1000:1000::/home/foo:/bin/false`.
- GID `1000` maps to group `foo` in `group`, creating a potentially non-matching name pair (`foo2` user vs `foo` group).
- System accounts included to resemble real-world file shape.

**Dependencies**
- Username `foo2` appears in `group`/`gshadow` member/admin lists.
- UID/GID consistency ties to `group` entries.

**Integration role**
- Primary identity source for the user being modified/renamed by `usermod`.

**Risks**
- Rename operations must preserve UID/GID semantics while changing login name references elsewhere.
- Non-login shell (`/bin/false`) may affect tests only if command tries login-dependent operations.

**Study notes**
- Track whether rename target is inferred from test name or external test script; this file alone only provides pre-state.
- The `home` path `/home/foo` may intentionally differ from username to test that rename doesn’t implicitly rewrite unrelated fields.

---

## `shadow` — `.../data/shadow`
**Purpose**
- Baseline `/etc/shadow` fixture for account authentication metadata in the same test scenario.

**Important symbols / configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `foo2:!` indicates locked password entry for target account.
- Most system users use `*`; `root` has a real hash; `Debian-exim` and `foo2` are locked with `!`.

**Dependencies**
- Username keys must match `passwd` exactly; rename logic must keep these synchronized.
- Shadow utilities in test harness likely read all four files together (`passwd`, `shadow`, `group`, `gshadow`).

**Integration role**
- Confirms user rename updates identity records beyond group membership files.

**Risks**
- If rename updates `passwd` but misses `shadow`, account database becomes inconsistent.
- Locked-password markers (`!`) should remain preserved after rename unless explicitly changed.

**Study notes**
- For this work item, `shadow` is mostly structural support; the key check is username-key synchronization during rename.

