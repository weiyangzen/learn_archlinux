# Research: sources/base-system/shadow/tests/cktools/grpck/34_grpck_locked_gshadow/config/etc/default/useradd

Source group: `group-004937-1c6f94de15e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/34_grpck_locked_gshadow/config/etc/default/useradd`

- **Purpose**
  - Test fixture for `useradd` default configuration within a `shadow` test case (`grpck` / locked `gshadow` scenario).
  - Provides deterministic, non-production defaults so test behavior is controlled and reproducible.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally unusual shell path; likely used to verify parsing/propagation rather than real login usability.
  - `GROUP=10`: default primary group when `useradd -n` is used.
  - `HOME=/tmp`: default base home directory.
  - `INACTIVE=12`: days after password expiry before account disable.
  - `EXPIRE=2007-12-02`: fixed account expiry date.
  - `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional behavior not enabled in this fixture.

- **Dependencies**
  - Consumed by `useradd(8)` logic that reads `/etc/default/useradd`-style config.
  - Semantics depend on `shadow` user-management tools and test harness file overlay/layout.

- **Integration role**
  - Part of per-test config tree under `tests/cktools/grpck/.../config/etc/default/`.
  - Supports group-account consistency tests indirectly by shaping account defaults used during setup/execution.

- **Risks / edge cases**
  - Values are intentionally unrealistic (`/bin/foobar`, historical `EXPIRE` date); copying into real systems would break account creation/usability.
  - `GROUP=10` is distro-dependent and may not map to expected group outside controlled fixtures.
  - Time-sensitive behavior around `EXPIRE`/`INACTIVE` can vary if test assumptions about current date are not isolated.

- **Study notes**
  - Confirm in surrounding test scripts whether `useradd -n` is exercised; otherwise `GROUP` may be irrelevant.
  - Trace how fixture config is mounted/injected (chroot, fake root, env override) to validate that this file is truly active during the test.
  - Compare with neighboring test case configs to identify which fields are varied for scenario coverage.

