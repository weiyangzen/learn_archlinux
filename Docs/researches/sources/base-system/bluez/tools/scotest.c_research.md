# Research: sources/base-system/bluez/tools/scotest.c

## Purpose
Provides a manual SCO test utility for interactive validation of SCO link behavior (server/client style operation, socket establishment, and payload flow checks).

## Important Symbols / Config
- Command-line argument parsing for role/mode and peer addressing.
- Socket creation/bind/connect/accept flow for SCO protocol family.
- Basic I/O loop paths for sending/receiving test payload.
- Runtime diagnostics for connection success/failure paths.

## Dependencies
- Linux Bluetooth socket APIs and SCO protocol constants.
- Standard libc networking/system call surface (`socket`, `bind`, `connect`, `read/write`).
- BlueZ user-space conventions for Bluetooth address parsing/printing.

## Integration Role
- Developer-facing tool for quick SCO smoke tests.
- Supports triage when automated SCO tests fail by enabling direct reproduction.
- Bridges kernel-level behavior checks and user-space connection diagnostics.

## Risks
- Limited guardrails for malformed inputs can produce confusing failure modes.
- Blocking I/O paths can hang if peer behavior is unexpected.
- May not represent timing and concurrency patterns of production services.

## Study Notes
- Pair with `sco-tester.c` to map manual actions to automated assertions.
- Inspect option combinations that switch between listener and initiator behavior.
- Confirm error output granularity is sufficient for CI log interpretation.
