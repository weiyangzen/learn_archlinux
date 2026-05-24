# Research: sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/config/etc/default/useradd

Source group: `group-007959-ba3d1ac442e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults in test case `66_useradd_locked_shadow`.
- Supplies deterministic `/etc/default/useradd` values so the test can verify how account fields are created when the scenario involves a locked shadow password state.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path, likely used to prove `useradd` copies configured defaults verbatim.
- `GROUP=10`: default group when `-n` is used (per comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date (historical/fixed for repeatability).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by Shadow’s `useradd` implementation.
- Interacts with test harness files under this case’s `config/` tree that emulate target system config.
- Semantics depend on `useradd` option handling (`-n`, `-g`, etc.) and date parsing behavior.

**Integration role**
- Acts as input configuration for this specific regression/behavior test.
- Helps isolate whether output account metadata comes from defaults vs. CLI flags and whether locked-shadow handling coexists correctly with these defaults.

**Risks / edge cases**
- Nonexistent shell (`/bin/foobar`) can be surprising if test unintentionally validates login usability instead of config propagation.
- Fixed past `EXPIRE` date may trigger immediate-expired-account behavior; useful for testing, but brittle if expectations are unclear.
- `GROUP=10` assumes group mapping in test environment; mismatch could affect assertions.
- `HOME=/tmp` can collide with environment assumptions if cleanup/isolation is weak.

**Study notes**
- Cross-check this file with expected `passwd`/`shadow` assertions in the same test directory to see which fields are intentionally validated.
- Confirm whether the case expects literal adoption of defaults or conditional overrides by command flags.
- Verify how the “locked shadow” condition is set elsewhere in this case; this file alone configures defaults, not lock mechanics.

