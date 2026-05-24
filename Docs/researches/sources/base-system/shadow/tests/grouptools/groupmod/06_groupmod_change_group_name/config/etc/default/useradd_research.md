# Research: sources/base-system/shadow/tests/grouptools/groupmod/06_groupmod_change_group_name/config/etc/default/useradd

Source group: `group-006183-ba3f34bebbee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/06_groupmod_change_group_name/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in the `groupmod` test scenario `06_groupmod_change_group_name`. It provides deterministic non-default `useradd` settings so test behavior is controlled and reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell for new users.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: base/default home directory location.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` behavior in Shadow test environment.
- Indirectly relevant to `groupmod` tests where group naming/ID interactions may depend on existing user/group defaults.
- Depends on parser support for classic `key=value` format in `/etc/default/useradd`.

### Integration role in the test suite
- Lives under a scenario-specific `config/` tree, indicating it is injected into an isolated test root.
- Establishes baseline account/group defaults so `groupmod` rename behavior can be tested against known account-policy settings.

### Risks / gotchas
- `SHELL=/bin/foobar` is intentionally unusual and may fail outside controlled test roots if shell existence is validated.
- `EXPIRE=2007-12-02` is a past date; if applied literally, created accounts may be immediately expired.
- `GROUP=10` assumes expected GID mapping in test fixtures; mismatch can cause brittle results across distros/environments.

### Study notes
- The file is mostly standard `useradd` defaults with deliberately “non-production” values, signaling negative/edge-case coverage.
- When analyzing failures in this scenario, verify whether account creation side effects (expiry, shell validity, default group selection) are influencing `groupmod` assertions indirectly.

