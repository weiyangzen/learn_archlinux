# Research: sources/base-system/shadow/tests/usertools/62_usermod_remove_supplementary_groups/config/etc/default/useradd

Source group: `group-007556-2b237b78da9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/62_usermod_remove_supplementary_groups/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` user tools, providing a controlled `/etc/default/useradd` during the `62_usermod_remove_supplementary_groups` scenario.
- Encodes explicit defaults so behavior is deterministic instead of inheriting host/system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; useful to detect whether defaults are actually read/applied.
- `GROUP=10`: default group ID when relevant flags are used (per comments, `-n` behavior context).
- `HOME=/tmp`: default home base directory for created users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date (intentionally old/static).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so those defaults come from tool built-ins or other config.

**Dependencies**
- Parsed by `useradd(8)` logic in `shadow` tooling.
- Semantics depend on command-line options (`-n`, `-g`, etc.) and how test scripts invoke `useradd/usermod`.
- Relies on test harness filesystem layout mapping this file to `/etc/default/useradd` inside the test environment.

**Integration role**
- Acts as baseline account-creation policy in this test case, which can indirectly affect user/group state before `usermod` checks supplementary-group removal behavior.

**Risks / pitfalls**
- If test isolation is broken, these odd defaults (especially `/bin/foobar`, `/tmp`, expired date) could cause confusing failures.
- Old fixed `EXPIRE` may trigger account-state side effects if any step unexpectedly validates login/expiry.
- Commented keys may create environment-sensitive behavior if tool defaults vary across builds.

**Study notes**
- For this work item, key verification point is whether the test is validating `usermod` group logic independently from `useradd` defaults.
- Cross-check where this fixture is mounted/consumed in the corresponding test driver to confirm which fields are actually exercised.

