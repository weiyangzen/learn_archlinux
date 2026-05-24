# Research: sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/config/etc/default/useradd

Source group: `group-007939-0ab5ec10e169`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` default settings used by the `61_useradd-K` test scenario.
- Provides a controlled `/etc/default/useradd` so the test can verify how `useradd` reads/applies defaults (especially when options override defaults).

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful to detect whether default shell propagation works.
- `GROUP=10`: default primary group used when `-n` behavior applies (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactive days after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed account expiration date (old/static value for deterministic behavior).
- Commented knobs:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)` config parser for `/etc/default/useradd`.
- Depends on test harness mounting/copying this file into the test runtime root (`config/etc/default/useradd` path convention suggests fixture injection).

**Integration role**
- Acts as baseline defaults for this specific useradd test case.
- Enables assertions about precedence between defaults and CLI/test options (likely `-K` related behavior in this test directory).

**Risks / edge cases**
- `SHELL=/bin/foobar` may not exist; good for testing parsing/assignment, but could fail if test expects executable shell validation.
- `EXPIRE` is a hardcoded historical date; can trigger immediate-expiry semantics depending on test logic.
- `GROUP=10` assumes stable group-id meaning in test environment; fragile if environment/group DB differs and test is not isolated.

**Study notes**
- This file is intentionally “non-production” and should be read as a behavior probe, not recommended defaults.
- When analyzing failures in `61_useradd-K`, check whether failures come from fixture values vs. option-precedence logic.

