# Research: sources/base-system/bluez/tools/sco-tester.c

## Purpose
Implements automated SCO (Synchronous Connection-Oriented) test coverage for BlueZ tooling, focused on validating control/data-path behavior through scripted test cases rather than manual socket interaction.

## Important Symbols / Config
- Test-case table driven structure (pattern used across BlueZ `*-tester.c` tools).
- SCO socket lifecycle coverage: setup, connect, teardown, and failure-path assertions.
- Expected use of test harness callbacks and timeout guards to avoid hangs in CI.
- Likely scenario variants for valid/invalid peer state and connection timing.

## Dependencies
- BlueZ tester framework primitives (shared header and helper macros).
- Linux Bluetooth stack interfaces for SCO sockets and HCI state management.
- GLib main loop/event handling conventions used by BlueZ test binaries.

## Integration Role
- Serves as protocol-specific validation within BlueZ test tooling.
- Complements manual tools (`scotest.c`) by codifying reproducible assertions.
- Useful in regression gates for SCO-related behavior changes.

## Risks
- Timing-sensitive asynchronous tests can become flaky under slow CI hosts.
- Weak negative-path checks can allow silent regressions in error semantics.
- Environment coupling (kernel Bluetooth features / permissions) can reduce portability.

## Study Notes
- Compare test-case definitions with `smp-tester.c` and `userchan-tester.c` to understand common harness patterns.
- Track how setup/teardown isolates state between cases to prevent cross-test contamination.
- Validate whether all expected disconnect/error conditions are explicitly asserted.
