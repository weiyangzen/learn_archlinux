# Research: sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config/etc/default/useradd

Source group: `group-004716-2f04e30ae745`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s chroot-based `grpunconv` test scenario.
- Provides a non-default `/etc/default/useradd` so test runs can verify behavior against explicit account-creation defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell value.
- `GROUP=10`: default primary group ID used when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so inactive in this fixture.

**Dependencies**
- Consumed by `useradd(8)` logic in Shadow tools when this file is present in the chroot test root.
- Behavior depends on how test scripts invoke `useradd` flags (`-n`, `-g`, etc.), since some defaults only apply conditionally.

**Integration role**
- Acts as deterministic config input for the test environment under `tests/chroot/grpunconv`.
- Lets the test suite exercise parsing and propagation of legacy/default account parameters in a controlled rootfs.

**Risks / edge cases**
- `SHELL=/bin/foobar` may not exist; if test unexpectedly validates executable shell existence, outcomes can differ.
- `EXPIRE` date is historical, so account defaults may be immediately expired depending on code path.
- `GROUP=10` assumes specific group semantics in fixture passwd/group databases; mismatch can cause fragile tests.
- Comment/code drift risk: comments describe conditional behavior (`-n`) that must match current `useradd` implementation.

**Study notes**
- Cross-check with the corresponding test script and expected outputs to see which fields are asserted vs. merely present.
- Verify whether this fixture is intended to test parsing fidelity only, or actual account creation side effects in chroot.

