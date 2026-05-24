# Research: sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/config/etc/default/useradd

Source group: `group-005876-4bda43f52ac9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/35_gpasswd_remove_user_from_group/config/etc/default/useradd`

- **Purpose**
  - Test fixture for `useradd` defaults (`/etc/default/useradd`) within the `gpasswd` test scenario `35_gpasswd_remove_user_from_group`.
  - Provides deterministic account-creation defaults so group/user setup in tests is reproducible.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: nonstandard default login shell.
  - `GROUP=10`: default primary group when `useradd -n` is used.
  - `HOME=/tmp`: default base home directory.
  - `INACTIVE=12`: days after password expiry before account disable.
  - `EXPIRE=2007-12-02`: default account expiration date.
  - Commented optional knobs: `SKEL`, `CREATE_MAIL_SPOOL`.

- **Dependencies**
  - Consumed by `useradd(8)` behavior in shadow tools.
  - Indirectly affects tests that create users/groups before exercising `gpasswd`.
  - Assumes system/group semantics compatible with `GROUP=10` comment context (Debian-style note).

- **Integration role**
  - Acts as environment/config input under test `config/etc/default/`.
  - Helps isolate grouptools test behavior from host machine defaults by pinning account defaults.

- **Risks**
  - Very old `EXPIRE` date can make created accounts immediately expired if not overridden.
  - `SHELL=/bin/foobar` may fail on systems that validate shell existence.
  - `HOME=/tmp` and fixed `GROUP=10` may create host-distro-dependent behavior if test isolation is incomplete.

- **Study notes**
  - Trace the matching test script to confirm whether `useradd` is invoked and which flags override these defaults.
  - Check if fixture is copied into a chroot/container namespace or read directly from host path.
  - Verify whether any assertions depend specifically on expiry/shell values versus only needing deterministic config.

