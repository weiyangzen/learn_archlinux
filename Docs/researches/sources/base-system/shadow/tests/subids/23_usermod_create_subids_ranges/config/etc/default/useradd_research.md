# Research: sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/config/etc/default/useradd

Source group: `group-007068-df6eac2a55df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/config/etc/default/useradd`

**Purpose**
- Test fixture for shadow’s `subids` test case (`23_usermod_create_subids_ranges`), overriding `/etc/default/useradd` defaults in an isolated test config tree.
- Supplies deterministic `useradd(8)` defaults so subid-related behavior can be tested under known account-creation settings.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify tests don’t depend on valid interactive shell defaults.
- `GROUP=10`: fixed default group when `useradd -n` is used.
- `HOME=/tmp`: redirects default home base away from system defaults.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date.
- Commented options document optional behavior (`SKEL`, `CREATE_MAIL_SPOOL`) but leave them inactive.

**Dependencies**
- Parsed by shadow tools that honor `/etc/default/useradd` (primarily `useradd`; indirectly relevant if test flow invokes it before/around `usermod` checks).
- Depends on test harness mounting/pointing tool execution to this config path instead of host `/etc/default/useradd`.

**Integration role**
- Acts as environment input for the test scenario under `tests/subids/...`, helping isolate subid range creation logic from host machine policy.
- Likely paired with other fixture files in the same test directory to define complete NSS/account state.

**Risks / edge cases**
- Stale/invalid values (e.g., past `EXPIRE`, nonexistent shell) can cause failures if test unexpectedly validates login shell/path/expiry semantics.
- If config redirection fails, host defaults may be used, producing nondeterministic results.
- `GROUP=10` assumption may not match all distros outside fixture isolation.

**Study notes**
- For debugging failures, verify exactly which binary reads this file and whether `-D`/default handling paths are exercised.
- Check neighboring fixture files and test driver script for chroot/prefix/env wiring to ensure this file is actually consumed.
- Treat this file as policy-noise control: if subid tests fail, separate subid logic issues from account-default side effects first.

