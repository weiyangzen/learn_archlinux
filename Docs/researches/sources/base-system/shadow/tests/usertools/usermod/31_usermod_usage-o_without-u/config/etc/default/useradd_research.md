# Research: sources/base-system/shadow/tests/usertools/usermod/31_usermod_usage-o_without-u/config/etc/default/useradd

Source group: `group-008136-5eef263ef641`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/31_usermod_usage-o_without-u/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` utility tests, providing a controlled `/etc/default/useradd` configuration.
- Used under a `usermod` test case (`31_usermod_usage-o_without-u`) to force deterministic defaults and validate option/usage behavior against non-standard settings.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell to make default-propagation effects observable.
- `GROUP=10`: explicit default group ID used when `useradd -n` is involved.
- `HOME=/tmp`: nonstandard base home path for test isolation/simplified filesystem setup.
- `INACTIVE=12`: default days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Parsed by `useradd(8)` logic from the `shadow` toolchain.
- Indirectly relevant to `usermod` tests when test setup, account creation, or baseline account metadata depends on `useradd` defaults.
- Depends on test harness mounting/redirecting config path so this file overrides host defaults.

**Integration role**
- Part of per-test config sandbox under `tests/usertools/usermod/.../config/etc/default/useradd`.
- Ensures reproducible behavior independent of distro/system `/etc/default/useradd`.
- Helps validate CLI usage/error-path expectations in a constrained, known environment.

**Risks / edge cases**
- `EXPIRE` is a historical fixed date; depending on test intent, accounts may be immediately expired in modern runtime dates.
- `SHELL=/bin/foobar` may fail if code path validates shell existence strictly.
- `GROUP=10` assumes predictable group semantics; portability risk across different test environments unless fully sandboxed.
- If config redirection fails, tests could accidentally read host defaults and become flaky.

**Study notes**
- For this test family, verify exactly which code path reads `useradd` defaults and whether `usermod` consumes them directly or only through pre-created account state.
- Confirm whether the scenario is validating parsing, precedence, or usage diagnostics (`-o` without `-u`) and how these defaults influence that path.
- Cross-check neighboring test fixtures to identify which values are intentionally “invalid/unusual” versus baseline defaults.

