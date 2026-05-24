# Research: sources/base-system/shadow/tests/failures/usermod/16_usermod_-W_open_subgid_failure/config/etc/default/useradd

Source group: `group-005646-533292d6b080`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/16_usermod_-W_open_subgid_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure-case suite (`usermod` / `-W` / `open_subgid_failure`), providing a deterministic `useradd` default config inside the test environment.
- Establishes explicit baseline defaults so account-management behavior is reproducible during the scenario.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to detect whether code blindly trusts defaults.
- `GROUP=10`: fixed default primary group when `-n` behavior applies.
- `HOME=/tmp`: nonstandard home base for predictable test filesystem effects.
- `INACTIVE=12`: account disable window after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date (historical, likely deliberate for edge behavior).
- Commented knobs: `SKEL`, `CREATE_MAIL_SPOOL` indicate supported but unused defaults in this fixture.

**Dependencies**
- Consumed by Shadow account tools that parse `/etc/default/useradd` semantics (primarily `useradd`; possibly shared config paths exercised indirectly by related test flows).
- Depends on test harness mounting/copying this file into the fixture root under `config/etc/default/useradd`.

**Integration role**
- Part of per-test config payload under `tests/failures/.../config`, isolating environment from host defaults.
- Supports failure-path validation by controlling side settings while the test targets `usermod -W` subgid-open error handling.

**Risks / gotchas**
- Nonexistent shell (`/bin/foobar`) and historical `EXPIRE` can cause side effects if reused outside this isolated test context.
- If parser behavior changes in Shadow, these defaults may start influencing unrelated assertions (flaky coupling).
- Comment-heavy fixture may drift from real distro defaults, reducing realism while improving determinism.

**Study notes**
- When reviewing this test, verify whether assertions depend on these defaults or only on subgid-open failure mechanics.
- Cross-check nearby fixtures in the same test tree for consistency (same `GROUP/HOME/EXPIRE` patterns) to understand what is intentional baseline vs case-specific variation.

