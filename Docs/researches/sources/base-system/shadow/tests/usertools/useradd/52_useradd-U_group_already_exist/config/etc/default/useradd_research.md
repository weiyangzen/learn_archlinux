# Research: sources/base-system/shadow/tests/usertools/useradd/52_useradd-U_group_already_exist/config/etc/default/useradd

Source group: `group-007903-66723ad83bfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/52_useradd-U_group_already_exist/config/etc/default/useradd`

**Purpose**
- Test-local `useradd` defaults file used to control baseline account-creation behavior during `shadow` usertools testing.
- It provides deterministic defaults so the test can exercise `useradd` logic (especially group behavior) without relying on host distro defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; useful to verify `useradd` config consumption independent of real login shell availability.
- `GROUP=10`: default primary group used when `-n` is specified (per comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Parsed by `useradd(8)` from `/etc/default/useradd` in the test environment.
- Depends on shadow’s config parsing for key/value pairs and date handling.
- Behavior may interact with filesystem paths (`/tmp`, shell path, optional `SKEL`) and system group database (GID `10`).

**Integration role in this test area**
- Acts as fixture input for the `52_useradd-U_group_already_exist` scenario.
- Ensures group/home/shell/expiry defaults are explicit while the test focuses on `-U` + existing-group behavior.
- Reduces nondeterminism from host-specific `/etc/default/useradd` values.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is in the past, which can make created accounts immediately expired if default expiry is applied.
- `SHELL=/bin/foobar` may expose validation differences across builds/environments if shell existence checks vary.
- `GROUP=10` assumes a meaningful or existing GID in the test passwd/group dataset.
- Comments describe option-conditional use (`-n`) that may not apply to every invocation in this test; easy to misread when debugging.

**Study notes**
- For debugging failures, confirm which defaults are actually consumed for the specific `useradd` flags in this case (`-U`, `-g`, `-n` interactions).
- Check whether the harness bind-mounts or injects this file as `/etc/default/useradd` for the test root.
- Verify whether account expiry/shell defaults are asserted by this case or just incidental fixture noise.

