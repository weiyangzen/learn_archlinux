# Research: sources/base-system/shadow/tests/grouptools/gpasswd/12_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd

Source group: `group-005792-ae05d9aa6f27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/12_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults used in the `shadow` test scenario `12_gpasswd_change_member_list-no_shadow_group`.  
It provides deterministic account-creation defaults so the test environment behaves predictably.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify config consumption rather than relying on host defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for created users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by `useradd` from shadow-utils (`/etc/default/useradd` semantics).
- Behavior depends on test harness wiring this file into the test root/config path.
- Interacts indirectly with group/account files in the same fixture set (`passwd`, `group`, potentially `gshadow` state).

### Integration role
Although the test target is `gpasswd`, this file stabilizes user/account defaults that may affect setup steps or helper account creation during the test.  
It helps isolate `gpasswd` behavior from host-system defaults.

### Risks / edge cases
- `SHELL=/bin/foobar` may fail if account creation logic validates shell existence.
- `EXPIRE` is a historical fixed date; tests can become brittle if date handling changes.
- `HOME=/tmp` can blur isolation if not chrooted/namespaced by the harness.
- `GROUP=10` assumes expected group mapping in fixture data.

### Study notes
- Verify where this fixture is mounted/read in the test script for case `12_*`.
- Check whether `-n` is actually exercised; otherwise `GROUP=10` may be irrelevant.
- Compare with sibling test configs to identify which defaults are varied intentionally for this case.

