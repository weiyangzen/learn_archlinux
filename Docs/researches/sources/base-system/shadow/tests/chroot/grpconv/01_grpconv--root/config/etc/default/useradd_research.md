# Research: sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config/etc/default/useradd

Source group: `group-004711-2570373e56c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `useradd` defaults file inside a chrooted test root. It provides explicit non-default values so behavior is deterministic during test execution.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell for new users (intentionally unusual/nonstandard).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

### Dependencies
- Consumed by `useradd(8)` behavior in Shadow tools.
- Relies on parser/semantics of `/etc/default/useradd` in the Shadow codebase.
- Indirectly tied to test harness setup under `tests/chroot/...` (chroot rootfs config injection).

### Integration role
- Acts as baseline account-default policy within this specific test root.
- Even though this work item sits in a `grpconv` test path, the file’s role is broader environment shaping: any user creation step during the scenario will pick these defaults.

### Risks / edge cases
- `SHELL=/bin/foobar` may be intentionally invalid in the chroot, useful for negative/edge-path coverage.
- `EXPIRE=2007-12-02` is far in the past, which can trigger immediate-expiry logic in account lifecycle checks.
- Tight coupling to historical/default parsing rules: behavior may differ if Shadow changes config parsing or date handling.

### Study notes
- Verify where this fixture is mounted/used in the `01_grpconv` test flow (direct vs incidental).
- Cross-check `useradd` source/tests for precedence rules between CLI flags and `/etc/default/useradd`.
- Confirm whether invalid shell and past expiry are asserted outcomes or just deterministic placeholders.

