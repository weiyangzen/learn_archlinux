# Research: sources/base-system/shadow/tests/usertools/useradd/29_useradd_usage-U_with-N/config/etc/default/useradd

Source group: `group-007811-54c7f256fa7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/29_useradd_usage-U_with-N/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults used in the `29_useradd_usage-U_with-N` scenario.  
It defines deterministic baseline values so the test can verify how `useradd` behaves when `-U` (user group creation behavior) interacts with `-N`/`-n`-related logic and default group handling.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Non-standard shell value to make default-shell propagation easy to detect in assertions.
- `GROUP=10`
  - Critical for the test: comments state this default group is used when `-n` is specified.
  - Contrasts with default behavior of creating a primary group matching the username when `-n` and `-g` are not used.
- `HOME=/tmp`
  - Overrides default home base; likely used to keep test-created homes in controlled temp-like location.
- `INACTIVE=12`
  - Default post-password-expiry disable window.
- `EXPIRE=2007-12-02`
  - Explicit account expiry default; fixed historical date aids deterministic checks.
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` as `/etc/default/useradd` in this test environment.
- Depends on test harness isolating config root so these values affect only the scenario.
- Interacts with CLI flags (`-U`, `-N`/`-n`, `-g`) and potentially with group/user creation backends.

### Integration role in the suite
- Acts as a scenario-specific config injection under:
  - `tests/usertools/useradd/29_useradd_usage-U_with-N/config/etc/default/useradd`
- Supports validating precedence rules:
  1. Command-line options
  2. This defaults file
  3. Built-in `useradd` behavior

### Risks / edge cases
- `SHELL=/bin/foobar` may be invalid on real systems; acceptable in tests but could fail if test unexpectedly validates shell existence.
- `EXPIRE=2007-12-02` is already past; account may be immediately expired if test logic creates real entries and checks login state.
- `GROUP=10` assumes gid presence/semantics are controlled; fragile if fixture environment is not isolated.
- Comment references both `-n` and directory name including `-N`; potential confusion if option semantics differ by shadow version.

### Study notes
- For this case, focus on how `useradd` resolves primary group when `-U` and `-N`/`-n` are combined relative to `GROUP=10`.
- Confirm whether this specific test expects:
  - forced user-private group creation, or
  - fallback to configured `GROUP` when private group creation is disabled.
- Track option-name compatibility (`-N` vs `-n`) in the tested shadow version to avoid misreading intent.

