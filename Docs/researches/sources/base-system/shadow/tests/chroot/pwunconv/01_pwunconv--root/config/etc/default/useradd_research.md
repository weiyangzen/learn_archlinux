# Research: sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/config/etc/default/useradd

Source group: `group-004741-e9bf6f3e873f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s chrooted test environment, providing `/etc/default/useradd` defaults.
- Supplies deterministic `useradd(8)` policy values during the `pwunconv` test scenario.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell (intentionally nonstandard-looking).
- `GROUP=10`: default primary group when `-n` behavior uses configured group.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options:
  - `SKEL` (skeleton directory for initial dotfiles)
  - `CREATE_MAIL_SPOOL` (mail spool creation policy)

**Dependencies**
- Consumed by Shadow tools, primarily `useradd`, via `/etc/default/useradd`.
- Semantics depend on local passwd/group/shadow handling and the chroot test root layout.
- Comments reference Debian `adduser` variable analogs, but file is for low-level `useradd`.

**Integration role**
- Acts as config input inside the test root (`.../01_pwunconv--root/...`) so account-related defaults are controlled and reproducible.
- Helps isolate behavior from host system defaults during test execution.

**Risks / edge cases**
- `SHELL=/bin/foobar` may be invalid in normal systems; clearly test-only.
- `GROUP=10` assumes that GID exists/has expected meaning in fixture data.
- `EXPIRE=2007-12-02` is long-expired; can force immediate-expiry behavior if used.
- `HOME=/tmp` is unsafe for real deployments; suitable only as controlled fixture data.

**Study notes**
- Treat this as intentional test data, not production guidance.
- When analyzing failures, verify whether this file is loaded by the tested binary and whether test expectations depend on these non-default values.

