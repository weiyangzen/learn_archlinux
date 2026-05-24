# Research: sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/config/etc/default/useradd

Source group: `group-007795-dd147689d3d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` default configuration parsing in the `25_useradd_usage-s_invalid3` scenario.
- It seeds `/etc/default/useradd` with intentionally problematic/default-like values so the test can verify `useradd` behavior around shell handling and account defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`
  - Key test signal: a nonstandard/likely invalid login shell path.
  - In this test context, it likely drives validation/error-path behavior for shell selection (`-s` related case).
- `GROUP=10`
  - Default group used when `-n` is specified (per inline comment).
- `HOME=/tmp`
  - Default home directory root for new accounts in this fixture.
- `INACTIVE=12`
  - Password inactivity grace period before permanent disable.
- `EXPIRE=2007-12-02`
  - Static default account expiration date (already in the past; useful for deterministic edge behavior).
- Commented options:
  - `SKEL` and `CREATE_MAIL_SPOOL` are present but disabled, keeping fixture scope narrow.

**Dependencies**
- Consumed by `useradd(8)` logic reading `/etc/default/useradd`.
- Behavior may also interact with shell validity checks (commonly tied to shell path existence and/or policy such as `/etc/shells`, depending on implementation path under test).

**Integration role**
- Lives under the Shadow test tree as per-test config input.
- Provides deterministic defaults for the test harness without modifying host system defaults.
- Helps isolate regressions in CLI/config precedence and validation logic around shell/default account attributes.

**Risks / edge considerations**
- `SHELL=/bin/foobar` and past `EXPIRE` are intentionally unsafe for real systems; this file must remain test-only.
- If test harness accidentally leaks this config into broader runs, it can cause confusing failures (accounts immediately expired, invalid shell assignment failures).
- Semantics around `GROUP` depend on invocation flags; misreading fixture comments can lead to wrong test expectations.

**Study notes**
- Compare with sibling fixtures in the same `25_useradd_usage-s_*` family to map exactly which input source (`-s` arg vs defaults) is expected to win.
- Trace parser/validation order in `useradd` code: read defaults → apply CLI overrides → validate shell/expiry.
- Verify whether shell validation is strict path existence vs policy-based acceptance in this test branch.

