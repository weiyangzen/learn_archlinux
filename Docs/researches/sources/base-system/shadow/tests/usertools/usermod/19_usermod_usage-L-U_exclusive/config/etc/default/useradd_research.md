# Research: sources/base-system/shadow/tests/usertools/usermod/19_usermod_usage-L-U_exclusive/config/etc/default/useradd

Source group: `group-008088-172e77cc0541`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/19_usermod_usage-L-U_exclusive/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in a `shadow` usertools test scenario (`usermod` usage for `-L`/`-U` exclusivity).
- Provides deterministic, non-production defaults so account-related commands run against known values during tests.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to detect whether defaults are consumed or validated.
- `GROUP=10`: default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by `useradd(8)` defaults handling in `shadow` tools.
- Indirectly relevant to tests invoking user/account management commands that may read this file.

**Integration role**
- Lives under a test-local `config/etc/default/` path, indicating isolation from host `/etc`.
- Supports reproducible behavior in test harnesses by pinning defaults independent of system policy.

**Risks / caveats**
- Values are intentionally unrealistic (`/bin/foobar`, old `EXPIRE` date); unsafe if reused outside tests.
- Date-sensitive behavior may differ across environments if tooling validates or interprets historical expiry strictly.
- Test assumptions may break if upstream parsing rules or default precedence change.

**Study notes**
- For this specific `usermod` usage test, verify whether `usermod` actually reads `useradd` defaults or they are just part of shared fixture setup.
- Cross-check neighboring test files/scripts for assertions tied to `GROUP`, `EXPIRE`, or shell defaults to confirm active vs passive fixture fields.

