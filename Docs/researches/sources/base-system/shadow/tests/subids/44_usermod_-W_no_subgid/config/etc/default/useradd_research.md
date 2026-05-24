# Research: sources/base-system/shadow/tests/subids/44_usermod_-W_no_subgid/config/etc/default/useradd

Source group: `group-007152-1ca8e7dd9c9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/44_usermod_-W_no_subgid/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `subids` test case `44_usermod_-W_no_subgid`.  
It provides a controlled `/etc/default/useradd` so test behavior is deterministic when `usermod -W` runs in an environment without `SUB_GID_*` defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`
- `GROUP=10`
- `HOME=/tmp`
- `INACTIVE=12`
- `EXPIRE=2007-12-02`
- Commented optional defaults:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

These are classic `useradd(8)` defaults, intentionally non-production-looking in places (e.g., shell path, old expiry date) to make test effects explicit.

### Dependencies
- Consumed by Shadow account tools that read `/etc/default/useradd` (primarily `useradd`; possibly relevant to `usermod -W` test setup depending on code path).
- Depends on parser behavior for key/value defaults and comment handling.

### Integration role
- Acts as test input config under `config/etc/default/useradd` for this scenario.
- Directory name suggests this case validates `usermod -W` behavior when no subordinate GID config exists; this file helps isolate that condition by defining standard user defaults only.

### Risks / edge concerns
- `SHELL=/bin/foobar` may be invalid outside fixture context.
- `EXPIRE=2007-12-02` is long-expired and could trigger account-expiry behavior if reused unintentionally.
- `HOME=/tmp` and `GROUP=10` are environment-specific and unsafe as real defaults.
- If test harness accidentally leaks this file into broader test scope, unrelated tests could fail due to these atypical defaults.

### Study notes
- Compare this file with neighboring `subids` fixtures to see which tests add/remove `SUB_UID_*` / `SUB_GID_*` keys.
- Verify whether `usermod -W` in this suite reads/writes `/etc/default/useradd` directly or only validates absence of subgid-related defaults.

