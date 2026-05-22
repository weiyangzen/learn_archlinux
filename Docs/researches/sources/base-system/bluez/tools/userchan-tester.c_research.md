# Research: sources/base-system/bluez/tools/userchan-tester.c

## Purpose
Implements automated tests for Bluetooth user-channel behavior, validating raw/control channel interactions and associated error paths.

## Important Symbols / Config
- Test-case arrays describing user-channel scenarios and expected outcomes.
- Setup/teardown callbacks managing channel open/close and environment reset.
- Event-driven assertions for connect, data path readiness, and rejection behavior.
- Timeout and completion callbacks integrated with shared tester framework.

## Dependencies
- BlueZ test harness interfaces from `tester.h` / runner utilities.
- Linux Bluetooth socket/user channel primitives.
- GLib main-loop support for asynchronous test sequencing.

## Integration Role
- Provides protocol/channel-specific validation coverage beyond higher-level management APIs.
- Helps catch regressions in low-level channel access behavior used by advanced tooling.

## Risks
- Kernel/userspace version mismatches may cause environment-specific failures.
- State leakage across test cases can invalidate results.
- Insufficient negative tests may miss privilege/permission edge cases.

## Study Notes
- Identify which scenarios require elevated capabilities and how they are skipped/flagged.
- Check that cleanup handles partial-initialization failures robustly.
- Cross-check with `test-runner.c` timeout policy to avoid false positives.
