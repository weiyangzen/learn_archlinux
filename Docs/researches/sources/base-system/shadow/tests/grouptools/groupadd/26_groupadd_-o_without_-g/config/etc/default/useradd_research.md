# Research: sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/config/etc/default/useradd

Source group: `group-006112-a6cadc2cf4fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/config/etc/default/useradd`

**Purpose**
This is a test fixture for Shadow’s `useradd` defaults file (`/etc/default/useradd`) inside a `groupadd` test scenario. It provides deterministic, non-system defaults so tests run against controlled values instead of host configuration.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful for detecting unintended reliance on real system defaults.
- `GROUP=10`: default primary group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date).
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by Shadow account-management tooling that reads `/etc/default/useradd` (primarily `useradd` logic/parser).
- Indirectly depends on the test harness mounting this file at the expected path in the test environment.

**Integration role**
- Acts as environment input for this test case’s isolated config tree.
- Even though the case is under `groupadd`, this file helps ensure related account-tool defaults are stable and not inherited from host state.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is always in the past, which can cause immediate-expiry behavior if exercised.
- `SHELL=/bin/foobar` may fail account validation paths if tests unexpectedly invoke shell checks.
- `HOME=/tmp` can create collisions/side effects if filesystem isolation is weak.
- `GROUP=10` may map differently across distros unless test NSS/group data is fully controlled.

**Study notes**
- Verify whether this specific `groupadd -o` test actually reads `useradd` defaults or just carries them as baseline fixture data.
- Confirm precedence rules in Shadow codepaths (CLI flags vs `/etc/default/useradd`) for any linked user/group operations.
- Check nearby fixture files (`/etc/login.defs`, passwd/group mock data) to understand the full test matrix.

