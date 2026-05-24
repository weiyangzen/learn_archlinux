# Research: sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/config/etc/default/useradd

Source group: `group-007791-ce1c118eed7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults in a Shadow test case (`24_useradd_usage-s_invalid2`).
- Provides deterministic non-system defaults so the test can validate behavior independent of host `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard/likely invalid shell path; central to this scenario.
- `GROUP=10`: default group used when `-n` is specified.
- `HOME=/tmp`: test default home base.
- `INACTIVE=12`: inactivity lockout days after password expiry.
- `EXPIRE=2007-12-02`: fixed expiration date (historical date, useful for predictable parsing/validation paths).
- Optional commented keys (`SKEL`, `CREATE_MAIL_SPOOL`) show knobs intentionally left unset for this case.

**Dependencies**
- Consumed by Shadow `useradd` test harness via config redirection/chroot-style test environment.
- Semantics depend on `useradd` parsing of `/etc/default/useradd` and account policy/date handling.

**Integration role**
- Acts as input data for one focused test under `tests/usertools/useradd`.
- Helps isolate logic around shell/default handling and option-usage validation by controlling baseline defaults.

**Risks / edge considerations**
- Invalid shell path may trigger different outcomes depending on whether shell validation checks `/etc/shells`, path existence, or both.
- Historical `EXPIRE` value can cause immediate-expired-account behavior; useful for tests but easy to misread as production-like config.
- `GROUP=10` is distro-dependent in meaning; test should avoid assuming real host group mapping.

**Study notes**
- Compare this fixture with sibling test configs in the same directory to see exactly which variable differences drive expected output.
- Trace where the harness injects this file to confirm precedence over host defaults.
- Verify whether expected assertions target parse errors, warnings, or account field values.

