# Research: sources/base-system/bluez/tools/smp-tester.c

## Purpose
Defines automated tests for Bluetooth Security Manager Protocol behavior, targeting pairing/security procedure correctness and regression detection.

## Important Symbols / Config
- Table-driven SMP test scenarios with expected outcomes for each pairing/security path.
- Harness callbacks for asynchronous packet exchange and timeout-based failure detection.
- Security parameter configuration (IO capabilities, key distribution, auth requirements) across cases.
- Validation points for success/failure transitions in SMP procedures.

## Dependencies
- Shared BlueZ tester harness interfaces and macros.
- Bluetooth low-level protocol handling helpers used by test infrastructure.
- GLib main-loop integration for event-driven test execution.

## Integration Role
- Security-focused regression suite within BlueZ test tools.
- Provides deterministic coverage for pairing edge cases not reliably tested via ad-hoc manual steps.
- Important gate for changes affecting BLE security flows.

## Risks
- Asynchronous race windows can cause non-deterministic failures.
- Incomplete negative-case assertions can miss security regressions.
- Dependence on emulation/environment features may reduce coverage fidelity vs real hardware.

## Study Notes
- Map each scenario to the specific SMP phase it validates (pairing request/response, confirm/random, key distribution).
- Compare expected-failure tests to production bug history for coverage adequacy.
- Ensure teardown clears security state between scenarios.
