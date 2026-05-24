# Research: sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config/etc/default/useradd

Source group: `group-004686-318841fcf625`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config/etc/default/useradd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config/etc/default/useradd)

**Purpose**
- Test fixture for `shadow` chroot-based tests: supplies `/etc/default/useradd` defaults in an isolated environment for the `01_gpasswd--root` scenario.
- Makes user-creation behavior deterministic when test setup or helper commands invoke `useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: deliberately unusual default shell, useful to detect whether defaults are actually read.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date (ISO-like `YYYY-MM-DD`).
- Commented optional knobs: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Consumed by `useradd(8)` logic in `shadow` tools via `/etc/default/useradd`.
- Relies on chroot test harness mounting/using this file at the expected path.
- Implicit dependency on group ID `10` existing/being meaningful in test passwd/group data.

**Integration role**
- Acts as baseline account-policy input for this test subtree, likely affecting setup users used by `gpasswd` root-behavior checks.
- Helps isolate test behavior from host machine defaults.

**Risks**
- `EXPIRE=2007-12-02` is in the past; any account created with this default may be immediately expired unless test expects that.
- `SHELL=/bin/foobar` may be non-existent in chroot, which can break downstream login/shell assumptions.
- `GROUP=10` can mismatch if fixture group database does not define GID 10.
- `HOME=/tmp` may cause permission/collision side effects between test users.

**Study notes**
- Confirm in adjacent test scripts whether `useradd` is invoked with flags that bypass or depend on these defaults (`-D`, `-s`, `-g`, `-n`, `-e`, `-f`).
- Cross-check fixture `/etc/group`, `/etc/passwd`, and expected assertions in `01_gpasswd--root` to verify which defaults are intentionally exercised.

