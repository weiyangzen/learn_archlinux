# Research: sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/config/etc/default/useradd

Source group: `group-005381-47aafcc84fb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/newusers/03_newusers_open_group_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow `newusers` failure scenario (`open_group_failure`), providing a controlled `/etc/default/useradd` input.
- Encodes non-default account creation defaults so tests can verify behavior under specific policy values.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: deliberately unusual shell path; useful to test pass-through/default handling rather than real login shell validity.
- `GROUP=10`: default primary group when `-n` behavior applies; central to a test named around group-open failure.
- `HOME=/tmp`: default base home directory override.
- `INACTIVE=12`: account disable window after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date (historical date, good for deterministic edge behavior).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by Shadow account-management tools (`useradd` semantics, and indirectly `newusers` test flow).
- Depends on parser behavior for `/etc/default/useradd` key-value format and date parsing.

**Integration role**
- Lives under `tests/failures/.../config`, so it is likely staged into an isolated test rootfs/chroot and read by binaries during failure-path execution.
- Provides deterministic defaults that combine with other fixture files (e.g., passwd/group inputs) to trigger/assert a specific failure mode.

**Risks / gotchas**
- `SHELL=/bin/foobar` and `EXPIRE` in the past could cause failures unrelated to the intended “open_group” path if test setup changes.
- `GROUP=10` assumes group ID mapping expectations in fixture data; mismatch can produce confusing failure causes.
- Commented options may hide assumptions if future tests expect skeleton or mail-spool behavior.

**Study notes**
- To understand this fixture’s exact effect, trace where test harness mounts/copies this file and inspect corresponding expected stderr/exit code for `03_newusers_open_group_failure`.
- Cross-check with sibling fixtures in `tests/failures/newusers/*` to see which keys are varied per failure class.

