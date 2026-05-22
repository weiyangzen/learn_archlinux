# Research: sources/base-system/bluez/unit/test-tester.c

## Purpose
Self-test for shared tester infrastructure and I/O helpers (`tester_setup_io`, `tester_io_send`, read handler flow).

## Important Symbols / Config
- `test_basic`: trivial pass path.
- `test_setup_io`: creates scripted I/O channel, installs read handler, sends first vector via `io_send`.
- `test_io_send`: validates helper `tester_io_send()` path.
- `test_io_recv`: asserts read length/content against expected `iovec` and completes test.
- Test vectors: `iov[] = { 0x01, 0x01 0x02 }`.
- Registered tests: `/tester/basic`, `/tester/setup_io`, `/tester/io_send`.

## Dependencies
- `src/shared/io.h`, `src/shared/util.h`, `src/shared/tester.h`.
- GLib assertions and UNIX read.

## Integration Role
- Verifies core unit-test harness semantics used by many other BlueZ unit files in this folder.
- Acts as guard against regressions in scripted socket I/O testing utilities.

## Risks
- Minimal coverage by design; does not exercise error paths or partial-read complexities.

## Study Notes
- Useful micro-example for writing new BlueZ tester-based protocol unit tests.
