# Research: sources/base-system/shadow/tests/log/faillog/46_faillog-m-u_range_open/config/etc/gshadow

Source group: `group-006473-82e30b86d86f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/46_faillog-m-u_range_open/config/etc/group`
- **Purpose**: Group database fixture for a `shadow`/`faillog` test case; defines baseline GIDs and supplementary memberships.
- **Important symbols/config**:
  - System groups (`root`, `daemon`, `bin`, etc.) plus test-relevant regular groups like `users:x:100:foo` and `foo:x:1000:`.
  - `foo` appears in multiple supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`), useful for checking unrelated group state is preserved.
- **Dependencies**:
  - `passwd` primary GIDs must resolve here (e.g., UID 1000 `foo` -> GID 1000 group `foo`).
  - Should align with `gshadow` group names/ownership metadata.
- **Integration role**: Provides deterministic `/etc/group` input when the test environment runs account/faillog commands.
- **Risks**:
  - Potential intentional divergence vs `gshadow` membership fields could expose parser/merge edge cases.
  - Missing or mismatched group entries would break account lookups for test users.
- **Study notes**: Focus on how test logic selects users by UID range while group memberships remain orthogonal control data.

### `sources/base-system/shadow/tests/log/faillog/46_faillog-m-u_range_open/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`.
- **Important symbols/config**:
  - Most groups use locked passwords (`*`), while `crontab` and `Debian-exim` use `x`.
  - Admin/member fields populated for some groups (`fax:*:foo:foo`, `cdrom:*:foo:foo`, `adm:*::root,foo`).
- **Dependencies**:
  - Group names must match `/etc/group`.
  - Usernames listed here must exist in `passwd`.
- **Integration role**: Lets tests run against realistic dual-file group state (`group` + `gshadow`) when tools read/validate group metadata.
- **Risks**:
  - Membership/admin discrepancies vs `/etc/group` (e.g., `tty`, `users`) may be deliberate but can confuse assumptions in tooling.
- **Study notes**: If a test fails on group parsing or consistency checks, compare `group` vs `gshadow` line-by-line first.

### `sources/base-system/shadow/tests/log/faillog/46_faillog-m-u_range_open/config/etc/passwd`
- **Purpose**: User account fixture defining UID/GID space and shells/homes for the test.
- **Important symbols/config**:
  - Key regular users: `foo` UID 1000, `bar` UID 1001, `baz` UID 1002.
  - Mix of system and service accounts plus `nobody` UID 65534.
  - Primary group mapping includes `foo:1000:1000`.
- **Dependencies**:
  - Every username should have a corresponding `shadow` entry.
  - Referenced GIDs should exist in `group`.
- **Integration role**: Core source for UID-based selection in `faillog -u` range tests; likely targets open-ended range behavior around normal-user IDs.
- **Risks**:
  - UID boundary assumptions are fragile if fixture order/IDs change.
  - Service accounts in same file can accidentally be included by broad ranges.
- **Study notes**: For range-open tests, verify expected inclusion/exclusion of UIDs 1000/1001/1002 and exclusion of low system UIDs.

### `sources/base-system/shadow/tests/log/faillog/46_faillog-m-u_range_open/config/etc/shadow`
- **Purpose**: Password aging/auth fixture corresponding to `passwd`.
- **Important symbols/config**:
  - `foo:a` and `baz:b` have simple non-locked password fields (test-only values).
  - `bar:!` and `Debian-exim:!` are locked.
  - Most system accounts use `*`; standard aging tuple (`12977:0:99999:7` pattern).
- **Dependencies**:
  - 1:1 username alignment with `passwd` is required.
- **Integration role**: Supplies realistic account lock/password states so faillog/user-management commands run under full account metadata.
- **Risks**:
  - Any missing shadow entry can cause user lookup/auth-state errors during test execution.
  - Plain test password markers (`a`, `b`) are insecure in real systems but acceptable in fixtures.
- **Study notes**: For `faillog` behavior, auth lock state usually should not affect UID-range selection; if it does, that is a key debugging signal.

