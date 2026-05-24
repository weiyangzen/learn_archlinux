# Research: sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/config/etc/default/useradd

Source group: `group-007328-16ea1f9d8ff7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/config/etc/default/useradd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/config/etc/default/useradd)

- **Purpose**: Test fixture for Shadow’s `usertools` suite, providing a controlled `/etc/default/useradd` so account-management behavior is deterministic during `05_userdel_del_from_group_members`.
- **Important symbols/config**:
  - `SHELL=/bin/foobar`: nonstandard shell path, likely intentional to validate config parsing/propagation rather than real login usability.
  - `GROUP=10`: default group fallback when `useradd -n` is used.
  - `HOME=/tmp`: default home base for created users in this test context.
  - `INACTIVE=12`: default inactivity lock period after password expiry.
  - `EXPIRE=2007-12-02`: fixed account expiry date value.
  - `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so defaults from binary/build/runtime remain in effect.
- **Dependencies**: Consumed by Shadow `useradd` logic (and any helper/test harness invoking it). Behavior depends on parser support for key/value lines and comments in `/etc/default/useradd`.
- **Integration role**: Lives under a test-specific `config/` tree, so it is intended to be injected into a sandboxed test environment rather than system-global config; helps exercise user/group lifecycle flows relevant to `userdel` membership cleanup scenarios.
- **Risks**:
  - Values are intentionally unrealistic for production (`/bin/foobar`, old expiry date) and would break normal account creation if leaked outside tests.
  - Date-sensitive semantics (`EXPIRE`) may produce different outcomes if test expectations assume current-time handling.
  - Group ID assumptions (`10`) are distro/environment dependent.
- **Study notes**:
  - Check the companion test script for which fields are asserted versus merely present.
  - Confirm whether the test expects parsing only, or downstream effects (home path, shell validity, expiry/inactive behavior).
  - Verify isolation mechanism that maps this fixture to `/etc/default/useradd` during execution.

