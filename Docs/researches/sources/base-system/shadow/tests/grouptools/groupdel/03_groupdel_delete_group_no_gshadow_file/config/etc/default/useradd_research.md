# Research: sources/base-system/shadow/tests/grouptools/groupdel/03_groupdel_delete_group_no_gshadow_file/config/etc/default/useradd

Source group: `group-006127-a7813b6cb05f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/default/useradd` (from `.../groupdel/03_groupdel_delete_group_no_gshadow_file/`)

**Purpose**
- Test fixture for Shadow’s `groupdel` scenario “delete group with no `gshadow` file”.
- Provides deterministic `useradd(8)` defaults so test behavior does not depend on host system `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful as a sentinel to confirm fixture values are being read, not host defaults.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: grace days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date for reproducibility).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd` logic from Shadow tools/tests.
- Indirectly relevant to `groupdel` test setup if users/groups are prepared before deletion checks.
- Requires expected fixture layout (`config/etc/default/useradd`) in test harness.

**Integration role**
- Acts as an environment control file in this specific test case directory.
- Helps isolate test semantics (group deletion without `gshadow`) from machine-specific account defaults.

**Risks / edge cases**
- Hardcoded legacy `EXPIRE` date could trigger surprising behavior if a test path evaluates account expiry.
- Fake shell `/bin/foobar` can break tests that assume executable login shell unless explicitly irrelevant.
- `GROUP=10` may conflict with assumptions in tests expecting modern distro group mappings.

**Study notes**
- Confirm in surrounding test scripts whether `useradd` is actually invoked here or this file is just part of a shared fixture template.
- Trace whether assertions in this case are purely about `/etc/group` mutation vs. side effects from account defaults.
- Compare with sibling `groupdel` fixtures to identify which keys are varied per scenario vs. inherited convention.

