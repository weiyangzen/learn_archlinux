# Research: sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/config/etc/default/useradd

Source group: `group-007376-4a7718305a9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside a Shadow test scenario focused on `usermod` supplementary-group changes (numerical IDs).
- Provides deterministic account-creation defaults so related test setup behaves predictably.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify raw config consumption rather than real login usability.
- `GROUP=10`: default primary group when `useradd -n` is used (per comments).
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented knobs: `SKEL`, `CREATE_MAIL_SPOOL` indicate optional behavior not enabled in this fixture.

**Dependencies**
- Parsed by Shadow’s `useradd` configuration loader for `/etc/default/useradd`.
- Semantics depend on `useradd` option handling (`-n`, `-g`) and account database/group state in the test environment.

**Integration role**
- Part of test-local `config/etc/default/useradd`, likely overlaid/chrooted into the test runtime.
- Supports reproducible user creation during setup for the `17_usermod_change_supplementary_groups_numerical` test flow.

**Risks / fragility**
- `EXPIRE` is an old fixed date; if actually enforced during account creation, accounts may be immediately expired.
- `SHELL=/bin/foobar` may fail if any test path validates shell existence.
- `GROUP=10` assumes a specific numeric group convention; portability can vary across distros/test harnesses.
- `HOME=/tmp` can cause collisions or cleanup side effects in shared test environments.

**Study notes**
- Verify in the paired test script whether these defaults are asserted directly or only incidental setup.
- Check whether the harness mocks/isolates `/etc/default/useradd` and account files to avoid host leakage.
- Confirm if supplementary-group numeric behavior under test should remain independent of these `useradd` defaults.

