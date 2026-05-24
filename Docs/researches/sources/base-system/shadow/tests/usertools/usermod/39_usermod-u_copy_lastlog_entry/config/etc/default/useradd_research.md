# Research: sources/base-system/shadow/tests/usertools/usermod/39_usermod-u_copy_lastlog_entry/config/etc/default/useradd

Source group: `group-008168-6b5011cc23e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/39_usermod-u_copy_lastlog_entry/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults within a `shadow` test case (`usermod` test `39_usermod-u_copy_lastlog_entry`).
- Provides deterministic account-creation defaults so downstream `usermod` behavior can be exercised under controlled initial user metadata.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: forces a nonstandard default shell path.
- `GROUP=10`: default primary group only when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable window after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical/past value).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as comments (left unset in active config).

**Dependencies**
- Parsed by `useradd` from shadow utilities (`/etc/default/useradd` semantics).
- Depends on test harness wiring this file into the runtime root/config used by test commands.
- Interacts indirectly with `usermod` flow by shaping initial user record fields.

**Integration role**
- Acts as baseline config for user creation steps likely preceding `usermod -u` checks (including `lastlog` copy behavior).
- Ensures reproducibility by pinning defaults rather than relying on host distro policy.

**Risks / caveats**
- `/bin/foobar` may not exist; safe if test only records metadata, risky if login-shell validation is enforced.
- `GROUP=10` is distro-dependent in meaning; test must avoid assuming host group naming.
- `EXPIRE=2007-12-02` being in the past can cause immediate-expiry behavior if assertions are not scoped carefully.
- Using `/tmp` as home base can collide with cleanup/security assumptions in shared test environments.

**Study notes**
- Verify companion test script/assertions to see which fields are actually asserted vs. incidental.
- Confirm whether test harness chroots/containers this config to avoid host-side `/etc/default/useradd` leakage.
- Check if `useradd` invocation uses flags (`-n`, `-g`, `-m`) that activate or bypass specific defaults here.

