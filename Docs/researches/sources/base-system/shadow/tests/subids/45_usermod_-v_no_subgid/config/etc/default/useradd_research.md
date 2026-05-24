# Research: sources/base-system/shadow/tests/subids/45_usermod_-v_no_subgid/config/etc/default/useradd

Source group: `group-007156-ae86a37345ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/45_usermod_-v_no_subgid/config/etc/default/useradd`

- **Purpose**
  - Test fixture for `useradd` defaults in the `shadow` test case `45_usermod_-v_no_subgid`.
  - Provides deterministic non-standard defaults so the test can verify behavior without relying on host `/etc/default/useradd`.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally unusual shell path to make default-shell usage observable.
  - `GROUP=10`: fixed default group ID when `useradd -n` behavior is involved.
  - `HOME=/tmp`: overrides normal `/home` default; ensures predictable home base.
  - `INACTIVE=12`: sets password-expiry inactive grace period.
  - `EXPIRE=2007-12-02`: explicit account expiration default (historical date, likely chosen to be clearly non-current).
  - Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional knobs but are inactive in this fixture.

- **Dependencies**
  - Parsed by `useradd(8)` logic in shadow (directly or via test harness-provided config root).
  - Semantics depend on `useradd` option handling (`-n`, `-g`, default-home/default-shell/default-expire behavior).

- **Integration role**
  - Supplies controlled config input for subid/usermod-related tests, helping isolate effects of verbose `usermod` path (`-v`) when no `subgid` is present.
  - Works as part of test-local `etc/default` tree, not production system config.

- **Risks / edge cases**
  - `SHELL=/bin/foobar` may fail if code path validates shell existence strictly; this is likely intentional but can cause brittle assumptions.
  - `EXPIRE=2007-12-02` can trigger immediate-expired-account behavior, which may affect unrelated assertions if not scoped.
  - `GROUP=10` is distro/environment-sensitive outside fixture isolation; tests must ensure config-root isolation is active.

- **Study notes**
  - Cross-check in this test whether assertions depend on defaults being *read* vs merely *present*.
  - Verify how `-n` and default primary group creation interact in this specific test, since comments explicitly call that out.
  - Compare with sibling fixtures in `tests/subids/*/config/etc/default/useradd` to understand which fields are varied per scenario.

