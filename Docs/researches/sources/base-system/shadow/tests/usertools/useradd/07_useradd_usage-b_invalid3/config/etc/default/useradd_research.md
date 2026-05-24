# Research: sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/config/etc/default/useradd

Source group: `group-007723-b6b233d2aacc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults, placed under a case named `07_useradd_usage-b_invalid3`.
- Provides deterministic `/etc/default/useradd` values so test behavior does not depend on host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard (likely nonexistent) default shell.
- `GROUP=10`: default primary group when `-n` behavior applies (per comment context).
- `HOME=/tmp`: default base home path.
- `INACTIVE=12`: account disable delay after password expiration.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical/past date).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out.

**Dependencies**
- Parsed by shadow’s `useradd` implementation during test execution.
- Interacts with account/group databases and filesystem paths used by the test harness (`/tmp`, potential shell path checks).

**Integration role**
- Acts as controlled input for this specific `useradd` usage test scenario.
- Ensures option-validation behavior is evaluated with known default settings instead of distro/runtime-specific defaults.

**Risks / edge conditions**
- Nonexistent shell path can trigger shell validation errors and may mask unrelated failures.
- Past `EXPIRE` date can cause immediate-expiry/account-state side effects.
- `GROUP=10` meaning varies by environment; if fixtures accidentally leak outside isolated test context, behavior may differ.

**Study notes**
- For this test family, confirm whether failures are expected from `-b` argument validation versus defaults-file side effects.
- When debugging, isolate which defaults are actually consumed for the code path under test (`-b` usage path may not read all fields).

