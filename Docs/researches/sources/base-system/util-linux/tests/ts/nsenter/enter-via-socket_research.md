# Research: sources/base-system/util-linux/tests/ts/nsenter/enter-via-socket

Source group: `group-009481-47f565b5ff2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/nsenter/enter-via-socket`

### Purpose
- Regression/feature test for `nsenter`: verifies entering a target **network namespace** via `--net-socket` works and resolves to the expected namespace inode string (`net:[<id>]`).
- Specifically exercises socket-based namespace discovery (via helper-created “foreign sockets”).

### Important symbols and configuration
- `TS_TOPDIR`, `TS_DESC`: standard util-linux test metadata/setup.
- `functions.sh` + `ts_init`/`ts_finalize`: test harness lifecycle.
- Preconditions:
  - `ts_check_test_command "$TS_CMD_NSENTER"`
  - `ts_check_test_command "$TS_HELPER_MKFDS"`
  - `ts_check_prog "readlink"`
  - `ts_skip_nonroot` (requires root privileges)
- Capability probe:
  - `"$TS_HELPER_MKFDS" --dont-pause --quiet netns 6 ... || ts_skip "ioctl(SIOCGSKNS) is not available"`
  - Skips test if kernel/userspace lacks socket-netns ioctl support.
- FD conventions:
  - `FD0=3`, `FD1=4`
  - `coproc MKFDS { "$TS_HELPER_MKFDS" foreign-sockets "$FD0" "$FD1"; }`
- Validation logic:
  - Reads `PID NETNS` from coprocess pipe.
  - Expected: `expected_netns="net:[$NETNS]"`
  - Actual: runs `nsenter --target "$PID" --net-socket "$FD0" readlink /proc/self/ns/net`
  - Compares string equality; emits `==: 0` on pass, `==: 1` with diagnostics on mismatch.
  - Sends `DONE` back to helper and waits for coprocess exit.

### Dependencies
- Internal test framework: `tests/ts/functions.sh`.
- Test helper binary/script: `TS_HELPER_MKFDS` (must support `netns` probe and `foreign-sockets` mode).
- `nsenter` binary (`TS_CMD_NSENTER`).
- Host tools: `readlink`.
- Kernel feature: `SIOCGSKNS` (or equivalent support path used by helper).

### Integration role
- Part of util-linux `nsenter` test suite under `tests/ts/nsenter`.
- Confirms behavior of `--net-socket` path, complementing more common `--target`/namespace-file entry paths.
- Produces harness-formatted output in `$TS_OUTPUT`, suitable for suite aggregation.

### Risks / edge cases
- Root-only: silently skipped in non-root CI contexts unless privileged runner used.
- Kernel/feature variability: test is skipped when socket-netns ioctl unavailable; coverage may be absent on older/minimal kernels.
- FD assumptions (`3`, `4`) depend on helper contract; if helper behavior changes, test may fail or hang.
- String-level compare (`net:[id]`) is strict; formatting changes in `readlink` output would break test even if semantic behavior is correct.

### Study notes
- Good example of util-linux TS harness idioms: capability probe + skip, coprocess coordination, deterministic pass/fail markers.
- Key behavior under test is not “can enter netns in general” but “can derive and enter netns via socket FD passed with `--net-socket`.”

