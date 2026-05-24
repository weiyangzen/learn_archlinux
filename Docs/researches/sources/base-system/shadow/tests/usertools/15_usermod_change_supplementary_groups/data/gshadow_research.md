# Research: sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/data/gshadow

Source group: `group-007369-24d667165b06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/data/group`

**Purpose**
- Test fixture for `/etc/group` used by the `usermod` supplementary-group change test (`15_usermod_change_supplementary_groups`).
- Establishes baseline group membership state before test actions.

**Important symbols / configuration**
- Standard `group` format: `group_name:password_placeholder:GID:user_list`.
- Target account appears as `foo:x:1000:` (no members listed in its own group line).
- `foo` is initially supplementary member of:
  - `daemon`, `bin` (explicit member lists include `foo`).
- `root` is listed in several groups (`sys`, `adm`, `lp`) to provide non-target membership noise.
- Wide set of system groups and canonical Debian-like GIDs included for realism and parser coverage.

**Dependencies**
- Paired with `data/gshadow`; tests likely expect group and gshadow semantics to be evaluated together.
- Consumed by shadow test harness for `usermod` behavior validation (read/write/update paths).

**Integration role**
- Provides authoritative visible group membership for commands/tools that read `/etc/group`.
- Acts as the expected “input state” against which `usermod -G/-aG` style operations are exercised.

**Risks / edge observations**
- Membership lists must stay synchronized with `gshadow` expectations where test requires consistency.
- Many empty member fields; parsers must handle blank trailing fields correctly.
- If fixture editing changes `foo` memberships here but not in `gshadow`, test failures may reflect fixture drift rather than product bug.

**Study notes**
- For supplementary-group tests, focus on delta of `foo` memberships pre/post operation.
- Verify whether test asserts strict dual-file consistency or prioritizes one source (`group` vs `gshadow`).

---

### `sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/data/gshadow`

**Purpose**
- Companion fixture for `/etc/gshadow` in the same `usermod` supplementary-group test.
- Encodes shadow-group admin/member fields and locked password markers for group records.

**Important symbols / configuration**
- Standard `gshadow` format: `group_name:password:admins:members`.
- Most groups use `*` (locked/unusable group password); `crontab` and `Debian-exim` use `x`.
- `foo` appears as member in:
  - `daemon`, `bin`
  - plus `disk`, `fax`, `cdrom` (not mirrored in `group` file).
- `root` appears as member in `sys`, `adm`, `lp` (aligned with `group` for those entries).

**Dependencies**
- Coupled with `data/group`; both files jointly model account/group state for tool behavior.
- Interpreted by shadow utilities that prefer `gshadow` for secure group metadata.

**Integration role**
- Exercises code paths that update or reconcile supplementary memberships across shadowed group metadata.
- Adds complexity via differing memberships vs `group`, useful for testing precedence/reconciliation logic.

**Risks / edge observations**
- Intentional or accidental divergence from `group` (`disk`, `fax`, `cdrom` include `foo` only here) can be a key test condition; changing it may invalidate scenario semantics.
- Password-field marker differences (`*` vs `x`) may trigger different parsing/validation branches.
- Empty admin/member fields should remain syntactically valid (`::`).

**Study notes**
- Determine whether the test expects `usermod` to normalize both files or preserve certain discrepancies.
- Track `foo` across both fixtures when diagnosing failures: mismatch may be the core of this test case rather than data corruption.

