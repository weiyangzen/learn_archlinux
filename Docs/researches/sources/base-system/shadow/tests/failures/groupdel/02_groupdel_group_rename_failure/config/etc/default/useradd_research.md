# Research: sources/base-system/shadow/tests/failures/groupdel/02_groupdel_group_rename_failure/config/etc/default/useradd

Source group: `group-005278-c015b4a1aeae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/groupdel/02_groupdel_group_rename_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure-path tests, providing a controlled `/etc/default/useradd` config.
- Located under `groupdel` rename-failure scenario, so it likely helps stabilize account-creation defaults during setup or preconditions of that test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify tools don’t depend on a valid interactive shell in this test flow.
- `GROUP=10`: fixed default primary group ID when `useradd -n` behavior is involved.
- `HOME=/tmp`: redirects default home creation to a disposable location.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date (historical/stale by design in test data).
- Commented options:
  - `SKEL` (skeleton dir) and `CREATE_MAIL_SPOOL` left unset to avoid extra side effects.

**Dependencies**
- Parsed by `useradd(8)` semantics in Shadow.
- Indirectly depends on test harness mounting/using this fixture as `/etc/default/useradd`.
- Interacts with other passwd/group test fixtures in the same scenario directory.

**Integration role**
- Provides deterministic defaults so test behavior is reproducible regardless of host distro defaults.
- Supports failure-case isolation in `groupdel` tests by minimizing environmental variance from account defaults.

**Risks**
- If accidentally used outside test sandbox, `SHELL=/bin/foobar` and past `EXPIRE` can break account usability.
- `GROUP=10` is distro-dependent and may map differently if fixture isolation is incomplete.
- `HOME=/tmp` can mask issues related to real home directory handling.

**Study notes**
- This file is configuration-only; no executable logic.
- In Shadow tests, these fixtures are often about *environment control* more than the target command itself (`groupdel` here).
- When tracing a failure, verify whether `useradd` is invoked in setup scripts and whether this fixture is actually bound into runtime config.

