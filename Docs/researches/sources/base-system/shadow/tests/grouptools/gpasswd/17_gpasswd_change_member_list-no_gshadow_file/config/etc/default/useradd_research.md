# Research: sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd

Source group: `group-005812-6334576edd68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/17_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults inside a `shadow` test scenario (`gpasswd` member-list change when `gshadow` is absent). It provides deterministic account-creation defaults in the test rootfs/config tree.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: default primary group when `useradd -n` is used (per inline comment).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disable account 12 days after password expiration.
- `EXPIRE=2007-12-02`: global default account expiry date.
- Commented optional knobs:
- `SKEL=/etc/skel`
- `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Consumed by `useradd` from `/etc/default/useradd`.
- Semantics tied to `shadow` user-management tooling and system account/group state (e.g., whether GID 10 exists).
- Indirect relationship to `gpasswd` tests through shared test environment setup.

### Integration role in this test area
- Acts as environment configuration, not test logic.
- Helps keep account creation behavior reproducible during setup steps that may run before `gpasswd` operations.
- In a “no `gshadow` file” scenario, this file likely supports baseline user/group provisioning rather than the core assertion.

### Risks / edge cases
- `SHELL=/bin/foobar` may create unusable login shells if accounts are actually used interactively.
- `EXPIRE=2007-12-02` is long-expired; accounts may be immediately expired in realistic flows.
- `GROUP=10` is brittle if GID 10 is missing or mapped differently in the test image.
- Because `SKEL` and mail spool settings are commented out, behavior may differ from production defaults.

### Study notes
- Distinguish `useradd` defaults from `gpasswd` behavior: this file influences account creation preconditions, not group-password mechanics directly.
- The intentionally odd values suggest this fixture may also exercise parser/override handling, not just “sane defaults.”

