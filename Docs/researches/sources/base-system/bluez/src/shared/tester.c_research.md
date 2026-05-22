# tester.c Research

## Purpose
Provides a lightweight asynchronous test harness for BlueZ: staged test lifecycle, timeout handling, progress/reporting, monitor logging, and deterministic IO simulation.

## Important Symbols and Config
- `struct test_case` tracks callbacks for `pre_setup/setup/test/teardown/post_teardown`, result, timing, timeout IDs, and optional scripted I/O.
- Test stages: `TEST_STAGE_PRE_SETUP` -> `SETUP` -> `RUN` -> `TEARDOWN` -> `POST_TEARDOWN`.
- Result APIs for tests: `tester_*_complete/failed/abort`, `tester_test_passed/failed/abort`.
- Registration: `tester_add_full()` and shorthand `tester_add()`.
- Runtime options via GLib GOption: quiet/debug/monitor/list/prefix/string filters.
- IO harness: socketpair-based `tester_setup_io()`, `tester_io_send()`, receive validation in `test_io_recv()`.

## Dependencies
- GLib (`GList`, `GTimer`, `g_idle_add`, `g_timeout_add`, option parsing).
- BlueZ shared `mainloop`, `io`, `timeout`, `util`, `log`.
- POSIX sockets and Unix read/write.

## Integration Role
Acts as shared infrastructure for protocol/profile unit-style tests with consistent lifecycle and summary output.

## Risks and Edge Cases
- Global singleton state (`test_list`, `test_current`, options) prevents parallel independent harness instances.
- Stage-guarded APIs silently no-op when called out of order; this can mask test logic mistakes.
- Assertions in IO path (`g_assert*`) terminate on mismatch, so recovery diagnostics depend on monitor logs.

## Study Notes
- Timeout abstraction uses `timeout_add_seconds`, so backend can swap between mainloop/glib/ELL implementations.
- `option_list` mode short-circuits execution and prints discovered tests only.
