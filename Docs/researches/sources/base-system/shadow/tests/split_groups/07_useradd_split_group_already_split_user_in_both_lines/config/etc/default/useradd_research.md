# Research: sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/config/etc/default/useradd

Source group: `group-006929-4e767976e9b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/config/etc/default/useradd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/07_useradd_split_group_already_split_user_in_both_lines/config/etc/default/useradd)

- **Purpose**
  - Test fixture for `useradd` default behavior in this split-groups scenario.
  - Provides deterministic `/etc/default/useradd` values so the test is not affected by host distro defaults.

- **Important symbols / configuration**
  - `SHELL=/bin/sh`: default login shell.
  - `GROUP=100`: fallback default group when `-n` is used; comments note Debian-style `users` mapping.
  - `HOME=/home`: base home directory prefix.
  - `INACTIVE=-1`: disables automatic account lock after password expiry.
  - `EXPIRE=`: no default account expiration date.
  - `SKEL=/etc/skel`: skeleton files source for new home dirs.
  - `CREATE_MAIL_SPOOL=no`: do not create mail spool by default.

- **Dependencies / assumptions**
  - Parsed by `useradd(8)` from shadow.
  - Assumes `/bin/sh`, `/home`, and `/etc/skel` exist in the test root.
  - Assumes group id `100` is meaningful in the test environment when exercised.

- **Integration role**
  - Part of a per-test config tree under `tests/split_groups/.../config`.
  - Likely injected into an isolated test environment to control account-creation defaults while testing split-group handling elsewhere (`/etc/group`-related behavior).

- **Risks / edge considerations**
  - `GROUP=100` is distro-specific; if test fixtures/users/groups diverge, behavior can vary.
  - Empty `EXPIRE` and `INACTIVE=-1` avoid expiry effects, which is good for isolation but may hide interactions with aging logic.
  - `CREATE_MAIL_SPOOL=no` may differ from system defaults, affecting tests that implicitly expect mailbox side effects.

- **Study notes**
  - Confirm precedence order in `useradd` (CLI flags vs `/etc/default/useradd` vs internal defaults) when interpreting test outcomes.
  - Compare this fixture with neighboring split-group test configs to identify which variables are intentionally held constant versus varied.

