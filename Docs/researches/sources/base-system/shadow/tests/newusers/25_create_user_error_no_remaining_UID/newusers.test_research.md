# Research: sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/newusers.test

Source group: `group-006692-53121df391d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/config.txt`

**Purpose**
- Constrains UID allocation range for this test case to force UID exhaustion.

**Important symbols / configuration**
- `UID_MIN 1000`
- `UID_MAX 1001`
- This leaves only two allocatable regular-user UIDs in the configured range.

**Dependencies**
- Consumed by the test harness via `change_config`/`save_config`/`restore_config` (from shared test helpers), not directly by this file itself.

**Integration role**
- Acts as fixture input for `newusers` behavior under exhaustion conditions, enabling deterministic failure-path testing.

**Risks**
- Assumes test environment honors these config values for UID assignment.
- Very narrow UID window can be fragile if baseline fixture state unexpectedly changes.

**Study notes**
- Key intent is not user creation success, but deterministic triggering of “no remaining UID” error handling.


## `sources/base-system/shadow/tests/newusers/25_create_user_error_no_remaining_UID/newusers.test`

**Purpose**
- Validates that `newusers` fails correctly when no UIDs remain and does not mutate account databases.

**Important symbols / configuration**
- `set -e`: abort on unhandled command errors.
- `trap '... restore_config' 0`: ensures cleanup and failure logging on exit until success path disables it.
- `status` capture pattern:
  - `newusers ... && exit 1 || { status=$?; }`
  - Forces failure if `newusers` unexpectedly succeeds; otherwise stores failure code.
- Expected status check: `test "$status" = "1"`.
- Error output validation: `diff -au data/newusers.err tmp/newusers.err`.
- State integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Shared helpers: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Fixtures/artifacts: `data/newusers.list`, `data/newusers.err`, `config/etc/*`.
- System command under test: `newusers`.

**Integration role**
- Negative-path regression test in shadow’s `newusers` suite.
- Confirms both API contract (exit code + stderr) and transactional safety (no partial file updates).

**Risks**
- Exact stderr diff can be brittle across localization/version text changes.
- Assumes exit code `1` specifically; implementation changes to error code mapping would fail test even if semantics remain “failure.”
- Touches `/etc/*` via harness-managed fixtures; requires strict isolation and reliable restore logic.

**Study notes**
- Strong test design pattern: validate failure signal + validate no side effects.
- Cleanup discipline is explicit (trap + restore), reducing cross-test contamination.

