# Research: sources/base-system/shadow/tests/grouptools/gpasswd/47_gpasswd_-M_unknown_user/config/etc/default/useradd

Source group: `group-005924-bae6a3f0ea71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/47_gpasswd_-M_unknown_user/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` grouptools test case `47_gpasswd_-M_unknown_user`.
- Provides a controlled `/etc/default/useradd` so account/group tooling behavior is deterministic during the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path to verify config reading vs. shell validity assumptions.
- `GROUP=10`: default primary group ID when `useradd -n` behavior is involved.
- `HOME=/tmp`: default home base path for created users.
- `INACTIVE=12`: grace period after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed account default expiry date.
- Commented options:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)` defaults parser (`/etc/default/useradd` format).
- Indirectly relevant to `gpasswd` test flow where user/group state setup may rely on account-creation defaults.

**Integration role**
- Lives under a test-specific config tree (`.../config/etc/default/useradd`), suggesting test harness overlays this file as `/etc/default/useradd` inside isolated test environment.
- Supports negative-path validation (`-M unknown_user`) by fixing unrelated defaults so failures can be attributed to unknown-user handling.

**Risks / edge cases**
- Hardcoded legacy `EXPIRE` date could trigger time-sensitive behavior depending on test semantics.
- Invalid shell path (`/bin/foobar`) may cause unexpected side effects if the test unintentionally exercises login-shell validation paths.
- `HOME=/tmp` and `GROUP=10` assume environment consistency; host/container differences could affect reproducibility if isolation is incomplete.

**Study notes**
- For this case, confirm whether `gpasswd -M` path actually touches `useradd` defaults or whether fixture is shared boilerplate.
- Check harness mounting/chroot logic to verify this file is active during execution.
- If investigating failures, prioritize date-handling and user/group resolution order before changing fixture values.

