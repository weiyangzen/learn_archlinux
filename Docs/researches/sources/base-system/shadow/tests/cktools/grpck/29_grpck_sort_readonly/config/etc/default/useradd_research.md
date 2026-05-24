# Research: sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/config/etc/default/useradd

Source group: `group-004919-3b12b250697a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `grpck` test scenario (`29_grpck_sort_readonly`), providing a synthetic `/etc/default/useradd` configuration. It defines non-default values to exercise account/group tooling behavior under controlled conditions.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell to verify config parsing/propagation without relying on real login shell paths.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date (historical/past).
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

### Dependencies
- Consumed by Shadow utilities that read `/etc/default/useradd` semantics, primarily `useradd`-related logic.
- Included in a `grpck` test tree, so likely part of broader test environment setup where multiple account/group files are staged together.

### Integration role
- Acts as deterministic input in test harness config directory (`config/etc/default/useradd`).
- Supports reproducible behavior during test runs by avoiding host-system defaults.
- In this `grpck` context, likely coexists with group file fixtures to validate sorting/checking behavior without mutating readonly inputs.

### Risks / caveats
- `SHELL=/bin/foobar` and `EXPIRE=2007-12-02` are intentionally unrealistic; using this outside test scope could break account provisioning.
- Hardcoded `HOME=/tmp` and `GROUP=10` may conflict with assumptions on non-Debian-like systems if misapplied.
- Comment says “Similar to DHSELL” (likely typo for `DSHELL`), indicating comments are informational, not authoritative spec.

### Study notes
- Treat this as fixture data, not recommended production defaults.
- When tracing failures, check whether test logic expects these exact values (especially shell and expired date) to trigger specific code paths.
- Cross-reference with the corresponding test script in `29_grpck_sort_readonly` to see which fields are asserted versus merely present.

