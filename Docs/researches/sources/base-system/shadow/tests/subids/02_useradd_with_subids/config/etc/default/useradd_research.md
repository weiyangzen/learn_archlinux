# Research: sources/base-system/shadow/tests/subids/02_useradd_with_subids/config/etc/default/useradd

Source group: `group-006984-d11fc6c20683`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults in the `02_useradd_with_subids` scenario.
- Provides deterministic `/etc/default/useradd` values so the test can verify how account creation behaves when defaults are non-standard.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell; useful to verify default-shell propagation without relying on host defaults.
- `GROUP=10`: default group used when `-n` is specified.
- `HOME=/tmp`: default base/home path override.
- `INACTIVE=12`: default post-expiry inactivity lockout window.
- `EXPIRE=2007-12-02`: fixed default account expiry date (explicit date parsing path).
- Commented `SKEL` and `CREATE_MAIL_SPOOL`: confirms these knobs exist but are not active in this fixture.

**Dependencies**
- Parsed by `useradd` from shadow utilities.
- Interacts with account DB files touched by `useradd` (`/etc/passwd`, `/etc/shadow`, group data) during test execution.
- Behavior may also depend on command flags passed in the test (especially `-n`, `-g`, home creation options).

**Integration role**
- Acts as an input config layer for the subids test case, ensuring default account attributes are controlled while subuid/subgid-related logic is exercised.
- Helps isolate whether observed user properties come from CLI flags vs config defaults.

**Risks / edge cases**
- `SHELL=/bin/foobar` may not exist; if test expects validity checks, this is sensitive to implementation differences.
- `EXPIRE=2007-12-02` is in the past; can force immediate-expired accounts and may affect assertions if not expected.
- `HOME=/tmp` can collide with environment assumptions in parallel or host-coupled tests.
- `GROUP=10` is distro-dependent in meaning; numeric group presence/semantics can vary.

**Study notes**
- Cross-check the companion test script/assertions for which fields are expected in created passwd/shadow entries.
- Verify whether this scenario checks subid allocation only, or also validates defaults (`shell`, `expire`, `inactive`, `home`).
- Compare with neighboring test fixtures in `tests/subids/*` to identify which defaults are intentionally varied per case.

