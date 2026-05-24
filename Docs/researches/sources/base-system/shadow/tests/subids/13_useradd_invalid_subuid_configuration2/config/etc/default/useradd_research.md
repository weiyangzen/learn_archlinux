# Research: sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config/etc/default/useradd

Source group: `group-007028-26e242d40cb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults, placed under a subids test case (`invalid_subuid_configuration2`). It provides deterministic `/etc/default/useradd` values so test behavior is controlled instead of host-dependent.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for checking whether `useradd` accepts/stores defaults without validating executable existence at this stage.
- `GROUP=10`: default primary group ID when `-n` is used.
- `HOME=/tmp`: default home base path for new users.
- `INACTIVE=12`: password-expiry grace period before permanent disable.
- `EXPIRE=2007-12-02`: explicit account expiry date (historical/expired), likely to force predictable expiry-field behavior.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults should come from program built-ins or other config paths.

### Dependencies
- Consumed by `useradd` from shadow utilities as `/etc/default/useradd`.
- Interacts with command-line flags (`-n`, `-g`) and account policy handling code (expiry/inactive fields).
- In test context, depends on harness mounting/using this file as target system config.

### Integration role
Acts as a config input fixture in a broader negative test around subuid/subgid handling. Even though filename focus is subuid invalid config, this file ensures other account defaults are explicit and reproducible during the test run.

### Risks / edge cases
- Invalid shell path could mask failures if test unintentionally depends on shell validation behavior.
- Past `EXPIRE` date can make account appear immediately expired, potentially coupling unrelated assertions to account-aging logic.
- `HOME=/tmp` may introduce side effects if tests assume per-user home creation semantics elsewhere.
- Commented options mean behavior can shift if upstream defaults change.

### Study notes
- Verify in source whether `useradd` validates `SHELL` existence during create vs only writing passwd entry.
- Check precedence order: CLI flags vs `/etc/default/useradd` vs compiled defaults.
- In this test case, confirm assertions isolate subuid/subgid error handling from expiry/shell-side behaviors.

