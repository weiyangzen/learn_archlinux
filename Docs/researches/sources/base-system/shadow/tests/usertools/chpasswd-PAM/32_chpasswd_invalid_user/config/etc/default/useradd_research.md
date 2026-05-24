# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/config/etc/default/useradd

Source group: `group-007672-6e5214e7b08b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/config/etc/default/useradd`

- **Purpose**
  - Test-fixture version of `/etc/default/useradd` used in the `chpasswd-PAM` test scenario `32_chpasswd_invalid_user`.
  - Provides deterministic `useradd(8)` defaults inside the test config root, so account-related behavior is reproducible.

- **Important symbols/config**
  - `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for testing how tools behave with unusual defaults.
  - `GROUP=10`: default primary group ID when `-n` behavior is involved.
  - `HOME=/tmp`: default base home directory for created users.
  - `INACTIVE=12`: days after password expiry before permanent disable.
  - `EXPIRE=2007-12-02`: explicit default account expiration date (already in the past).
  - Commented `SKEL` and `CREATE_MAIL_SPOOL`: present but not active.

- **Dependencies**
  - Parsed by `useradd` logic from shadow utilities.
  - Effective only when the test harness points tools at this config tree (likely via isolated root/config overrides).

- **Integration role**
  - Acts as environment input for a PAM/chpasswd test case; even if `chpasswd` is the focus, related account tooling defaults can influence setup/user lifecycle behavior in the test environment.

- **Risks / caveats**
  - Nonexistent shell and past expire date can cause account creation/login semantics to differ from real systems.
  - `HOME=/tmp` and fixed `GROUP=10` are test-convenient but unrealistic; can mask production-like behavior.
  - If reused outside isolated tests, these defaults are unsafe.

- **Study notes**
  - To confirm exact impact, inspect the corresponding test driver for this case (`32_chpasswd_invalid_user`) to see whether `useradd` is invoked directly or only indirectly.
  - Compare with sibling fixture `config/etc/default/useradd` files in nearby tests to identify which fields are intentionally varied for assertions.

