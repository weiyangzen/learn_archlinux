# Research: sources/base-system/shadow/tests/grouptools/gpasswd/27_gpasswd_remove_password-no_gshadow_file/config/etc/default/useradd

Source group: `group-005844-e31156512d2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/grouptools/gpasswd/27_gpasswd_remove_password-no_gshadow_file/config/etc/default/useradd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/27_gpasswd_remove_password-no_gshadow_file/config/etc/default/useradd)

**Purpose**
- Test fixture for `/etc/default/useradd` used by the `shadow` test scenario `27_gpasswd_remove_password-no_gshadow_file`.
- Provides deterministic `useradd` defaults so account/group setup behavior is controlled during the test environment bootstrap.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to detect whether defaults are read/applied versus ignored.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base for new users.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented options:
  - `SKEL` (skeleton files dir)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by `useradd(8)` behavior in `shadow` tools.
- Semantics depend on shadow-utils config parsing and test harness file overlay into test root.
- Indirectly related to `gpasswd` test setup (user/group state creation), not `gpasswd` runtime flags directly in this file.

**Integration role**
- Lives under the specific test case config tree, so it is likely injected into a temporary `/etc/default/useradd` for that test only.
- Helps ensure reproducible account defaults while validating `gpasswd` behavior when `gshadow` is absent.

**Risks / fragility**
- Hardcoded historical `EXPIRE` date can create edge behavior if test logic depends on account validity.
- `SHELL=/bin/foobar` can break user login/account-related steps if any part of test unexpectedly validates shell executability.
- `GROUP=10` assumes Debian-style group mapping noted in comments; may be nonportable across environments.
- Comments mention distro conventions (`Debian`, `adduser`) that may not match target runtime.

**Study notes**
- Compare with sibling fixtures for other `gpasswd` test cases to see which defaults are varied intentionally.
- Verify whether this case actually invokes `useradd`; if not, this file may be a shared baseline fixture rather than case-specific signal.
- If debugging failures, first confirm this config is mounted/read in the test root before tracing `gpasswd` logic.

