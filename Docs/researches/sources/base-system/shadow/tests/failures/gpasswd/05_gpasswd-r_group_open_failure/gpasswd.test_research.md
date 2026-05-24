# Research: sources/base-system/shadow/tests/failures/gpasswd/05_gpasswd-r_group_open_failure/gpasswd.test

Source group: `group-005235-e170939e22ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/gpasswd/05_gpasswd-r_group_open_failure/config.txt`

**Purpose**
- Defines minimal test fixture data for the failing `gpasswd -r foo` scenario: one group entry `foo` with GID `1000`.

**Important symbols / configuration**
- `group foo, GID 1000`: ensures target group exists before the failure injection test runs.

**Dependencies**
- Consumed by shared test harness logic (`save_config` / `change_config`) in `gpasswd.test` via common scripts.

**Integration role**
- Provides deterministic input state so the tested failure is specifically about opening `/etc/group`, not missing group data.

**Risks**
- If fixture parsing format changes in common harness, this line may stop provisioning expected group state.
- Sparse fixture means it validates one-path behavior only (single group, no edge memberships).

**Study notes**
- Useful to compare with other `gpasswd` failure fixtures to see which fields are required for each failure mode.


## FILE: `sources/base-system/shadow/tests/failures/gpasswd/05_gpasswd-r_group_open_failure/gpasswd.test`

**Purpose**
- Verifies `gpasswd -r foo` correctly reports and exits on `/etc/group` open failure, and does not mutate account databases.

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/group`
- Expected exit status: `1`
- Error output check: `diff -au data/gpasswd.err tmp/gpasswd.err`
- Integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
- Trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` (cleanup on exit unless cleared)

**Dependencies**
- Shared test infra scripts and Perl comparator.
- Dynamic loader behavior (`LD_PRELOAD`) and provided failure shim `.so`.
- Golden stderr file `data/gpasswd.err`.
- Writable temp path `tmp/gpasswd.err`.

**Integration role**
- Part of shadow test suite’s negative-path coverage for `gpasswd`.
- Confirms both user-facing diagnostics and transactional safety (no partial file writes) under injected I/O fault.

**Risks**
- Highly environment-sensitive: `LD_PRELOAD` may be blocked/ignored in some runners.
- Error message diff is strict; localized/system-dependent message changes can cause false failures.
- Assumes real `/etc/*` files are sandboxed by harness; unsafe if harness isolation breaks.

**Study notes**
- This test demonstrates a common pattern in the suite: inject syscall-level failure, assert exit code + stderr, then assert no file drift.
- Good reference when adding new failure tests for other shadow utilities.

