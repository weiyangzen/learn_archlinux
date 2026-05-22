# Research: sources/base-system/bluez/tools/test-runner.c

## Purpose
Implements a generic test execution coordinator used by BlueZ tooling to register, schedule, and report structured test cases.

## Important Symbols / Config
- Core test registration/execution structures (case metadata, callbacks, status tracking).
- Main-loop orchestration for sequential/conditional progression across tests.
- Timeout and result accounting logic (pass/fail/skip with summary emission).
- Optional filtering or selection mechanics for targeted test runs.

## Dependencies
- `tester.h` contract for data structures, APIs, and callback signatures.
- GLib/event-loop primitives used for asynchronous test coordination.
- Standard output/logging paths for CI-readable result summaries.

## Integration Role
- Shared backbone for multiple `*-tester.c` protocol suites.
- Centralizes consistency of lifecycle handling, reporting, and failure semantics.
- Critical for reproducible automation in BlueZ validation workflows.

## Risks
- Runner-level bugs can invalidate conclusions across all protocol-specific tests.
- Timeout policy mismatches may hide deadlocks or create false negatives.
- Poor isolation between test cases can leak state and mask defects.

## Study Notes
- Trace setup -> run -> teardown path for one passing and one failing test case.
- Verify status transitions are single-source-of-truth and not duplicated per suite.
- Audit how abnormal exits/signals are surfaced to calling automation.
