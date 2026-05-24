# Research: sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/default/useradd

Source group: `group-007823-dd41c68a6066`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/32_useradd_usage-D_with_other/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults (`/etc/default/useradd`) in the Shadow test suite.
- Supplies explicit non-default values so `useradd -D` behavior (and interactions with other flags in this scenario) can be validated against known input.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell value to make default propagation easy to detect.
- `GROUP=10`: default primary group used when `-n` is specified (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiration before disabling account.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation policy)

**Dependencies**
- Parsed by `useradd(8)` from Shadow utilities.
- Semantics depend on `useradd` option handling (`-D`, `-n`, `-g`, etc.).
- Indirectly tied to system/group/account files used by the test harness.

**Integration role**
- Acts as controlled input under `tests/usertools/useradd/.../config/`, likely injected into an isolated test root.
- Helps verify precedence between command-line options and persisted defaults.

**Risks / edge cases**
- Hard-coded historical date (`2007-12-02`) can trigger immediate-expiry logic in runtime behavior.
- Nonexistent shell path (`/bin/foobar`) may cause failures if tests accidentally validate shell existence instead of raw default handling.
- `GROUP=10` assumes predictable group mapping in the test environment.

**Study notes**
- Compare this fixture with expected output/exit status for `32_useradd_usage-D_with_other` to confirm which fields are asserted.
- Check whether the test validates parsing only, or also account creation side effects (home/mail/skel behavior).

